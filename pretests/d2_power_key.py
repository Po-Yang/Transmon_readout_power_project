"""Key test for D: is the transition stable with a proper reset, and is the qubit still in |e> after a strong pulse?

Every shot starts with a passive wait of RESET_NS, because the stored T1 is out of date and the 5 T1 reset of
test D was only about 3 real T1. Q6 also gets a pi test: a pi pulse after the strong pulse flips a qubit in
|e> back to |g> but leaves one in a higher level alone. Other qubits get the fine power sweep only.
"""
import numpy as np
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))
import common

RESET_NS = 500_000
RING_DOWN_NS = 3000
FINE_AMPS = (1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.75, 2)
N_SHOTS = 300
MIN_Z = 3.0
MAX_CONTROL = 0.2                # e-like fraction of prepared g in the first control
MIN_CONTRAST = 0.5               # what the pi pulse must do on its own
MAX_FLIP_ERR = 0.1
MIN_DELTA = 0.25                 # the amplitude reported as the transition is where the fraction has risen this much


def settings_for(qubit):
    """(relative amplitude, pi pulse after it). Amplitude 0 leaves the strong pulse off; low amplitudes first."""
    if qubit.name == "Q6":
        return ([(0, 0), (0, 1)] + [(a, 0) for a in FINE_AMPS]
                + [(3, 0), (3, 1), (6.8, 0), (6.8, 1), (0, 0)])
    return [(0, 0)] + [(a, 0) for a in FINE_AMPS] + [(0, 0)]


def build(machine, qubit):
    from qm.qua import program, declare, declare_stream, for_, for_each_, save, align, wait, if_, stream_processing, fixed
    common.add_readout_hi(qubit)
    settings = settings_for(qubit)
    scales = [float(a) / common.BASE_SCALE for a, _ in settings]
    flags = [int(p) for _, p in settings]
    assert max(scales) < 2, scales
    with program() as prog:
        n = declare(int); pi_after = declare(int); sc = declare(fixed)
        I0 = declare(fixed); Q0 = declare(fixed); I = declare(fixed); Q = declare(fixed)
        n_st = declare_stream(); I_st = declare_stream(); Q_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        align()
        with for_each_((sc, pi_after), (scales, flags)):
            with for_(n, 0, n < N_SHOTS, n + 1):
                save(n, n_st)
                for prepared in (0, 1):
                    wait(RESET_NS // 4, qubit.xy.name, qubit.resonator.name)
                    qubit.align()
                    if prepared:
                        qubit.xy.play("x180")
                    qubit.align()
                    qubit.resonator.measure(common.BASE_OP, amplitude_scale=sc, qua_vars=(I0, Q0))
                    qubit.resonator.wait(RING_DOWN_NS // 4)
                    qubit.align()
                    with if_(pi_after == 1):
                        qubit.xy.play("x180")
                    qubit.align()
                    qubit.resonator.measure("readout", qua_vars=(I, Q))
                    save(I, I_st)
                    save(Q, Q_st)
                    qubit.resonator.wait(common.DEPLETION_NS // 4)
                    qubit.align()
        with stream_processing():
            n_st.save("n")
            I_st.buffer(len(settings), N_SHOTS, 2).save("I")             # (setting, shot, prepared)
            Q_st.buffer(len(settings), N_SHOTS, 2).save("Q")
    return prog


def estimate(qubit):
    ro = qubit.resonator.operations["readout"].length + qubit.resonator.time_of_flight
    x180 = qubit.xy.operations["x180"].length
    shot = RESET_NS + 2 * x180 + 2 * ro + RING_DOWN_NS + common.DEPLETION_NS
    n = len(settings_for(qubit)) * 2 * N_SHOTS
    return n * shot * 1e-9, n * shot * common.SLOPE_MAX * 1e-9


def _err(p):
    return np.sqrt(np.clip(p * (1 - p), 1e-4, None) / N_SHOTS)


def analyse(data, qubit, out_dir):
    settings = settings_for(qubit)
    shape = (len(settings), N_SHOTS, 2)
    I, Q = np.reshape(data["I"], shape), np.reshape(data["Q"], shape)
    theta = float(np.arctan2(Q[0, :, 1].mean() - Q[0, :, 0].mean(), I[0, :, 1].mean() - I[0, :, 0].mean()))
    x = I * np.cos(theta) + Q * np.sin(theta)
    t = common.balanced_threshold(x[0, :, 0], x[0, :, 1])       # from the first control
    e_like = (x > t).mean(axis=1)                               # (setting, prepared)
    p_eg, p_ge = e_like[:, 0], 1 - e_like[:, 1]
    z = (p_eg - p_eg[0]) / np.hypot(_err(p_eg), _err(p_eg[0]))

    fine = [i for i, s in enumerate(settings) if s[0] in FINE_AMPS and s[1] == 0]
    amps = np.array([settings[i][0] for i in fine], float)
    rise = p_eg[fine] - p_eg[0]
    onset = next((float(amps[k]) for k, i in enumerate(fine) if z[i] >= MIN_Z), None)
    # first crossing, interpolated, of the chosen rise above the control
    crossing = None
    for k in range(len(amps)):
        if rise[k] >= MIN_DELTA:
            crossing = float(amps[k]) if k == 0 else float(np.interp(MIN_DELTA, [rise[k - 1], rise[k]], [amps[k - 1], amps[k]]))
            break
    i_x1 = settings.index((1, 0))
    ge_shift = float(p_ge[i_x1] - p_ge[0])
    report = dict(settings=[list(s) for s in settings], p_eg=p_eg.tolist(), p_ge=p_ge.tolist(), z=z.tolist(),
                  first_control_eg=float(p_eg[0]), last_control_eg=float(p_eg[-1]), onset_amp=onset, amp_at_rise=crossing,
                  x1_ge_shift=ge_shift, x1_ge_shift_z=float(ge_shift / np.hypot(_err(p_ge[i_x1]), _err(p_ge[0]))))

    flips = {}
    if (0, 1) in settings:
        contrast = float(e_like[settings.index((0, 1)), 0] - e_like[settings.index((0, 0)), 0])
        report["pi_contrast"] = contrast
        for a in (3, 6.8):
            no_pi, with_pi = e_like[settings.index((a, 0)), 0], e_like[settings.index((a, 1)), 0]
            flip = float((no_pi - with_pi) / contrast) if abs(contrast) > 1e-3 else 0.0
            flips[str(a)] = dict(no_pi=float(no_pi), with_pi=float(with_pi), flip=flip,
                                 err=float(np.hypot(_err(no_pi), _err(with_pi)) / max(abs(contrast), 1e-3)))
        report["flips"] = flips

    plt = common.figure()
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.errorbar(amps, p_eg[fine], yerr=_err(p_eg[fine]), fmt="o-", label="prepared g, reads e")
    ax.errorbar(amps, p_ge[fine], yerr=_err(p_ge[fine]), fmt="s-", label="prepared e, reads g")
    ax.axhline(p_eg[0], color="k", ls=":", label="no pulse, first control")
    ax.set_xlabel("pulse amplitude / calibrated readout"); ax.set_ylabel("fraction"); ax.set_title(qubit.name); ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(out_dir / "power_key.png", dpi=150); plt.close(fig)

    if p_eg[0] > MAX_CONTROL or ("pi_contrast" in report and report["pi_contrast"] < MIN_CONTRAST):
        report.update(code="STOP_CONTROL", message="the control or the pi pulse is off: check the qubit before reading anything else")
    elif onset is None:
        report.update(code="NO_TRANSITION", message="no rise above the control up to x2")
    elif not flips:
        report.update(code="TRANSITION_NO_PI_TEST", message="the transition is there; this qubit had no pi test")
    elif flips["6.8"]["err"] <= MAX_FLIP_ERR:
        report.update(code="TRANSITION_PI_RESOLVED", message=f"transition present; the pi pulse flips {flips['6.8']['flip']:.2f} of the e-like signal after x6.8")
    else:
        report.update(code="TRANSITION_PI_UNRESOLVED", message="transition present, but the pi test is too noisy to read")
    return report


if __name__ == "__main__":
    common.run_cli("d2_power_key", build, estimate, analyse, __doc__)
