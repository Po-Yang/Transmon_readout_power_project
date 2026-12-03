"""Key test for A: are the lines in the map real defects, or something else on the chip?

Part 1  Frequency axis: spectroscopy of Q6 during a flux pulse, at the same dwell the map uses.
Part 2  Full T1 decays at the two lines and at a quiet point.
Part 3  The map around both lines with Q3 at its usual bias, moved away by SHIFT_Q3_MHZ, then back.
        A line caused by Q3 moves or vanishes; the 89 MHz region shows any crosstalk onto Q6.

Q3's bias changes only inside this job, and the program restores it. Nothing is saved to the state.
"""
import json, pathlib
import numpy as np
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))
import common

FLUX_OP = "flux_key"
PROBE_OP = "probe_pi"
V_MAX = 0.25
LINES_MHZ = (34, 89)
QUIET_MHZ = 60
PROBE_NS = 400
BUFFER_NS = 100
SETTLE_NS = 100

# Part 1: (nominal detuning in MHz, flux dwell in ns)
AXIS = [(0, 1000), (34, 1000), (34, 25_000), (60, 25_000), (89, 25_000)]
AXIS_OFFSETS_MHZ = np.arange(-15, 15.5, 0.5)
N_AXIS = 150
# Part 2
T1_POINTS_MHZ = (33, 34, 35, 88, 89, 90, QUIET_MHZ)
DELAYS_US = np.geomspace(1, 150, 12)
N_T1 = 150
# Part 3
Q3_NAME = "Q3"
SHIFT_Q3_MHZ = 20
MAP_MHZ = list(range(25, 46)) + list(range(85, 94))
NEAR, FAR = [i for i, f in enumerate(MAP_MHZ) if f <= 45], [i for i, f in enumerate(MAP_MHZ) if f >= 85]
N_MAP_CYCLES = 30
N_MAP_SWEEPS = 20
N_BLOCKS = 3
Q3_SETTLE_NS = 10_000
RT_NS = 300                      # real-time arithmetic per cycle: assumed

MIN_PEAK_Z = 5.0
MIN_LINE_DEPTH = 0.1
MIN_QUBIT_DISTANCE_MHZ = 5.0
T1_RATIO = 0.6


def scale_for(qubit, detuning_mhz):
    v = np.sqrt(detuning_mhz * 1e6 / abs(qubit.freq_vs_flux_01_quad_term))
    assert v / V_MAX < 1, v
    return float(v / V_MAX)


def wait_cycles(qubit):
    return int(qubit.T1 * 1e9 / 2) // 4


def build(machine, qubit):
    from quam.components.pulses import SquarePulse
    from qm.qua import (program, declare, declare_stream, for_, for_each_, assign, save, align, wait, stream_processing, fixed,
                        Cast, if_, update_frequency, set_dc_offset)
    x180 = qubit.xy.operations["x180"]
    qubit.z.operations[FLUX_OP] = SquarePulse(length=16, amplitude=V_MAX)
    # the same pulse area as x180, spread over PROBE_NS, so a narrow line can be resolved
    qubit.xy.operations[PROBE_OP] = SquarePulse(length=PROBE_NS, amplitude=x180.amplitude * x180.length / 2 / PROBE_NS, axis_angle=0)
    thr = qubit.resonator.operations["readout"].threshold
    if0 = int(qubit.xy.intermediate_frequency)
    q3 = machine.qubits[Q3_NAME]
    q3_home = float(q3.z.joint_offset)
    q3_away = q3_home + float(np.sqrt(SHIFT_Q3_MHZ * 1e6 / abs(q3.freq_vs_flux_01_quad_term)))
    tau = wait_cycles(qubit)
    with program() as prog:
        c = declare(int); s = declare(int); t = declare(int); f = declare(int); count = declare(int)
        a = declare(fixed); I = declare(fixed); Q = declare(fixed)
        m = declare(int); last = declare(int, value=0)
        n_st = declare_stream(); axis_st = declare_stream(); t1_st = declare_stream(); map_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        align()

        def read():
            qubit.resonator.measure("readout", qua_vars=(I, Q))
            assign(m, Cast.to_int(I > thr))
            assign(count, count + m)
            assign(last, m)
            qubit.resonator.wait(common.DEPLETION_NS // 4)
            qubit.align()

        def to_excited():
            with if_(last == 0):                        # the last outcome stands in for a reset
                qubit.xy.play("x180")
            qubit.align()

        # part 1: start from |g>, probe at the end of the dwell
        for nominal, dwell in AXIS:
            scale = scale_for(qubit, nominal) if nominal else 0.0
            freqs = [int(if0 - (nominal - d) * 1e6) for d in AXIS_OFFSETS_MHZ]
            with for_each_(f, freqs):
                assign(count, 0)
                with for_(c, 0, c < N_AXIS, c + 1):
                    update_frequency(qubit.xy.name, if0)
                    with if_(last == 1):
                        qubit.xy.play("x180")
                    qubit.align()
                    update_frequency(qubit.xy.name, f)
                    qubit.z.play(FLUX_OP, amplitude_scale=scale, duration=dwell // 4)
                    qubit.xy.wait((dwell - PROBE_NS - BUFFER_NS) // 4)
                    qubit.xy.play(PROBE_OP)
                    qubit.align()
                    qubit.resonator.wait(SETTLE_NS // 4)
                    read()
                save(count, axis_st)
        update_frequency(qubit.xy.name, if0)

        # part 2
        scales = [scale_for(qubit, d) for d in T1_POINTS_MHZ]
        delays = [int(d * 1e3) // 4 for d in DELAYS_US]
        with for_each_(a, scales):
            with for_each_(t, delays):
                assign(count, 0)
                with for_(c, 0, c < N_T1, c + 1):
                    to_excited()
                    qubit.z.play(FLUX_OP, amplitude_scale=a, duration=t)
                    qubit.align()
                    read()
                save(count, t1_st)

        # part 3
        map_scales = [scale_for(qubit, d) for d in MAP_MHZ]
        for block in range(N_BLOCKS):
            set_dc_offset(q3.z.name, "single", q3_away if block == 1 else q3_home)
            wait(Q3_SETTLE_NS // 4, q3.z.name)
            align()
            with for_(s, 0, s < N_MAP_SWEEPS, s + 1):
                save(s, n_st)
                with for_each_(a, map_scales):
                    assign(count, 0)
                    with for_(c, 0, c < N_MAP_CYCLES, c + 1):
                        to_excited()
                        qubit.z.play(FLUX_OP, amplitude_scale=a, duration=tau)
                        qubit.align()
                        read()
                    save(count, map_st)
        set_dc_offset(q3.z.name, "single", q3_home)
        with stream_processing():
            n_st.save("n")
            axis_st.buffer(len(AXIS), len(AXIS_OFFSETS_MHZ)).save("axis")
            t1_st.buffer(len(T1_POINTS_MHZ), len(DELAYS_US)).save("t1")
            map_st.buffer(N_BLOCKS, N_MAP_SWEEPS, len(MAP_MHZ)).save("map")
    return prog


def estimate(qubit):
    ro = qubit.resonator.operations["readout"].length + qubit.resonator.time_of_flight + common.DEPLETION_NS + RT_NS
    x180 = qubit.xy.operations["x180"].length
    axis = sum(len(AXIS_OFFSETS_MHZ) * N_AXIS * (dwell + ro + x180 + SETTLE_NS) for _, dwell in AXIS)
    t1 = len(T1_POINTS_MHZ) * N_T1 * sum(d * 1e3 + ro + x180 for d in DELAYS_US)
    map_ns = N_BLOCKS * N_MAP_SWEEPS * len(MAP_MHZ) * N_MAP_CYCLES * (wait_cycles(qubit) * 4 + ro + x180)
    total = axis + t1 + map_ns + N_BLOCKS * Q3_SETTLE_NS
    return total * 1e-9, total * common.SLOPE_MAX * 1e-9


def neighbours(qubit, machine_qubits):
    """Other qubits' frequencies: the 2026-10-29 spectroscopy where it succeeded, otherwise the stored value."""
    found = pathlib.Path(common.STATE_DIR).parent.glob("data/2026-10-29/*03a_qubit_spectroscopy*/data.json")
    fits = {}
    for path in found:
        fits = json.loads(path.read_text()).get("fit_results", {})
    out = {}
    for name, q in machine_qubits.items():
        if name != qubit.name:
            fit = fits.get(name, {})
            out[name] = fit["frequency"] if fit.get("success") and fit.get("frequency") == fit.get("frequency") else q.f_01
    return out


def find_peak(p, shots):
    """Peak position by a Lorentzian fit, or None when nothing stands out from the background."""
    from scipy.optimize import curve_fit
    x = AXIS_OFFSETS_MHZ
    smooth = np.convolve(p, np.ones(3) / 3, mode="same")
    i = int(np.argmax(smooth[1:-1])) + 1
    bg = float(np.median(p))
    sig = np.sqrt(max(bg * (1 - bg), 1e-3) / shots)
    if (smooth[i] - bg) / (sig / np.sqrt(3)) < MIN_PEAK_Z:
        return None
    lorentz = lambda u, a, u0, w, b: a / (1 + ((u - u0) / w) ** 2) + b
    try:
        popt, pcov = curve_fit(lorentz, x, p, p0=[smooth[i] - bg, x[i], 1.0, bg], bounds=([0, x[0], 0.1, 0], [1, x[-1], 8, 1]), maxfev=5000)
        return dict(position=float(popt[1]), err=float(np.sqrt(pcov[1, 1])), height=float(popt[0]), width=float(popt[2]))
    except RuntimeError:
        return dict(position=float(x[i]), err=0.5, height=float(smooth[i] - bg), width=1.0)


def fit_t1(counts):
    from scipy.optimize import curve_fit
    p = np.asarray(counts, float) / N_T1
    f = lambda t, a, T1, b: a * np.exp(-t / T1) + b
    sigma = np.sqrt(np.clip(p * (1 - p), 1e-3, None) / N_T1)
    try:
        popt, pcov = curve_fit(f, DELAYS_US, p, p0=[max(p[0] - p[-1], 0.1), 40.0, min(p[-1], 0.5)], sigma=sigma, absolute_sigma=True,
                               bounds=([0, 1, 0], [1.1, 1000, 1]), maxfev=10000)
        return dict(T1_us=float(popt[1]), err_us=float(np.sqrt(pcov[1, 1])), amplitude=float(popt[0]), floor=float(popt[2]))
    except RuntimeError:
        return dict(T1_us=float("nan"), err_us=float("nan"), amplitude=0.0, floor=float(np.mean(p)))


def line_in(p, idx):
    """Position and depth of the deepest dip within a set of map columns."""
    values = p[idx]
    k = int(np.argmin(values))
    return dict(mhz=int(MAP_MHZ[idx[k]]), depth=float(np.median(values) - values[k]))


def analyse(data, qubit, out_dir):
    machine, _ = common.load_machine(qubit.name)
    axis = np.reshape(data["axis"], (len(AXIS), len(AXIS_OFFSETS_MHZ))) / N_AXIS
    t1_counts = np.reshape(data["t1"], (len(T1_POINTS_MHZ), len(DELAYS_US)))
    maps = np.reshape(data["map"], (N_BLOCKS, N_MAP_SWEEPS, len(MAP_MHZ))) / N_MAP_CYCLES

    # part 1: measured detuning against the stored flux curve
    peaks = [find_peak(axis[i], N_AXIS) for i in range(len(AXIS))]
    report = dict(axis_settings=[list(s) for s in AXIS], peaks=peaks)
    f0_offset = peaks[0]["position"] if peaks[0] else None
    measured = {}
    if f0_offset is not None:
        for (nominal, dwell), peak in zip(AXIS, peaks):
            if nominal and peak:
                measured[f"{nominal}|{dwell}"] = nominal + f0_offset - peak["position"]
    long_points = [(n, measured[f"{n}|{d}"]) for n, d in AXIS if n and d == 25_000 and f"{n}|{d}" in measured]
    scale = float(np.sum([m * n for n, m in long_points]) / np.sum([n * n for n, _ in long_points])) if long_points else None
    report.update(f0_offset_mhz=f0_offset, measured_detuning_mhz=measured, axis_scale=scale)

    # part 2
    fits = [fit_t1(t1_counts[i]) for i in range(len(T1_POINTS_MHZ))]
    report["t1"] = {str(d): fit for d, fit in zip(T1_POINTS_MHZ, fits)}
    quiet = report["t1"][str(QUIET_MHZ)]

    # part 3
    home = maps[[0, 2]].mean(axis=(0, 1))
    away = maps[1].mean(axis=0)
    near_home, near_away, far_home, far_away = line_in(home, NEAR), line_in(away, NEAR), line_in(home, FAR), line_in(away, FAR)
    crosstalk = abs(far_home["mhz"] - far_away["mhz"]) >= 2 and far_home["depth"] >= MIN_LINE_DEPTH
    # the 34 MHz line belongs to Q3 if it disappears or moves on its own
    near_gone = near_away["depth"] < 0.5 * near_home["depth"]
    near_moved = abs(near_home["mhz"] - near_away["mhz"]) >= 2
    q3_linked = bool(near_home["depth"] >= MIN_LINE_DEPTH and (near_gone or near_moved) and not crosstalk)
    report["q3_test"] = dict(near_home=near_home, near_away=near_away, far_home=far_home, far_away=far_away,
                             crosstalk=bool(crosstalk), near_line_follows_q3=q3_linked)

    # the verdict for each line
    others = neighbours(qubit, machine.qubits)
    f0 = qubit.f_01 + (f0_offset or 0.0) * 1e6
    lines = {}
    for line in LINES_MHZ:
        idx = [i for i, d in enumerate(T1_POINTS_MHZ) if abs(d - line) <= 1]
        best = min((fits[i] for i in idx), key=lambda g: g["T1_us"] if g["T1_us"] == g["T1_us"] else np.inf)
        short = bool(best["T1_us"] == best["T1_us"] and best["T1_us"] + 3 * best["err_us"] < T1_RATIO * quiet["T1_us"])
        true_mhz = line * scale if scale else None
        # moving Q3 is a direct test, so a line that stayed put is no longer compared with Q3
        q3_cleared = line < 50 and near_home["depth"] >= MIN_LINE_DEPTH and not q3_linked and not crosstalk
        candidates = {k: v for k, v in others.items() if not (q3_cleared and k == Q3_NAME)}
        nearest = min(candidates, key=lambda k: abs(f0 - true_mhz * 1e6 - candidates[k])) if true_mhz else None
        distance = abs(f0 - true_mhz * 1e6 - candidates[nearest]) / 1e6 if true_mhz else None
        region = near_home if line < 50 else far_home
        still_there = bool(region["depth"] >= MIN_LINE_DEPTH and abs(region["mhz"] - line) <= 3)
        clear_of_qubits = bool(distance is not None and distance >= MIN_QUBIT_DISTANCE_MHZ and not (line < 50 and q3_linked))
        lines[str(line)] = dict(T1_us=best["T1_us"], T1_err_us=best["err_us"], short_T1=short, true_detuning_mhz=true_mhz,
                                nearest_qubit=nearest, distance_mhz=distance, still_there=still_there, clear_of_qubits=clear_of_qubits,
                                confirmed=bool(short and still_there and clear_of_qubits))
    report["lines"] = lines

    plt = common.figure()
    fig, axes = plt.subplots(1, 3, figsize=(14, 3.8))
    for i, (nominal, dwell) in enumerate(AXIS):
        axes[0].plot(AXIS_OFFSETS_MHZ, axis[i], label=f"{nominal} MHz, {dwell / 1e3:g} us")
    axes[0].set_xlabel("probe offset from stored curve (MHz)"); axes[0].set_ylabel("$P_e$"); axes[0].legend(fontsize=7)
    for i, d in enumerate(T1_POINTS_MHZ):
        axes[1].plot(DELAYS_US, t1_counts[i] / N_T1, "o-", ms=3, label=f"{d} MHz, {fits[i]['T1_us']:.0f} us")
    axes[1].set_xscale("log"); axes[1].set_xlabel("delay (us)"); axes[1].legend(fontsize=7)
    axes[2].plot(MAP_MHZ, home, "o", ms=3, label="Q3 at home"); axes[2].plot(MAP_MHZ, away, "s", ms=3, label="Q3 moved away")
    axes[2].set_xlabel("nominal detuning (MHz)"); axes[2].legend(fontsize=7)
    fig.tight_layout(); fig.savefig(out_dir / "tls_key.png", dpi=150); plt.close(fig)

    if quiet["amplitude"] < 0.4 or not 10 <= quiet["T1_us"] <= 500 or quiet["T1_us"] != quiet["T1_us"]:
        report.update(code="STOP_CONTROL", message="the T1 decay at the quiet point is wrong: check the qubit or the program")
    elif scale is None or abs(scale - 1) > 0.3:
        report.update(code="AXIS_FAILED", message="the frequency axis could not be calibrated, so the lines cannot be placed")
    elif any(g["confirmed"] for g in lines.values()):
        names = [k for k, g in lines.items() if g["confirmed"]]
        report.update(code="TLS_CONFIRMED", message=f"line(s) at nominal {', '.join(names)} MHz hold up: short T1, repeatable, and not another qubit")
    elif any(g["short_T1"] and not g["clear_of_qubits"] for g in lines.values()):
        report.update(code="LINES_ARE_QUBITS", message="the short T1 is real, but the lines sit on other qubits")
    else:
        report.update(code="NOT_CONFIRMED", message="the lines did not hold up in this test")
    return report


if __name__ == "__main__":
    common.run_cli("a2_tls_key", build, estimate, analyse, __doc__)
