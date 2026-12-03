"""Plain T1 check on Q6, with no strong pulse anywhere in the job.

T1 read 92-106 us at 14:15 and 32-56 us at 15:57 on 2026-11-03, with strong pulses in between. This asks whether it has come back.
Each repeat measures two sequences alternately: a plain one, and one with the zero-amplitude pulse that test F used,
in case that sequence, and not the qubit, gave the low value.
"""
import numpy as np
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))
import common
from f_three_questions import exp_fit

DELAYS_US = (1, 5, 10, 20, 35, 50, 75, 100, 150, 200, 300, 400)
N_SHOTS = 100
N_REPEATS = 3
RESET_NS = 800_000
RING_DOWN_NS = 3000
REFERENCE_T1_US = 92.0           # the lower of the 14:15 values
RECOVERED_ABOVE = 0.7 * REFERENCE_T1_US
MIN_Z = 2.0


def build(machine, qubit):
    from qm.qua import program, declare, declare_stream, for_, for_each_, assign, save, align, wait, stream_processing, fixed, Cast, FUNCTIONS
    assert qubit.name == "Q6"
    common.add_readout_hi(qubit)
    thr = qubit.resonator.operations["readout"].threshold
    delays = [int(d * 1e3) // 4 for d in DELAYS_US]
    with program() as prog:
        n = declare(int); r = declare(int); t = declare(int); m = declare(int)
        I0 = declare(fixed); Q0 = declare(fixed); I = declare(fixed); Q = declare(fixed)
        n_st = declare_stream(); m_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        align()
        with for_(r, 0, r < N_REPEATS, r + 1):
            save(r, n_st)
            for variant in (0, 1):
                with for_each_(t, delays):
                    with for_(n, 0, n < N_SHOTS, n + 1):
                        wait(RESET_NS // 4, qubit.xy.name, qubit.resonator.name)
                        qubit.align()
                        qubit.xy.play("x180")
                        qubit.align()
                        if variant:
                            qubit.resonator.measure(common.BASE_OP, amplitude_scale=0.0, qua_vars=(I0, Q0))
                            qubit.resonator.wait(RING_DOWN_NS // 4)
                            qubit.align()
                        qubit.xy.wait(t)
                        qubit.align()
                        qubit.resonator.measure("readout", qua_vars=(I, Q))
                        assign(m, Cast.to_int(I > thr))
                        save(m, m_st)
                        qubit.resonator.wait(common.DEPLETION_NS // 4)
                        qubit.align()
        with stream_processing():
            n_st.save("n")
            m_st.buffer(N_SHOTS).map(FUNCTIONS.average()).buffer(N_REPEATS, 2, len(delays)).save("p_e")
    return prog


def estimate(qubit):
    ro = qubit.resonator.operations["readout"].length + qubit.resonator.time_of_flight
    x180 = qubit.xy.operations["x180"].length
    shot = RESET_NS + x180 + ro + common.DEPLETION_NS + np.mean(DELAYS_US) * 1e3
    extra = ro + RING_DOWN_NS                                   # only the second variant
    n = N_REPEATS * len(DELAYS_US) * N_SHOTS
    total = n * (2 * shot + extra)
    return total * 1e-9, total * common.SLOPE_MAX * 1e-9


def analyse(data, qubit, out_dir):
    p = np.reshape(data["p_e"], (N_REPEATS, 2, len(DELAYS_US)))
    sigma = lambda y, n: np.sqrt(np.clip(y * (1 - y), 1e-3, None) / n)
    per_repeat = [[exp_fit(DELAYS_US, p[r, v], sigma(p[r, v], N_SHOTS), True, 90.0) for v in (0, 1)] for r in range(N_REPEATS)]
    plain, zero = p[:, 0].mean(axis=0), p[:, 1].mean(axis=0)
    fit_plain = exp_fit(DELAYS_US, plain, sigma(plain, N_REPEATS * N_SHOTS), True, 90.0)
    fit_zero = exp_fit(DELAYS_US, zero, sigma(zero, N_REPEATS * N_SHOTS), True, 90.0)
    spread = float(np.std([per_repeat[r][0]["T"] for r in range(N_REPEATS)], ddof=1))

    plt = common.figure()
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(DELAYS_US, plain, "o-", label=f"plain: {fit_plain['T']:.0f} us")
    ax.plot(DELAYS_US, zero, "s-", label=f"with zero-amplitude pulse: {fit_zero['T']:.0f} us")
    ax.set_xlabel("delay (us)"); ax.set_ylabel("reads e"); ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(out_dir / "t1_check.png", dpi=150); plt.close(fig)

    err = max(fit_plain["err"], spread / np.sqrt(N_REPEATS))
    gap = fit_plain["T"] - fit_zero["T"]
    report = dict(T1_plain_us=fit_plain["T"], T1_plain_err=fit_plain["err"], amplitude=fit_plain["amplitude"], T1_zero_pulse_us=fit_zero["T"], T1_zero_pulse_err=fit_zero["err"],
                  plain_per_repeat_us=[per_repeat[r][0]["T"] for r in range(N_REPEATS)], zero_per_repeat_us=[per_repeat[r][1]["T"] for r in range(N_REPEATS)],
                  spread_between_repeats_us=spread, zero_pulse_shortens=bool(gap > MIN_Z * np.hypot(fit_plain["err"], fit_zero["err"])), plain=plain.tolist(), zero=zero.tolist())
    if fit_plain["amplitude"] < 0.4 or fit_plain["T"] != fit_plain["T"]:
        report.update(code="STOP_CONTROL", message="no clean decay: check the qubit or the program")
    elif fit_plain["T"] - MIN_Z * err >= RECOVERED_ABOVE:
        report.update(code="T1_BACK", message=f"T1 is back above {RECOVERED_ABOVE:.0f} us")
    elif fit_plain["T"] + MIN_Z * err < RECOVERED_ABOVE:
        report.update(code="T1_STILL_LOW", message=f"T1 is still below {RECOVERED_ABOVE:.0f} us: hold strong pulses and tell the instructor")
    else:
        report.update(code="UNCLEAR", message="T1 is too uncertain to call")
    return report


if __name__ == "__main__":
    common.run_cli("g_t1_check", build, estimate, analyse, __doc__)
