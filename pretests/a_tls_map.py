"""Test A: is there a TLS landscape to map, and do flux pulses behave well enough to map it?

A map of excited-state survival against qubit frequency and laboratory time, after Berritta et al.,
arXiv:2608.02086. Each point is N_CYCLES single shots at a fixed wait: this test leaves out the adaptive
Bayesian part, which test B checks, so a bad result here is about the physics and the flux line.
"""
import numpy as np
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))
import common

FLUX_OP = "flux_probe"
V_MAX = 0.25                     # V, so that amp() stays below 1 over the whole scan
DETUNINGS_MHZ = np.arange(1, 101)
N_CYCLES = 30
N_SWEEPS = 60
MIN_WAIT = 4                     # clock cycles, for the zero-wait reference
RT_NS = (100, 500)               # real-time arithmetic per cycle: assumed


def wait_cycles(qubit):
    return int(qubit.T1 * 1e9 / 2) // 4


def columns(qubit):
    """(flux amplitude scale, wait in cycles): zero-wait reference, wait reference, then the scan."""
    quad = abs(qubit.freq_vs_flux_01_quad_term)
    t = wait_cycles(qubit)
    scales = [float(np.sqrt(d * 1e6 / quad) / V_MAX) for d in DETUNINGS_MHZ]
    assert max(scales) < 1, max(scales)
    return [0.0, 0.0] + scales, [MIN_WAIT, t] + [t] * len(scales)


def build(machine, qubit):
    from quam.components.pulses import SquarePulse
    from qm.qua import program, declare, declare_stream, for_, for_each_, assign, save, align, stream_processing, fixed, Cast, if_
    qubit.z.operations[FLUX_OP] = SquarePulse(length=16, amplitude=V_MAX)
    scales, waits = columns(qubit)
    thr = qubit.resonator.operations["readout"].threshold
    with program() as prog:
        sweep = declare(int); c = declare(int); t = declare(int); count = declare(int)
        a = declare(fixed); I = declare(fixed); Q = declare(fixed)
        m = declare(int); last = declare(int, value=0)
        n_st = declare_stream(); count_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        align()
        with for_(sweep, 0, sweep < N_SWEEPS, sweep + 1):
            save(sweep, n_st)
            with for_each_((a, t), (scales, waits)):
                assign(count, 0)
                with for_(c, 0, c < N_CYCLES, c + 1):
                    with if_(last == 0):                # the last outcome stands in for a reset
                        qubit.xy.play("x180")
                    qubit.align()
                    qubit.z.play(FLUX_OP, amplitude_scale=a, duration=t)
                    qubit.align()
                    qubit.resonator.measure("readout", qua_vars=(I, Q))
                    assign(m, Cast.to_int(I > thr))
                    assign(count, count + m)
                    assign(last, m)
                    qubit.resonator.wait(common.DEPLETION_NS // 4)
                    qubit.align()
                save(count, count_st)
        with stream_processing():
            n_st.save("n")
            count_st.buffer(N_SWEEPS, len(scales)).save("count")
    return prog


def estimate(qubit):
    ro = qubit.resonator.operations["readout"].length + qubit.resonator.time_of_flight
    x180 = qubit.xy.operations["x180"].length
    t = wait_cycles(qubit) * 4
    n_col = len(DETUNINGS_MHZ) + 1                      # the zero-wait column adds almost nothing
    per_cycle = [t + ro + common.DEPLETION_NS + x180 / 2 + RT_NS[0], t + ro + common.DEPLETION_NS + x180 + RT_NS[1]]
    n = N_SWEEPS * n_col * N_CYCLES
    return n * per_cycle[0] * 1e-9, n * per_cycle[1] * common.SLOPE_MAX * 1e-9


def analyse(data, qubit, out_dir):
    P = np.reshape(data["count"], (N_SWEEPS, len(DETUNINGS_MHZ) + 2)) / N_CYCLES
    tau_us = wait_cycles(qubit) * 4e-3
    p0, p_ref, scan = P[:, 0].mean(), P[:, 1].mean(), P[:, 2:]
    beta = qubit.resonator.confusion_matrix[0][1]
    gamma = lambda p: -np.log(np.clip((p - beta) / max(p0 - beta, 1e-3), 1e-3, 1)) / tau_us
    T1_ref = float(1 / max(gamma(p_ref), 1e-6))
    mean = scan.mean(axis=0)
    sig = np.sqrt(np.clip(mean * (1 - mean), 1e-4, None) / (N_CYCLES * N_SWEEPS))
    # a defect shows up as a dip below the local baseline
    baseline = np.array([np.median(mean[max(i - 10, 0):i + 11]) for i in range(len(mean))])
    z = (baseline - mean) / sig
    dips = [int(DETUNINGS_MHZ[i]) for i in range(1, len(z) - 1) if z[i] >= 5 and max(z[i - 1], z[i + 1]) >= 3]
    # telegraph switching shows up as more scatter over time than binomial counting allows
    var_expected = np.clip(mean * (1 - mean), 1e-4, None) / N_CYCLES
    overdispersion = scan.var(axis=0, ddof=1) / var_expected
    from scipy.stats import chi2
    p_values = chi2.sf(overdispersion * (N_SWEEPS - 1), N_SWEEPS - 1)
    switching = [int(DETUNINGS_MHZ[i]) for i in np.nonzero(p_values < 1e-3 / len(mean))[0]]

    plt = common.figure()
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    im = axes[0].imshow(scan, aspect="auto", origin="lower", extent=[DETUNINGS_MHZ[0], DETUNINGS_MHZ[-1], 0, N_SWEEPS], vmin=0, vmax=1)
    axes[0].set_xlabel("detuning below sweet spot (MHz, from stored flux curve)"); axes[0].set_ylabel("sweep")
    fig.colorbar(im, ax=axes[0], label="$P_e$ after wait")
    axes[1].plot(DETUNINGS_MHZ, mean, label="mean over sweeps"); axes[1].plot(DETUNINGS_MHZ, baseline, label="local baseline")
    axes[1].axhline(p_ref, color="k", ls=":", label="no flux pulse")
    axes[1].set_xlabel("detuning (MHz)"); axes[1].set_ylabel("$P_e$"); axes[1].legend(fontsize=8)
    fig.tight_layout(); fig.savefig(out_dir / "map.png", dpi=150); plt.close(fig)

    near = float(mean[:5].mean())
    report = dict(p_zero_wait=float(p0), p_ref=float(p_ref), T1_ref_us=T1_ref, p_near_sweet_spot=near,
                  dips_mhz=dips, switching_mhz=switching, median_overdispersion=float(np.median(overdispersion)),
                  T1_scan_us=(1 / np.maximum(gamma(mean), 1e-6)).tolist(), mean_scan=mean.tolist())
    if p0 < 0.7 or not 10 <= T1_ref <= 500:
        report.update(code="STOP_CONTROL", message="references without flux are wrong: check the qubit or the program")
    elif near < p_ref - 0.15:
        report.update(code="FLUX_PROBLEM", message="small flux pulses already lower the signal: the flux line needs calibration first")
    elif dips or switching:
        report.update(code="TLS_SEEN", message="the map has structure: worth building the adaptive version")
    else:
        report.update(code="FLAT", message="no structure at this sensitivity in this range")
    return report


if __name__ == "__main__":
    common.run_cli("a_tls_map", build, estimate, analyse, __doc__)
