"""Test B: does real-time T1 tracking run on this machine, and does T1 move faster than a normal scan can see?

After Berritta et al., arXiv:2506.09576. The real-time loop picks each wait from a running estimate, with
a simpler update than the paper's: survival adds tau to the time at risk, decay adds one event and tau / 2.
That only has to choose sensible waits. The exact posterior with readout errors is computed afterwards from
the recorded shots, which also checks the real-time estimates.
"""
import numpy as np
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))
import common

C = 0.51                         # tau = C x estimate, from the paper
K0 = 3
N_EST = 3000
N_CYCLES = 50
N_RECORD = 300                   # estimates whose every shot is kept
TAU_MIN, TAU_MAX = 4, 50_000     # clock cycles: 16 ns and 200 us
UNIT_MS = 8.0                    # theta in units of 8 ms and k in units of 8, so all values fit fixed point
CYCLE_IN_UNIT = 4e-6 / UNIT_MS   # one clock cycle, in theta units
DELAYS_US = np.linspace(4, 200, 20)
N_FIXED = 150                    # shots per delay of the ordinary T1 scan used as a reference
RT_NS = (300, 1000)              # real-time arithmetic per cycle: assumed
MIN_RATIO, MIN_P = 1.3, 0.01


def build(machine, qubit):
    from qm.qua import (program, declare, declare_stream, for_, for_each_, assign, save, align, stream_processing,
                        fixed, Cast, if_, else_, Math)
    thr = qubit.resonator.operations["readout"].threshold
    theta0 = K0 * qubit.T1 * 1e3 / UNIT_MS              # seconds -> ms -> units
    k0 = K0 / UNIT_MS
    to_cycles = int(C * 1e-3 / 4e-9)                    # C x one ms, in clock cycles
    delays = [int(d * 1e3) // 4 for d in DELAYS_US]
    with program() as prog:
        est = declare(int); c = declare(int); tau = declare(int); code = declare(int)
        m = declare(int); last = declare(int, value=0); count = declare(int)
        theta = declare(fixed); k = declare(fixed); ratio = declare(fixed); I = declare(fixed); Q = declare(fixed)
        n_st = declare_stream(); fixed_st = declare_stream(); code_st = declare_stream()
        theta_st = declare_stream(); k_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        align()

        def shot():
            with if_(last == 0):                        # the last outcome stands in for a reset
                qubit.xy.play("x180")
            qubit.align()
            qubit.xy.wait(tau)
            qubit.align()
            qubit.resonator.measure("readout", qua_vars=(I, Q))
            assign(m, Cast.to_int(I > thr))
            assign(last, m)

        # an ordinary T1 scan, as the reference
        with for_each_(tau, delays):
            assign(count, 0)
            with for_(c, 0, c < N_FIXED, c + 1):
                shot()
                assign(count, count + m)
                qubit.resonator.wait(common.DEPLETION_NS // 4)
                qubit.align()
            save(count, fixed_st)
        # the tracked estimates
        with for_(est, 0, est < N_EST, est + 1):
            save(est, n_st)
            assign(theta, theta0)
            assign(k, k0)
            with for_(c, 0, c < N_CYCLES, c + 1):
                assign(ratio, Math.div(theta, k))       # the estimate in ms; at most 3.6 by the choice of units
                assign(tau, Cast.mul_int_by_fixed(to_cycles, ratio))
                with if_(tau < TAU_MIN):
                    assign(tau, TAU_MIN)
                with if_(tau > TAU_MAX):
                    assign(tau, TAU_MAX)
                shot()
                with if_(est < N_RECORD):
                    assign(code, tau * 2 + m)
                    save(code, code_st)
                with if_(m == 1):
                    assign(theta, theta + Cast.mul_fixed_by_int(CYCLE_IN_UNIT, tau))
                with else_():
                    assign(k, k + 1.0 / UNIT_MS)
                    assign(theta, theta + Cast.mul_fixed_by_int(CYCLE_IN_UNIT / 2, tau))
                qubit.resonator.wait(common.DEPLETION_NS // 4)
                qubit.align()
            save(theta, theta_st)
            save(k, k_st)
        with stream_processing():
            n_st.save("n")
            fixed_st.buffer(len(delays)).save("fixed_count")
            code_st.buffer(N_RECORD, N_CYCLES).save("code")
            theta_st.buffer(N_EST).save("theta")
            k_st.buffer(N_EST).save("k")
    return prog


def estimate(qubit):
    ro = qubit.resonator.operations["readout"].length + qubit.resonator.time_of_flight + common.DEPLETION_NS
    x180 = qubit.xy.operations["x180"].length
    tracked = N_EST * N_CYCLES * (C * qubit.T1 * 1e9 + ro + x180 / 2 + RT_NS[0])
    tracked_max = N_EST * N_CYCLES * (C * qubit.T1 * 1e9 + ro + x180 + RT_NS[1])
    scan = len(DELAYS_US) * N_FIXED * (DELAYS_US.mean() * 1e3 + ro + x180 + RT_NS[0])
    return (tracked + scan) * 1e-9, (tracked_max + scan) * common.SLOPE_MAX * 1e-9


def fit_reference(counts):
    from scipy.optimize import curve_fit
    p = np.asarray(counts, float) / N_FIXED
    f = lambda t, a, T1, b: a * np.exp(-t / T1) + b
    popt, pcov = curve_fit(f, DELAYS_US, p, p0=[p[0] - p[-1], 60.0, p[-1]], bounds=([0, 1, 0], [1, 1000, 1]), maxfev=20000)
    a, T1, b = popt
    return dict(T1_us=float(T1), T1_err_us=float(np.sqrt(pcov[1, 1])), amplitude=float(a), floor=float(b))


GRID_GAMMA = np.geomspace(1 / 2000.0, 1 / 2.0, 400)     # per us


def posterior_T1(tau_us, m, T1_prior_us, alpha, beta):
    """Exact posterior on a grid, from a gamma prior, with readout errors in the likelihood."""
    log_p = (K0 - 1) * np.log(GRID_GAMMA) - GRID_GAMMA * K0 * T1_prior_us + np.log(GRID_GAMMA)  # log grid weight
    survive = beta + (1 - alpha - beta) * np.exp(-np.outer(GRID_GAMMA, tau_us))
    log_p = log_p + np.sum(np.log(np.where(m == 1, survive, 1 - survive)), axis=1)
    p = np.exp(log_p - log_p.max())
    return float(1 / (np.sum(p * GRID_GAMMA) / np.sum(p)))


def fluctuation_test(series, block=20, n_perm=2000, seed=0):
    """Do averages over `block` consecutive estimates scatter more than the same estimates in random order?"""
    rng = np.random.default_rng(seed)
    n = len(series) // block
    x = np.log(series[:n * block])
    observed = x.reshape(n, block).mean(axis=1).var(ddof=1)
    null = np.array([rng.permutation(x).reshape(n, block).mean(axis=1).var(ddof=1) for _ in range(n_perm)])
    return dict(ratio=float(observed / null.mean()), p=float((1 + np.sum(null >= observed)) / (n_perm + 1)))


def analyse(data, qubit, out_dir):
    ref = fit_reference(np.ravel(data["fixed_count"]))
    theta, k = np.ravel(data["theta"]), np.ravel(data["k"])
    rt_us = theta / k * 1e3                             # same units of 8, so the ratio is the estimate in ms
    code = np.reshape(data["code"], (N_RECORD, N_CYCLES)).astype(int)
    tau_us, m = (code // 2) * 4e-3, code % 2
    alpha, beta = max(1 - ref["amplitude"] - ref["floor"], 0.0), ref["floor"]
    exact_us = np.array([posterior_T1(tau_us[i], m[i], qubit.T1 * 1e6, alpha, beta) for i in range(N_RECORD)])
    fluct = fluctuation_test(rt_us)
    agreement = float(np.corrcoef(np.log(exact_us), np.log(rt_us[:N_RECORD]))[0, 1])
    cycle_ms = 1e-3 * (C * ref["T1_us"] + 5.4 + 0.3) * N_CYCLES

    plt = common.figure()
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.6))
    t_s = np.arange(N_EST) * cycle_ms * 1e-3
    axes[0].plot(t_s, rt_us, lw=0.3, label="one estimate")
    n = len(rt_us) // 20
    axes[0].plot(t_s[:n * 20:20], rt_us[:n * 20].reshape(n, 20).mean(axis=1), lw=1, label="20 estimates")
    axes[0].axhline(ref["T1_us"], color="k", ls=":", label="ordinary scan"); axes[0].set_xlabel("time (s)")
    axes[0].set_ylabel("$T_1$ estimate (us)"); axes[0].legend(fontsize=8)
    axes[1].plot(exact_us, rt_us[:N_RECORD], ".", ms=2); axes[1].set_xlabel("offline posterior (us)")
    axes[1].set_ylabel("real-time estimate (us)")
    fig.tight_layout(); fig.savefig(out_dir / "tracking.png", dpi=150); plt.close(fig)

    median = float(np.median(rt_us))
    report = dict(reference=ref, alpha=alpha, beta=beta, median_rt_us=median, median_exact_us=float(np.median(exact_us)),
                  rt_exact_correlation=agreement, ms_per_estimate=cycle_ms, fluctuation=fluct)
    if ref["amplitude"] < 0.4 or not 10 <= ref["T1_us"] <= 500:
        report.update(code="STOP_CONTROL", message="the ordinary T1 scan is wrong: check the qubit or the program")
    elif not 0.4 <= median / ref["T1_us"] <= 2.5:
        report.update(code="RT_BROKEN", message="real-time estimates disagree with the ordinary scan: the QUA arithmetic needs work")
    elif fluct["ratio"] >= MIN_RATIO and fluct["p"] < MIN_P:
        report.update(code="FLUCTUATION_SEEN", message="T1 moves on a timescale this method resolves")
    else:
        report.update(code="STATIC", message="tracking works, but T1 did not move visibly in this window")
    return report


if __name__ == "__main__":
    common.run_cli("b_t1_tracking", build, estimate, analyse, __doc__)
