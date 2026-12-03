"""Test D: what does a strong resonator pulse leave behind, and was the 21.6% of 2026-11-03 caused by it?

A strong pulse, a delay, then the calibrated readout, which stays readable; the sequence of arXiv:2505.00639.
Settings run one after another from weak to strong, unlike the earlier test, so the first control has not
seen any strong pulse. The last control shows whether the strong pulses left a lasting change.
"""
import numpy as np
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))
import common

RING_DOWN = 3000                 # ns, about 11 / kappa
# (amplitude relative to the calibrated readout, delay in ns); amplitude 0 leaves the pulse off
SETTINGS = [(0, RING_DOWN), (1, RING_DOWN), (1.5, RING_DOWN), (2, RING_DOWN), (3, RING_DOWN), (4.5, RING_DOWN), (6.8, RING_DOWN),
            (6.8, 30_000), (6.8, 100_000), (6.8, 288_800), (0, RING_DOWN)]
N_SHOTS = 300
MIN_Z = 3.0
CHANGED_ABOVE = 0.15             # e-like fraction of prepared g in the first control


def build(machine, qubit):
    from qm.qua import program, declare, declare_stream, for_, for_each_, save, align, stream_processing, fixed
    common.add_readout_hi(qubit)
    scales = [float(a) / common.BASE_SCALE for a, _ in SETTINGS]
    delays = [d // 4 for _, d in SETTINGS]
    assert max(scales) < 2, scales
    with program() as prog:
        n = declare(int); d = declare(int); sc = declare(fixed)
        I0 = declare(fixed); Q0 = declare(fixed); I = declare(fixed); Q = declare(fixed)
        n_st = declare_stream(); I_st = declare_stream(); Q_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        align()
        with for_each_((sc, d), (scales, delays)):
            with for_(n, 0, n < N_SHOTS, n + 1):
                save(n, n_st)
                for prepared in (0, 1):
                    qubit.reset("thermal", False)
                    qubit.align()
                    if prepared:
                        qubit.xy.play("x180")
                    qubit.align()
                    qubit.resonator.measure(common.BASE_OP, amplitude_scale=sc, qua_vars=(I0, Q0))
                    qubit.resonator.wait(d)
                    qubit.resonator.measure("readout", qua_vars=(I, Q))
                    save(I, I_st)
                    save(Q, Q_st)
                    qubit.resonator.wait(common.DEPLETION_NS // 4)
                    qubit.align()
        with stream_processing():
            n_st.save("n")
            I_st.buffer(len(SETTINGS), N_SHOTS, 2).save("I")                 # (setting, shot, prepared)
            Q_st.buffer(len(SETTINGS), N_SHOTS, 2).save("Q")
    return prog


def estimate(qubit):
    ro = qubit.resonator.operations["readout"].length + qubit.resonator.time_of_flight
    fixed_ns = qubit.thermalization_time + qubit.xy.operations["x180"].length + 2 * ro + common.DEPLETION_NS
    total = sum(2 * N_SHOTS * (fixed_ns + d) for _, d in SETTINGS)
    return total * 1e-9, total * common.SLOPE_MAX * 1e-9


def analyse(data, qubit, out_dir):
    shape = (len(SETTINGS), N_SHOTS, 2)
    I, Q = np.reshape(data["I"], shape), np.reshape(data["Q"], shape)
    theta = float(np.arctan2(Q[0, :, 1].mean() - Q[0, :, 0].mean(), I[0, :, 1].mean() - I[0, :, 0].mean()))
    x = I * np.cos(theta) + Q * np.sin(theta)
    t = common.balanced_threshold(x[0, :, 0], x[0, :, 1])       # from the first control
    p_eg = (x[:, :, 0] > t).mean(axis=1)
    p_ge = (x[:, :, 1] <= t).mean(axis=1)
    err = lambda p: np.sqrt(np.clip(p * (1 - p), 1e-4, None) / N_SHOTS)
    z = (p_eg - p_eg[0]) / np.hypot(err(p_eg), err(p_eg[0]))

    plt = common.figure()
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.6))
    power = range(1, 7)
    amps = [SETTINGS[i][0] for i in power]
    axes[0].errorbar(amps, p_eg[1:7], yerr=err(p_eg[1:7]), fmt="o-", label="prepared g, reads e")
    axes[0].errorbar(amps, p_ge[1:7], yerr=err(p_ge[1:7]), fmt="s-", label="prepared e, reads g")
    axes[0].axhline(p_eg[0], color="k", ls=":", label="no pulse, first control")
    axes[0].set_xlabel("pulse amplitude / calibrated readout"); axes[0].set_ylabel("fraction"); axes[0].legend(fontsize=8)
    delays = [SETTINGS[i][1] * 1e-3 for i in (6, 7, 8, 9)]
    axes[1].errorbar(delays, p_eg[[6, 7, 8, 9]], yerr=err(p_eg[[6, 7, 8, 9]]), fmt="o-", label="prepared g")
    axes[1].errorbar(delays, p_ge[[6, 7, 8, 9]], yerr=err(p_ge[[6, 7, 8, 9]]), fmt="s-", label="prepared e")
    axes[1].set_xscale("log"); axes[1].set_xlabel("delay after x6.8 pulse (us)"); axes[1].legend(fontsize=8)
    fig.tight_layout(); fig.savefig(out_dir / "after_power.png", dpi=150); plt.close(fig)

    onset = next((SETTINGS[i][0] for i in power if z[i] >= MIN_Z), None)
    report = dict(settings=[list(s) for s in SETTINGS], p_eg=p_eg.tolist(), p_ge=p_ge.tolist(), z=z.tolist(), onset_amp=onset,
                  first_control_eg=float(p_eg[0]), last_control_eg=float(p_eg[-1]))
    if p_eg[0] > CHANGED_ABOVE:
        report.update(code="QUBIT_CHANGED", message="the first control is already high, so the strong pulses did not cause it")
    elif z[9] >= MIN_Z or z[-1] >= MIN_Z:
        report.update(code="LINGERING_RESIDUAL", message="excitation outlasts the 5 T1 reset: this explains the 21.6%")
    elif onset is not None:
        report.update(code="SHORT_RESIDUAL", message="a strong pulse leaves excitation that clears within the reset")
    else:
        report.update(code="NO_RESIDUAL", message="no residual excitation at this sensitivity")
    return report


if __name__ == "__main__":
    common.run_cli("d_after_power", build, estimate, analyse, __doc__)
