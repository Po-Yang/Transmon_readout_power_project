"""Test C: does the compilation of a Y gate change the result on this machine?

After Vezvaee et al., PRX Quantum 6, 020348: prepare |+i> or |-i>, apply N YY pairs, unprepare, and measure.
Y_asym = X Rz(-pi) sends the two states through different poles, so T1 should separate them.
Y_sym = Rz(pi/2) X Rz(-pi/2) and a physical Y keep them in the equatorial plane, so they should stay together.
"""
import numpy as np
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))
import common

COMPILATIONS = ("asym", "sym", "phys")
N_PAIRS = [0, 25, 50, 100, 200, 300, 400, 500]
N_SHOTS = 300
LATE = 4                         # pairs from this index on carry the comparison
PAIR_NS = (156, 200)             # one YY pair including loop time: assumed
MIN_Z = 3.0


def play_y(qubit, compilation):
    if compilation == "asym":
        qubit.xy.frame_rotation(-np.pi)
        qubit.xy.play("x180")
    elif compilation == "sym":
        qubit.xy.frame_rotation(-np.pi / 2)
        qubit.xy.play("x180")
        qubit.xy.frame_rotation(np.pi / 2)
    else:
        qubit.xy.play("y180")


def build(machine, qubit):
    from qm.qua import program, declare, declare_stream, for_, for_each_, assign, save, align, stream_processing, fixed, Cast, reset_frame
    thr = qubit.resonator.operations["readout"].threshold
    with program() as prog:
        n = declare(int); i = declare(int); pairs = declare(int); m = declare(int)
        I = declare(fixed); Q = declare(fixed)
        n_st = declare_stream(); m_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        align()
        with for_(n, 0, n < N_SHOTS, n + 1):
            save(n, n_st)
            for compilation in COMPILATIONS:
                for prep, unprep in (("-x90", "x90"), ("x90", "-x90")):     # |+i>, then |-i>
                    with for_each_(pairs, N_PAIRS):
                        qubit.reset("thermal", False)
                        qubit.align()
                        reset_frame(qubit.xy.name)
                        qubit.xy.play(prep)
                        with for_(i, 0, i < pairs, i + 1):
                            play_y(qubit, compilation)
                            play_y(qubit, compilation)
                        qubit.xy.play(unprep)
                        qubit.align()
                        qubit.resonator.measure("readout", qua_vars=(I, Q))
                        assign(m, Cast.to_int(I > thr))
                        save(m, m_st)
                        qubit.resonator.wait(common.DEPLETION_NS // 4)
                        qubit.align()
        with stream_processing():
            n_st.save("n")
            m_st.buffer(len(COMPILATIONS), 2, len(N_PAIRS)).average().save("p_e")   # (compilation, state, pairs)
    return prog


def estimate(qubit):
    ro = qubit.resonator.operations["readout"].length + qubit.resonator.time_of_flight + common.DEPLETION_NS
    x90 = qubit.xy.operations["x90"].length
    n = N_SHOTS * len(COMPILATIONS) * 2 * len(N_PAIRS)
    mean_pairs = np.mean(N_PAIRS)
    nominal = qubit.thermalization_time + 2 * x90 + mean_pairs * PAIR_NS[0] + ro
    upper = qubit.thermalization_time + 2 * x90 + mean_pairs * PAIR_NS[1] + ro
    return n * nominal * 1e-9, n * upper * common.SLOPE_MAX * 1e-9


def analyse(data, qubit, out_dir):
    F = 1 - np.reshape(data["p_e"], (len(COMPILATIONS), 2, len(N_PAIRS)))
    err = np.sqrt(np.clip(F * (1 - F), 1e-4, None) / N_SHOTS)
    gaps = {}
    for j, name in enumerate(COMPILATIONS):
        gap = F[j, 1] - F[j, 0]                         # |-i> minus |+i>
        sig = np.sqrt(err[j, 0] ** 2 + err[j, 1] ** 2)
        w = 1 / sig[LATE:] ** 2
        gaps[name] = dict(gap=gap.tolist(), late_gap=float(np.sum(w * gap[LATE:]) / np.sum(w)), late_err=float(1 / np.sqrt(np.sum(w))))
    excess = abs(gaps["asym"]["late_gap"]) - abs(gaps["sym"]["late_gap"])
    excess_err = float(np.hypot(gaps["asym"]["late_err"], gaps["sym"]["late_err"]))
    z_asym = abs(gaps["asym"]["late_gap"]) / gaps["asym"]["late_err"]

    plt = common.figure()
    fig, ax = plt.subplots(figsize=(6, 4))
    t_us = np.array(N_PAIRS) * PAIR_NS[0] * 1e-3
    for j, name in enumerate(COMPILATIONS):
        for s, (label, style) in enumerate((("|+i>", "o-"), ("|-i>", "s--"))):
            ax.errorbar(t_us, F[j, s], yerr=err[j, s], fmt=style, ms=3, label=f"{name} {label}")
    ax.set_xlabel("sequence time (us, assuming 156 ns per pair)"); ax.set_ylabel("fidelity"); ax.legend(fontsize=7)
    fig.tight_layout(); fig.savefig(out_dir / "virtual_z.png", dpi=150); plt.close(fig)

    report = dict(gaps=gaps, excess=excess, excess_err=excess_err, z_asym=float(z_asym), fidelity_start=F[:, :, 0].tolist(),
                  fidelity_end=F[:, :, -1].tolist())
    if F[:, :, 0].min() < 0.7:
        report.update(code="STOP_CONTROL", message="fidelity without any Y gate is too low: check the qubit or the program")
    elif z_asym >= MIN_Z and excess >= MIN_Z * excess_err:
        report.update(code="ASYM_SEEN", message="the asymmetric compilation separates the states and the symmetric one does not")
    else:
        report.update(code="NO_DIFFERENCE", message="no compilation effect at this sensitivity")
    return report


if __name__ == "__main__":
    common.run_cli("c_virtual_z", build, estimate, analyse, __doc__)
