"""Test F: three open questions about a strong resonator pulse on Q6, in one job.

Q1  Is the threshold of |e> below that of |g>, and is it the same process?
    After the pulse, prepared e has three fates: stays (A), falls to g (B), or leaves g/e (C), which reads as excited.
    Without a pi pulse, reading g gives B. With one, A goes to g while B goes to e, so reading e gives B + C.
    The difference separates them, which test E could not do.
Q2  Does a pi pulse leave the residual signal alone at later times too, and does it outlast T1?
    T1 is measured in the same job, and later delays rule out leftover photons.
Q3  Is it the qubit's state or a change in the environment?
    The T1 of a freshly excited qubit after a strong pulse, against the same sequence without the pulse.

A low-power spectroscopy of both states fixes the two resonance frequencies and kappa independently.
"""
import numpy as np
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))
import common

SPEC_OFFSETS_MHZ = np.arange(-1.6, 1.01, 0.1)
SPEC_AMP = 0.3
N_SPEC = 60

OFFSETS_MHZ = (-1.1, -0.69, -0.4, -0.14, 0.14)
AMPS = (0.35, 0.5, 0.7, 1, 1.4, 2, 2.9, 4.1)
N_Q1 = 100
RESET_Q1_NS = 500_000
RING_DOWN_NS = 3000
MIN_RISE = 0.2

DELAYS_US = (3, 10, 30, 60, 100, 200, 400, 700)
N_Q2 = 100
RESET_LONG_NS = 1_000_000

Q3_CASES = ((0, 300), (6.8, 300), (2.2, 30))             # amplitude, wait before the fresh pi pulse in us; the first is the control
Q3_TAUS_US = (2, 10, 30, 60, 100, 200)
N_Q3 = 200
N_REF = 200

KAPPA_FALLBACK = 0.59                                    # as used in this run; corrected value 0.31 (README, Corrections)
N_BOOT = 200
MIN_Z = 2.0
MAX_PI_FRACTION = 0.2
MAX_PI_ERR = 0.1
MIN_RESIDUAL = 0.3
MIN_LIFETIME_RATIO = 1.3
T1_DROP = 0.7


def settings():
    """Every block: label, offset MHz, amplitude, wait ns, prepared, pi after the wait, wait ns after that pi, shots, reset ns."""
    rows = []
    add = lambda *r: rows.append(r)
    for tag in ("ref_start", "ref_end"):
        shots = N_REF if tag == "ref_start" else N_REF // 2
        add((tag, "g"), 0.0, 0, RING_DOWN_NS, 0, 0, 16, shots, RESET_Q1_NS)
        add((tag, "e"), 0.0, 0, RING_DOWN_NS, 1, 0, 16, shots, RESET_Q1_NS)
        add((tag, "e_pi"), 0.0, 0, RING_DOWN_NS, 1, 1, 16, shots, RESET_Q1_NS)
        add((tag, "g_pi"), 0.0, 0, RING_DOWN_NS, 0, 1, 16, shots, RESET_Q1_NS)
    for d in OFFSETS_MHZ:
        for a in AMPS:
            add(("q1", d, a, "g"), d, a, RING_DOWN_NS, 0, 0, 16, N_Q1, RESET_Q1_NS)
            add(("q1", d, a, "e"), d, a, RING_DOWN_NS, 1, 0, 16, N_Q1, RESET_Q1_NS)
            add(("q1", d, a, "e_pi"), d, a, RING_DOWN_NS, 1, 1, 16, N_Q1, RESET_Q1_NS)
    for t in DELAYS_US:
        add(("q2", t, "no_pi"), 0.0, 6.8, t * 1000, 0, 0, 16, N_Q2, RESET_LONG_NS)
        add(("q2", t, "pi"), 0.0, 6.8, t * 1000, 0, 1, 16, N_Q2, RESET_LONG_NS)
        add(("q2", t, "t1"), 0.0, 0, t * 1000, 1, 0, 16, N_Q2, RESET_LONG_NS)
    for a, w in Q3_CASES:
        for tau in Q3_TAUS_US:
            add(("q3", a, w, tau), 0.0, a, w * 1000, 0, 1, tau * 1000, N_Q3, RESET_LONG_NS)
    return rows


def build(machine, qubit):
    from qm.qua import (program, declare, declare_stream, for_, for_each_, save, align, wait, if_, stream_processing, fixed, update_frequency)
    assert qubit.name == "Q6", "the offsets here are for Q6"
    common.add_readout_hi(qubit)
    rows = settings()
    if0 = int(qubit.resonator.intermediate_frequency)
    freqs = [int(if0 + r[1] * 1e6) for r in rows]
    scales = [float(r[2]) / common.BASE_SCALE for r in rows]
    waits = [r[3] // 4 for r in rows]
    preps = [r[4] for r in rows]
    pis = [r[5] for r in rows]
    taus = [r[6] // 4 for r in rows]
    shots = [r[7] for r in rows]
    resets = [r[8] // 4 for r in rows]
    total = sum(shots)
    assert max(scales) < 2 and min(waits + taus) >= 4
    spec_freqs = [int(if0 + d * 1e6) for d in SPEC_OFFSETS_MHZ]
    spec_scale = SPEC_AMP / common.BASE_SCALE
    with program() as prog:
        n = declare(int); f = declare(int); w = declare(int); prep = declare(int); pi = declare(int); tau = declare(int); count = declare(int); reset = declare(int)
        sc = declare(fixed); I0 = declare(fixed); Q0 = declare(fixed); I = declare(fixed); Q = declare(fixed)
        n_st = declare_stream(); I_st = declare_stream(); Q_st = declare_stream(); si_st = declare_stream(); sq_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        align()
        # spectroscopy at low power, for both states
        with for_(n, 0, n < N_SPEC, n + 1):
            with for_each_(f, spec_freqs):
                for prepared in (0, 1):
                    wait(RESET_Q1_NS // 4, qubit.xy.name, qubit.resonator.name)
                    qubit.align()
                    if prepared:
                        qubit.xy.play("x180")
                    qubit.align()
                    update_frequency(qubit.resonator.name, f)
                    qubit.resonator.measure(common.BASE_OP, amplitude_scale=spec_scale, qua_vars=(I0, Q0))
                    update_frequency(qubit.resonator.name, if0)
                    save(I0, si_st)
                    save(Q0, sq_st)
                    qubit.resonator.wait(common.DEPLETION_NS // 4)
                    qubit.align()
        # every other block, one table
        with for_each_((f, sc, w, prep, pi, tau, count, reset), (freqs, scales, waits, preps, pis, taus, shots, resets)):
            with for_(n, 0, n < count, n + 1):
                save(n, n_st)
                wait(reset, qubit.xy.name, qubit.resonator.name)
                qubit.align()
                with if_(prep == 1):
                    qubit.xy.play("x180")
                qubit.align()
                update_frequency(qubit.resonator.name, f)
                qubit.resonator.measure(common.BASE_OP, amplitude_scale=sc, qua_vars=(I0, Q0))
                update_frequency(qubit.resonator.name, if0)
                qubit.resonator.wait(w)
                qubit.align()
                with if_(pi == 1):
                    qubit.xy.play("x180")
                qubit.align()
                qubit.resonator.wait(tau)
                qubit.resonator.measure("readout", qua_vars=(I, Q))
                save(I, I_st)
                save(Q, Q_st)
                qubit.resonator.wait(common.DEPLETION_NS // 4)
                qubit.align()
        with stream_processing():
            n_st.save("n")
            I_st.buffer(total).save("I")
            Q_st.buffer(total).save("Q")
            si_st.buffer(len(spec_freqs), 2).average().save("spec_I")
            sq_st.buffer(len(spec_freqs), 2).average().save("spec_Q")
    return prog


def estimate(qubit):
    ro = qubit.resonator.operations["readout"].length + qubit.resonator.time_of_flight
    x180 = qubit.xy.operations["x180"].length
    spec = N_SPEC * len(SPEC_OFFSETS_MHZ) * 2 * (RESET_Q1_NS + x180 + ro + common.DEPLETION_NS)
    table = sum(r[7] * (r[8] + 2 * x180 + 2 * ro + r[3] + r[6] + common.DEPLETION_NS) for r in settings())
    return (spec + table) * 1e-9, (spec + table) * common.SLOPE_MAX * 1e-9


# ---------------- analysis ---------------------------------------------------------------------
def fit_resonance(offsets, z):
    """z = C [1 - d / (1 + 2i (f - f0) / kappa)], the notch of written HW4."""
    from scipy.optimize import least_squares
    z = np.asarray(z)
    i = int(np.argmin(np.abs(z)))
    far = z[np.argmax(np.abs(offsets - offsets[i]))]

    def residual(p):
        c = p[0] + 1j * p[1]
        model = c * (1 - p[2] / (1 + 2j * (offsets - p[3]) / p[4]))
        return np.concatenate((model.real - z.real, model.imag - z.imag))
    best = least_squares(residual, [far.real, far.imag, 0.5, offsets[i], 0.6], bounds=([-1, -1, 0, offsets[0], 0.1], [1, 1, 1.5, offsets[-1], 3]))
    dof = max(2 * len(z) - 5, 1)
    cov = np.linalg.pinv(best.jac.T @ best.jac) * 2 * best.cost / dof
    return dict(center=float(best.x[3]), center_err=float(np.sqrt(cov[3, 3])), kappa=float(best.x[4]), kappa_err=float(np.sqrt(cov[4, 4])), depth=float(best.x[2]))


def first_crossing(rise, amps=AMPS):
    if rise[0] >= MIN_RISE or np.max(rise) < MIN_RISE:
        return None
    k = int(np.argmax(np.asarray(rise) >= MIN_RISE))
    return float(np.exp(np.interp(MIN_RISE, [rise[k - 1], rise[k]], np.log([amps[k - 1], amps[k]]))))


def photons(amp, offset, center, kappa):
    return amp ** 2 / (1 + (2 * (offset - center) / kappa) ** 2)


def channel_photons(curves, center, kappa):
    """Geometric mean of the threshold photon number over the offsets that cross, in units of x1 on resonance."""
    values = []
    for offset, rise in curves.items():
        amp = first_crossing(rise)
        if amp is not None:
            values.append(photons(amp, offset, center, kappa))
    return (float(np.exp(np.mean(np.log(values)))), len(values)) if values else (None, 0)


def exp_fit(t, y, sigma, free_floor=True, t0=60.0):
    from scipy.optimize import curve_fit
    t, y, sigma = np.asarray(t, float), np.asarray(y, float), np.maximum(np.asarray(sigma, float), 1e-3)
    if free_floor:
        f = lambda u, a, T, b: a * np.exp(-u / T) + b
        p0, bounds = [max(y[0] - y[-1], 0.05), t0, max(y[-1], 0.0)], ([0, 1, -0.2], [1.3, 5000, 1])
    else:
        f = lambda u, a, T: a * np.exp(-u / T)
        p0, bounds = [max(y[0], 0.05), t0], ([0, 1], [1.3, 5000])
    try:
        popt, pcov = curve_fit(f, t, y, p0=p0, sigma=sigma, absolute_sigma=True, bounds=bounds, maxfev=10000)
    except (RuntimeError, ValueError):
        return dict(T=float("nan"), err=float("nan"), amplitude=0.0)
    return dict(T=float(popt[1]), err=float(np.sqrt(pcov[1, 1])), amplitude=float(popt[0]))


def analyse(data, qubit, out_dir):
    rows = settings()
    I, Q = np.ravel(data["I"]), np.ravel(data["Q"])
    edges = np.cumsum([0] + [r[7] for r in rows])
    index = {r[0]: k for k, r in enumerate(rows)}
    blob = lambda key: (I[edges[index[key]]:edges[index[key] + 1]], Q[edges[index[key]]:edges[index[key] + 1]])
    Ig, Qg = blob(("ref_start", "g"))
    Ie, Qe = blob(("ref_start", "e"))
    theta = float(np.arctan2(Qe.mean() - Qg.mean(), Ie.mean() - Ig.mean()))
    thr = common.balanced_threshold(Ig * np.cos(theta) + Qg * np.sin(theta), Ie * np.cos(theta) + Qe * np.sin(theta))
    P = {r[0]: float(np.mean(blob(r[0])[0] * np.cos(theta) + blob(r[0])[1] * np.sin(theta) > thr)) for r in rows}
    err = lambda p, n: float(np.sqrt(max(p * (1 - p), 1e-4) / n))

    report = dict(theta=theta, refs={"/".join(map(str, k)): v for k, v in P.items() if k[0].startswith("ref")})
    two_chi = 2 * qubit.chi * 1e-6

    # spectroscopy
    spec_I, spec_Q = np.reshape(data["spec_I"], (len(SPEC_OFFSETS_MHZ), 2)), np.reshape(data["spec_Q"], (len(SPEC_OFFSETS_MHZ), 2))
    spec = [fit_resonance(SPEC_OFFSETS_MHZ, spec_I[:, s] + 1j * spec_Q[:, s]) for s in (0, 1)]
    usable = spec[0]["center_err"] < 0.1 and 0.2 < spec[0]["kappa"] < 1.5
    center_g = spec[0]["center"] if usable else -0.14
    center_e = spec[1]["center"] if spec[1]["center_err"] < 0.1 else center_g + two_chi
    kappa = spec[0]["kappa"] if usable else KAPPA_FALLBACK
    report["spectroscopy"] = dict(g=spec[0], e=spec[1], used_center_g=center_g, used_center_e=center_e, used_kappa=kappa,
                                  measured_two_chi=spec[1]["center"] - spec[0]["center"], stored_two_chi=two_chi, fell_back=not usable)

    # Q1: three channels, baselines from the references
    base = dict(g=0.5 * (P[("ref_start", "g")] + P[("ref_end", "g")]),
                e_g=1 - 0.5 * (P[("ref_start", "e")] + P[("ref_end", "e")]),
                e_pi=0.5 * (P[("ref_start", "e_pi")] + P[("ref_end", "e_pi")]))

    def curves(sample=None):
        get = (lambda key: P[key]) if sample is None else sample
        pump, fall, leave = {}, {}, {}
        for d in OFFSETS_MHZ:
            pump[d] = [get(("q1", d, a, "g")) - base["g"] for a in AMPS]
            fall[d] = [1 - get(("q1", d, a, "e")) - base["e_g"] for a in AMPS]
            pi_rise = [get(("q1", d, a, "e_pi")) - base["e_pi"] for a in AMPS]
            leave[d] = [p - b for p, b in zip(pi_rise, fall[d])]
        return pump, fall, leave

    pump, fall, leave = curves()
    n_g, count_g = channel_photons(pump, center_g, kappa)
    n_fall, count_fall = channel_photons(fall, center_e, kappa)
    n_leave, count_leave = channel_photons(leave, center_e, kappa)

    rng = np.random.default_rng(0)
    boots = {"fall": [], "leave": []}
    for _ in range(N_BOOT):
        cache = {}

        def sample(key):
            if key not in cache:
                cache[key] = rng.binomial(N_Q1, P[key]) / N_Q1
            return cache[key]
        pb, fb, lb = curves(sample)
        g_b = channel_photons(pb, center_g, kappa)[0]
        f_b = channel_photons(fb, center_e, kappa)[0]
        l_b = channel_photons(lb, center_e, kappa)[0]
        if g_b and f_b:
            boots["fall"].append(np.log(f_b / g_b))
        if g_b and l_b:
            boots["leave"].append(np.log(l_b / g_b))

    def compare(n_e, samples):
        if n_g is None or n_e is None or len(samples) < 20:
            return dict(ratio=None, err_log=None, verdict="UNRESOLVED")
        logr, s = float(np.log(n_e / n_g)), float(np.std(samples))
        verdict = "E_LOWER" if logr + MIN_Z * s < 0 else "E_HIGHER" if logr - MIN_Z * s > 0 else "SIMILAR"
        return dict(ratio=float(n_e / n_g), err_log=s, verdict=verdict)

    q1_fall, q1_leave = compare(n_fall, boots["fall"]), compare(n_leave, boots["leave"])
    report["q1"] = dict(n_threshold_g=n_g, n_threshold_fall=n_fall, n_threshold_leave=n_leave, crossings=dict(g=count_g, fall=count_fall, leave=count_leave),
                        fall_vs_g=q1_fall, leave_vs_g=q1_leave, baselines=base,
                        pump={str(k): v for k, v in pump.items()}, fall={str(k): v for k, v in fall.items()}, leave={str(k): v for k, v in leave.items()})

    # Q2: fractions left at each delay and how much of it sits in |e>
    a_g, b_g = base["g"], P[("ref_start", "g_pi")]
    h = max(P[("q2", DELAYS_US[0], "no_pi")], a_g + 0.3)         # how a pumped shot reads, from the earliest delay
    residual, in_e = [], []
    for t in DELAYS_US:
        no_pi, with_pi = P[("q2", t, "no_pi")], P[("q2", t, "pi")]
        R = float(np.clip((no_pi - a_g) / (h - a_g), 0, 1.05))
        R1 = float(((1 - R) * b_g + R * h - with_pi) / (h - a_g))   # what the pi pulse moved
        residual.append(R); in_e.append(R1)
    sigma = np.array([err(P[("q2", t, "no_pi")], N_Q2) for t in DELAYS_US]) / (h - a_g)
    fit_res = exp_fit(DELAYS_US, residual, sigma, free_floor=False, t0=200.0)
    t1_y = [P[("q2", t, "t1")] for t in DELAYS_US]
    fit_t1 = exp_fit(DELAYS_US, t1_y, [err(p, N_Q2) for p in t1_y], free_floor=True, t0=90.0)
    ratio = fit_res["T"] / fit_t1["T"] if fit_t1["T"] == fit_t1["T"] and fit_t1["T"] > 0 else None
    ratio_err = ratio * np.hypot(fit_res["err"] / fit_res["T"], fit_t1["err"] / fit_t1["T"]) if ratio else None
    # every later delay with enough signal: leftover photons are gone by 30 us
    late = [t for t in DELAYS_US if t >= 30 and residual[DELAYS_US.index(t)] >= MIN_RESIDUAL]
    fractions = [in_e[DELAYS_US.index(t)] / residual[DELAYS_US.index(t)] for t in late]
    fraction_errs = [float(np.hypot(err(P[("q2", t, "pi")], N_Q2), err(P[("q2", t, "no_pi")], N_Q2)) / (h - a_g) / residual[DELAYS_US.index(t)]) for t in late]
    weights = 1 / np.maximum(fraction_errs, 1e-3) ** 2 if late else np.array([])
    late_fraction = float(np.sum(weights * np.array(fractions)) / np.sum(weights)) if late else None
    late_err = float(1 / np.sqrt(np.sum(weights))) if late else None
    immune = bool(late and abs(late_fraction) <= MAX_PI_FRACTION and late_err <= MAX_PI_ERR)
    longer = bool(ratio and ratio - MIN_Z * ratio_err > 1 and ratio >= MIN_LIFETIME_RATIO)
    report["q2"] = dict(delays_us=list(DELAYS_US), residual=residual, in_e=in_e, late_delays_us=late, late_fraction_in_e=fractions, late_fraction_err=fraction_errs, combined_fraction_in_e=late_fraction, combined_fraction_err=late_err, residual_tau_us=fit_res["T"], residual_tau_err=fit_res["err"],
                        T1_us=fit_t1["T"], T1_err=fit_t1["err"], ratio=ratio, ratio_err=ratio_err, pi_immune=immune, outlasts_T1=longer)

    # Q3: T1 of a freshly excited qubit
    fits = {}
    for a, w in Q3_CASES:
        y = [P[("q3", a, w, tau)] for tau in Q3_TAUS_US]
        fits[f"{a}|{w}"] = dict(exp_fit(Q3_TAUS_US, y, [err(p, N_Q3) for p in y], free_floor=True, t0=90.0), y=y)
    control = fits[f"{Q3_CASES[0][0]}|{Q3_CASES[0][1]}"]
    verdicts = {}
    for a, w in Q3_CASES[1:]:
        g = fits[f"{a}|{w}"]
        if not (g["T"] == g["T"]) or g["amplitude"] < 0.1:
            verdicts[f"{a}|{w}"] = "UNRESOLVED"
            continue
        diff = control["T"] - g["T"]
        s = np.hypot(control["err"], g["err"])
        if g["T"] < T1_DROP * control["T"] and diff > MIN_Z * s:
            verdicts[f"{a}|{w}"] = "T1_SHORTER"
        elif abs(diff) <= MIN_Z * s and s <= 0.35 * control["T"]:
            verdicts[f"{a}|{w}"] = "T1_UNCHANGED"
        else:
            verdicts[f"{a}|{w}"] = "UNRESOLVED"
    report["q3"] = dict(fits=fits, verdicts=verdicts)

    plt = common.figure()
    fig, ax = plt.subplots(2, 2, figsize=(11, 7))
    for k, s in enumerate("ge"):
        ax[0, 0].plot(SPEC_OFFSETS_MHZ, np.abs(spec_I[:, k] + 1j * spec_Q[:, k]), "o-", ms=3, label=f"{s}: {spec[k]['center']:+.3f} MHz, $\\kappa$ {spec[k]['kappa']:.2f}")
    ax[0, 0].set_xlabel("offset (MHz)"); ax[0, 0].set_ylabel("|S|"); ax[0, 0].legend(fontsize=7)
    for name, c, marker in (("g pumped", pump, "o"), ("e falls to g", fall, "s"), ("e leaves", leave, "^")):
        center = center_g if name == "g pumped" else center_e
        for d in OFFSETS_MHZ:
            ax[0, 1].plot([photons(a, d, center, kappa) for a in AMPS], c[d], marker, ms=3, color={"o": "C0", "s": "C1", "^": "C2"}[marker])
        ax[0, 1].plot([], [], marker, color={"o": "C0", "s": "C1", "^": "C2"}[marker], label=name)
    ax[0, 1].set_xscale("log"); ax[0, 1].axhline(MIN_RISE, color="k", ls=":"); ax[0, 1].set_xlabel("predicted photons (x1 on resonance = 1)"); ax[0, 1].set_ylabel("rise"); ax[0, 1].legend(fontsize=7)
    ax[1, 0].plot(DELAYS_US, residual, "o-", label=f"residual, $\\tau$ {fit_res['T']:.0f} us"); ax[1, 0].plot(DELAYS_US, in_e, "s-", label="moved by $\\pi$")
    ax[1, 0].plot(DELAYS_US, t1_y, "^-", label=f"ordinary |e>, $T_1$ {fit_t1['T']:.0f} us"); ax[1, 0].set_xlabel("delay after x6.8 (us)"); ax[1, 0].legend(fontsize=7)
    for a, w in Q3_CASES:
        g = fits[f"{a}|{w}"]
        ax[1, 1].plot(Q3_TAUS_US, g["y"], "o-", ms=3, label=f"x{a}, wait {w} us: {g['T']:.0f} us")
    ax[1, 1].set_xlabel("delay after fresh $\\pi$ (us)"); ax[1, 1].set_ylabel("reads e"); ax[1, 1].legend(fontsize=7)
    fig.tight_layout(); fig.savefig(out_dir / "three_questions.png", dpi=150); plt.close(fig)

    contrast = P[("ref_start", "e")] - P[("ref_start", "g")]
    q3_values = list(verdicts.values())
    q1_answer = "E_LOWER" if "E_LOWER" in (q1_fall["verdict"], q1_leave["verdict"]) else "UNRESOLVED" if q1_fall["verdict"] == q1_leave["verdict"] == "UNRESOLVED" else "NOT_LOWER"
    q3_answer = "ENV_CHANGED" if "T1_SHORTER" in q3_values else "NO_ENV_CHANGE_SEEN" if "T1_UNCHANGED" in q3_values else "UNRESOLVED"
    report.update(q1_answer=q1_answer, q2_answer=("PI_IMMUNE" if immune else "NOT_IMMUNE") + ("_LONGER_THAN_T1" if longer else "_NOT_LONGER"), q3_answer=q3_answer)
    if contrast < 0.5:
        report.update(code="STOP_CONTROL", message="the references are off: check the qubit or the program")
    else:
        report.update(code="DONE", message=f"Q1 {q1_answer}; Q2 {report['q2_answer']}; Q3 {q3_answer}")
    return report


if __name__ == "__main__":
    common.run_cli("f_three_questions", build, estimate, analyse, __doc__)
