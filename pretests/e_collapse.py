"""Test E: is the transition set by the photon number in the resonator?

A strong pulse at a chosen frequency and amplitude, a ring-down, then the calibrated readout. Pumped population
is read the same way for both states. Prepared g: the fraction that reads e. Prepared e: a pi pulse after the
strong pulse sends the part still in |e> to |g>, so what still reads e has left it.

The linear resonator of written HW4 predicts n = a^2 / (1 + (2 x / kappa)^2), with x the distance from that state's
resonance. If the photon number sets the transition, the threshold amplitude follows 20 log10(a) = y0 + 10 log10(1 + (2 x / kappa)^2)
with one free number y0, and g and e lie on one curve, with their resonances 2 chi apart. No prediction is fitted beyond that.
"""
import numpy as np
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))
import common

KAPPA_MHZ = 0.59                 # Q6 linewidth used in this run, from the 02a fit of 2026-10-07; corrected value 0.31 (README)
OFFSETS_MHZ = (-1.1, -0.825, -0.55, -0.275, 0.0, 0.275, 0.55)
AMPS = (1, 1.3, 1.7, 2.2, 2.9, 3.8, 5, 6.8)  # x6.8 is -20 dBm, the agreed top
N_SHOTS = 150
RESET_NS = 500_000
RING_DOWN_NS = 3000
MIN_RISE = 0.25                  # the threshold is where the signal has risen this much above its baseline
N_BOOT = 300
MAX_RMS_DB = 1.5                 # how well the model must describe the thresholds
MAX_RMS_RATIO = 0.6              # and how much better than no frequency dependence at all
MIN_POINTS = 8
MIN_PER_STATE = 3
MAX_CONTROL = 0.25
MIN_CONTRAST = 0.5


def settings():
    """(frequency offset MHz, amplitude, pi after the pulse for prepared e). The references have no strong pulse."""
    grid = [(d, a, 1) for d in OFFSETS_MHZ for a in AMPS]
    return [(0.0, 0, 0), (0.0, 0, 1)] + grid + [(0.0, 0, 1)]


def build(machine, qubit):
    from qm.qua import (program, declare, declare_stream, for_, for_each_, save, align, wait, if_, stream_processing, fixed, update_frequency)
    assert qubit.name == "Q6", "the linewidth and offsets here are for Q6"
    common.add_readout_hi(qubit)
    table = settings()
    if0 = int(qubit.resonator.intermediate_frequency)
    freqs = [int(if0 + d * 1e6) for d, _, _ in table]
    scales = [float(a) / common.BASE_SCALE for _, a, _ in table]
    flags = [p for _, _, p in table]
    assert max(scales) < 2, scales
    with program() as prog:
        n = declare(int); f = declare(int); pi_after = declare(int); sc = declare(fixed)
        I0 = declare(fixed); Q0 = declare(fixed); I = declare(fixed); Q = declare(fixed)
        n_st = declare_stream(); I_st = declare_stream(); Q_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        align()
        with for_each_((f, sc, pi_after), (freqs, scales, flags)):
            with for_(n, 0, n < N_SHOTS, n + 1):
                save(n, n_st)
                for prepared in (0, 1):
                    wait(RESET_NS // 4, qubit.xy.name, qubit.resonator.name)
                    qubit.align()
                    if prepared:
                        qubit.xy.play("x180")
                    qubit.align()
                    update_frequency(qubit.resonator.name, f)
                    qubit.resonator.measure(common.BASE_OP, amplitude_scale=sc, qua_vars=(I0, Q0))
                    update_frequency(qubit.resonator.name, if0)
                    qubit.resonator.wait(RING_DOWN_NS // 4)
                    qubit.align()
                    if prepared:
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
            I_st.buffer(len(table), N_SHOTS, 2).save("I")                # (setting, shot, prepared)
            Q_st.buffer(len(table), N_SHOTS, 2).save("Q")
    return prog


def estimate(qubit):
    ro = qubit.resonator.operations["readout"].length + qubit.resonator.time_of_flight
    x180 = qubit.xy.operations["x180"].length
    shot = RESET_NS + 2 * x180 + 2 * ro + RING_DOWN_NS + common.DEPLETION_NS
    n = len(settings()) * 2 * N_SHOTS
    return n * shot * 1e-9, n * shot * common.SLOPE_MAX * 1e-9


def threshold_amp(rise):
    """First upward crossing of MIN_RISE against log amplitude. None if it starts above it or never gets there."""
    if rise[0] >= MIN_RISE or rise.max() < MIN_RISE:
        return None
    k = int(np.argmax(rise >= MIN_RISE))
    logs = np.log(AMPS)
    return float(np.exp(np.interp(MIN_RISE, [rise[k - 1], rise[k]], [logs[k - 1], logs[k]])))


def model_db(offset, center):
    return 10 * np.log10(1 + (2 * (offset - center) / KAPPA_MHZ) ** 2)


def fit_collapse(points, two_chi, delta0=0.0):
    """points: (state, offset, threshold dB, error dB). One free number, y0, shared by both states."""
    y = np.array([p[2] for p in points])
    w = 1 / np.maximum([p[3] for p in points], 0.3) ** 2
    pred = np.array([model_db(p[1], delta0 + (two_chi if p[0] == "e" else 0.0)) for p in points])
    y0 = float(np.sum(w * (y - pred)) / np.sum(w))
    residual = y - pred - y0
    rms = float(np.sqrt(np.sum(w * residual ** 2) / np.sum(w)))
    flat = float(np.sum(w * y) / np.sum(w))
    rms_flat = float(np.sqrt(np.sum(w * (y - flat) ** 2) / np.sum(w)))
    return dict(y0_db=y0, rms_db=rms, rms_flat_db=rms_flat, residual_db=residual.tolist())


def analyse(data, qubit, out_dir):
    table = settings()
    shape = (len(table), N_SHOTS, 2)
    I, Q = np.reshape(data["I"], shape), np.reshape(data["Q"], shape)
    theta = float(np.arctan2(Q[0, :, 1].mean() - Q[0, :, 0].mean(), I[0, :, 1].mean() - I[0, :, 0].mean()))
    x = I * np.cos(theta) + Q * np.sin(theta)
    t = common.balanced_threshold(x[0, :, 0], x[0, :, 1])       # g and e blobs of the first reference
    e_like = (x > t).mean(axis=1)                               # (setting, prepared)
    baseline = 0.5 * (e_like[1] + e_like[-1])                   # no strong pulse, with the pi for prepared e
    grid = e_like[2:-1].reshape(len(OFFSETS_MHZ), len(AMPS), 2)
    contrast = float(e_like[0, 1] - e_like[0, 0])

    two_chi = 2 * qubit.chi * 1e-6                              # QUAM chi is half the g-e separation
    rng = np.random.default_rng(0)
    points, thresholds = [], {}
    for s, state in enumerate("ge"):
        for j, offset in enumerate(OFFSETS_MHZ):
            amp = threshold_amp(grid[j, :, s] - baseline[s])
            thresholds[f"{state}|{offset}"] = amp
            if amp is None:
                continue
            boot = [threshold_amp(rng.binomial(N_SHOTS, grid[j, :, s]) / N_SHOTS - baseline[s]) for _ in range(N_BOOT)]
            boot = [20 * np.log10(b) for b in boot if b is not None]
            err = float(np.std(boot)) if len(boot) > 10 else 3.0
            points.append((state, offset, float(20 * np.log10(amp)), err))

    report = dict(two_chi_mhz=two_chi, kappa_mhz=KAPPA_MHZ, contrast=contrast, baseline_g=float(baseline[0]), baseline_e=float(baseline[1]),
                  thresholds=thresholds, points=[list(p) for p in points], offsets=list(OFFSETS_MHZ), amps=list(AMPS), grid=grid.tolist())
    n_g = sum(p[0] == "g" for p in points)
    n_e = sum(p[0] == "e" for p in points)
    enough = len(points) >= MIN_POINTS and n_g >= MIN_PER_STATE and n_e >= MIN_PER_STATE
    best = None
    if points:
        report["fit_no_free_center"] = fit_collapse(points, two_chi)
        scan = np.arange(-0.3, 0.301, 0.025)
        fits = [fit_collapse(points, two_chi, d) for d in scan]
        k = int(np.argmin([g["rms_db"] for g in fits]))
        best = dict(fits[k], delta0_mhz=float(scan[k]))
        report["fit_free_center"] = best
    # the two sharpest single predictions, read off directly
    ratio = lambda a, b: (a / b) if a and b else None
    report["predicted_e_over_g_at_g_dip"] = float(np.sqrt(1 + (2 * two_chi / KAPPA_MHZ) ** 2))
    report["measured_e_over_g_at_0"] = ratio(thresholds.get("e|0.0"), thresholds.get("g|0.0"))
    report["measured_g_over_e_at_-0.55"] = ratio(thresholds.get("g|-0.55"), thresholds.get("e|-0.55"))

    plt = common.figure()
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    photons = lambda offset, center, amp: amp ** 2 / (1 + (2 * (offset - center) / KAPPA_MHZ) ** 2)
    center = {"g": 0.0, "e": two_chi}
    style = {"g": "o", "e": "s"}
    for s, state in enumerate("ge"):
        for j, offset in enumerate(OFFSETS_MHZ):
            axes[0].plot([photons(offset, center[state], a) for a in AMPS], grid[j, :, s] - baseline[s], style[state], ms=3,
                         color=plt.cm.viridis(j / (len(OFFSETS_MHZ) - 1)), label=f"{state}, {offset:+.3f}" if s == 0 else None)
    axes[0].set_xscale("log"); axes[0].axhline(MIN_RISE, color="k", ls=":")
    axes[0].set_xlabel("predicted photons (relative to x1 on resonance)"); axes[0].set_ylabel("rise above baseline"); axes[0].legend(fontsize=6, title="MHz")
    if points:
        grid_x = np.linspace(min(OFFSETS_MHZ) - 0.1, max(OFFSETS_MHZ) + 0.1, 200)
        y0 = report["fit_no_free_center"]["y0_db"]
        for state in "ge":
            sel = [p for p in points if p[0] == state]
            axes[1].errorbar([p[1] for p in sel], [p[2] for p in sel], yerr=[p[3] for p in sel], fmt=style[state], label=f"measured {state}")
            axes[1].plot(grid_x, y0 + model_db(grid_x, center[state]), label=f"model {state}")
    axes[1].set_ylim(-1, 20); axes[1].set_xlabel("pulse frequency offset (MHz)"); axes[1].set_ylabel("threshold amplitude (dB above x1)"); axes[1].legend(fontsize=7)
    fig.tight_layout(); fig.savefig(out_dir / "collapse.png", dpi=150); plt.close(fig)

    if e_like[0, 0] > MAX_CONTROL or contrast < MIN_CONTRAST:
        report.update(code="STOP_CONTROL", message="the references are off: check the qubit or the program")
    elif not enough:
        report.update(code="TOO_FEW_THRESHOLDS", message="not enough curves crossed the threshold inside the amplitude range to test the model")
    else:
        fit = report["fit_no_free_center"]
        good = fit["rms_db"] <= MAX_RMS_DB and fit["rms_db"] <= MAX_RMS_RATIO * fit["rms_flat_db"]
        good_free = best["rms_db"] <= MAX_RMS_DB and best["rms_db"] <= MAX_RMS_RATIO * best["rms_flat_db"]
        if good:
            report.update(code="COLLAPSE", message="g and e thresholds follow the photon-number prediction, with no free centre")
        elif good_free:
            report.update(code="COLLAPSE_WITH_OFFSET", message=f"thresholds follow the prediction once the resonance is shifted by {best['delta0_mhz']:+.3f} MHz")
        elif best["rms_db"] <= MAX_RMS_RATIO * best["rms_flat_db"]:
            report.update(code="FREQUENCY_DEPENDENT", message="thresholds depend on frequency as expected in shape, but scatter more than the model allows")
        else:
            report.update(code="NO_COLLAPSE", message="the photon-number prediction does not describe the thresholds")
    return report


if __name__ == "__main__":
    common.run_cli("e_collapse", build, estimate, analyse, __doc__)
