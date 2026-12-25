"""Job 6: the checks the two peer reviews asked for, in one job on the current cooldown.

(2) Does |e> decay faster after a strong pulse?
    After the pulse at the power limit and a wait tau, a pi pulse swaps p_g and p_e and leaves the higher levels alone.
    Everything after that is linear in the populations, and the higher levels evolve the same way with or without
    that pi. The difference of the two reads after a further delta is therefore
        S_pi(tau, delta) - S_0(tau, delta) = (h - b) (p_g - p_e)(tau) exp(-delta / T1e),
    which measures the |e> -> |g> lifetime T1e after the pulse, whatever the levels above |e> do.
    The waits tau = 160 and 250 us are where p_g - p_e is large enough to measure (before 100 us it is about 0.1-0.3);
    on 12-02, 0.35 of the population was still above |e> at 160 us. A faster decay only before 160 us would be missed.
    It is compared with T1 of the same job (no pulse):
      - T1e ~ T1 / 2 if |e> decays faster after the pulse (this fits the 2026-12-02 residual with r = T1 / T1e = 2.1);
      - T1e ~ T1 if, instead, part of the population bypasses |e> (beta = 0.85 per level).
(3) The residual at the power limit, as in trace3 (delays 3-700 us, read with and without pi; 300 us added so that the
    spectroscopy delays 10, 100, 300 us all have a residual point). Is the |e> deficit against the ladder cascade still there?
    Second review: the rates of the levels above |e> are not measured, so the residual is also fitted with them changed.
    Each model below changes the ladder k / T1 by one parameter x:
      fast      |e> decays at x / T1
      bypass    each level k >= 2 goes to k-1 with probability x and straight to |g> otherwise
      upper     every level k >= 2 decays at x k / T1 (|e> unchanged)
      upper3    every level k >= 3 decays at x k / T1 (|e>, |f> unchanged; |f> decayed at 2.06 +- 0.25 / T1 on 12-02)
(4) Prepared g and a 2 us pulse at the readout frequency, in 0.5 dB amplitude steps (up to 7 dB, never above -20 dBm).
    Where does g start to read as excited (rise 0.1 and 0.25 above prepared g)? This measures the margin above the
    calibrated readout directly, with no fit across offsets. The onset is also given in dBm.
    A weak |g> resonator spectroscopy (+-2 MHz) gives the resonance and kappa on this cooldown, so the onset can be
    compared with 12-02 (readout 0.08 MHz below the |g> resonance, onset 2.5 dB above -36.7 dBm, kappa 0.31 MHz) through
    the photon number that a 2 us pulse of that power reaches (trace_common.photons).
T1 without a pulse is measured twice: before any strong pulse and after all of them (as on 12-02, where T1 followed
the pulses). If the two agree within 2 sigma they are pooled; otherwise (T1_DRIFT: the pulses changed T1 over the
job, not just after each pulse) the later one is used, since it saw the same pulse history as the swap reads.

    Residual fits follow the paper (reanalysis.py): the reads S0, S1 with binomial errors, with b, h, and the T1 of this
    job (no pulse) fitted within their own errors; the |e> rate is therefore tied to T1 unless the model changes it.

Decision rules, fixed before the run (r = T1 / T1e from one fit over both waits tau, sigma its error):
    E_FAST      (r - 1) / sigma > 3
    E_NORMAL    |r - 1| / sigma < 2 and (2 - r) / sigma > 3        (excludes the 12-02 value r ~ 2)
    UNCLEAR     otherwise
    DEFICIT     one extra parameter that lowers p_e (fast x > 1; bypass, upper, upper3 x < 1) improves chi2 of the
                ladder cascade (T1 of this job) by more than 9; NO_DEFICIT otherwise
    PATHWAY     which change explains the deficit (only with DEFICIT; NONE_NEEDED otherwise):
                  E_FAST    FAST_E if the residual fitted with |e> fixed at the swap value (x = r) lies within 9 in chi2
                            of the best of the four models; FAST_E_PLUS (faster |e> and something else) otherwise
                  E_NORMAL  fast is excluded; of bypass, upper, upper3, every model within 9 in chi2 of the best is named
                            (BYPASS, SLOW_UPPER, SLOW_UPPER3, joined by + when more than one survives)
                  UNCLEAR   UNRESOLVED, with the models within 9 of the best

Note of 2026-12-25: the numbers quoted from 12-02 (r = 2.1, the |e> deficit) are those of the first analysis, with T1 = 91 us
and a cascade that starts from one level. For a cascade from several levels the deficit rests on a single delay, 160 us
(README, Corrections). DEFICIT and the pathway below still compare with a cascade from one level: paper/reanalysis.py has the
comparison with several (any_start). The rules and models are kept as they were fixed before the run.
"""
import numpy as np
import common
import trace_common as tc

SWEEP_DB = tuple(np.round(np.arange(0.0, 7.01, 0.5), 2))   # pulse amplitude above the calibrated readout
SWEEP_SHOTS = 200
SWEEP_RESET_NS = 1_000_000
RES_DELAYS_US = (3, 10, 30, 60, 100, 160, 250, 300, 400, 700)
SPEC_OFFSETS_MHZ = tuple(np.round(np.arange(-2.0, 2.001, 0.1), 3))   # weak |g> spectroscopy around the readout frequency
SPEC_REL = 0.3
SPEC_REPS = 60
SPEC_RESET_NS = 20_000                                      # prepared g only, no pi pulse, weak tone
RES_SHOTS = 150
TAUS_US = (160, 250)                                        # wait after the pulse before the swapping pi
DELTAS_US = (0, 60, 120)                                    # further wait before the readout
DIFF_SHOTS = 400
PULSE_RESET_NS = 1_200_000
T1_DELAYS_US = (2, 10, 25, 50, 80, 120, 180, 260)
T1_SHOTS = 250                                              # twice: before and after the strong pulses
T1_RESET_NS = 500_000
REF_SHOTS = 300
MIN_WAIT_US = 0.016
LEVELS = (0.1, 0.25)
R_FAST = 2.0                                                # first analysis of the 12-02 residual: r = 2.10 +- 0.21
KINDS = ("fast", "bypass", "upper", "upper3")
NAMES = {"fast": "FAST_E", "bypass": "BYPASS", "upper": "SLOW_UPPER", "upper3": "SLOW_UPPER3"}
LOWERS = {"fast": lambda x: x > 1, "bypass": lambda x: x < 1, "upper": lambda x: x < 1, "upper3": lambda x: x < 1}
CHI2_STEP = 9.0
SHOT_DIVISOR = 1                                            # > 1: a timing probe with the same program and fewer shots


def sweep_db(qubit):
    """The sweep steps that stay at or below the power limit."""
    top_db = 20 * np.log10(tc.amp_top(qubit))
    return [float(d) for d in SWEEP_DB if d <= top_db + 1e-9]


def sweep_amps(qubit):
    return [float(np.round(10 ** (d / 20), 4)) for d in sweep_db(qubit)]


def rows(qubit):
    """(label, amplitude, tau us, pi after tau, delta us, pi before readout, prepared, shots, reset ns,
    readout offset MHz, readout amplitude relative to the calibrated one).

    No strong pulse when the amplitude is 0. Rows without a pulse come first, so their short reset is never
    the one that follows a strong pulse; after the pulses, the end references (long reset) come before T1.
    """
    top = tc.amp_top(qubit)
    w0 = MIN_WAIT_US
    out = [("ref_g", 0.0, w0, 0, w0, 0, 0, REF_SHOTS, T1_RESET_NS, 0.0, 1.0),
           ("ref_e", 0.0, w0, 0, w0, 0, 1, REF_SHOTS, T1_RESET_NS, 0.0, 1.0)]
    out += [(("t1", t), 0.0, t, 0, w0, 0, 1, T1_SHOTS, T1_RESET_NS, 0.0, 1.0) for t in T1_DELAYS_US]
    out += [(("spec", f), 0.0, w0, 0, w0, 0, 0, SPEC_REPS, SPEC_RESET_NS, f, SPEC_REL) for f in SPEC_OFFSETS_MHZ]
    ring = tc.RING_DOWN_NS * 1e-3
    out += [(("sweep", a), a, ring, 0, w0, 0, 0, SWEEP_SHOTS, SWEEP_RESET_NS, 0.0, 1.0) for a in sweep_amps(qubit)]
    for t in RES_DELAYS_US:
        for pi in (0, 1):
            out.append((("res", t, pi), top, t, 0, w0, pi, 0, RES_SHOTS, PULSE_RESET_NS, 0.0, 1.0))
    for tau in TAUS_US:
        for d in DELTAS_US:
            for pi in (0, 1):
                out.append((("diff", tau, d, pi), top, tau, pi, max(d, w0), 0, 0, DIFF_SHOTS, PULSE_RESET_NS, 0.0, 1.0))
    out += [("ref_g_end", 0.0, w0, 0, w0, 0, 0, REF_SHOTS // 2, PULSE_RESET_NS, 0.0, 1.0),
            ("ref_e_end", 0.0, w0, 0, w0, 0, 1, REF_SHOTS // 2, PULSE_RESET_NS, 0.0, 1.0)]
    out += [(("t1_end", t), 0.0, t, 0, w0, 0, 1, T1_SHOTS, T1_RESET_NS, 0.0, 1.0) for t in T1_DELAYS_US]
    if SHOT_DIVISOR > 1:
        out = [r[:7] + (max(1, r[7] // SHOT_DIVISOR),) + r[8:] for r in out]
    return out


def build(machine, qubit):
    from qm.qua import (program, declare, declare_stream, for_, for_each_, save, align, wait, if_, stream_processing, fixed,
                        update_frequency)
    common.add_readout_hi(qubit)
    table = rows(qubit)
    tc.check_scales(qubit, [r[1] for r in table])
    xy, rr = qubit.xy.name, qubit.resonator.name
    cyc = lambda us: max(int(round(us * 250)), 4)
    if0 = int(qubit.resonator.intermediate_frequency)
    cols = dict(sc=[r[1] / common.BASE_SCALE for r in table], on=[int(r[1] > 0) for r in table],
                w1=[cyc(r[2]) for r in table], pm=[r[3] for r in table], w2=[cyc(r[4]) for r in table],
                pe=[r[5] for r in table], prep=[r[6] for r in table], count=[r[7] for r in table],
                reset=[r[8] // 4 for r in table], f_ro=[int(if0 + r[9] * 1e6) for r in table], ro_sc=[r[10] for r in table])
    keys = ("sc", "on", "w1", "pm", "w2", "pe", "prep", "count", "reset", "f_ro", "ro_sc")
    with program() as prog:
        n = declare(int); on = declare(int); w1 = declare(int); pm = declare(int); w2 = declare(int); pe = declare(int)
        prep = declare(int); count = declare(int); reset = declare(int); f_ro = declare(int); ro_sc = declare(fixed)
        sc = declare(fixed); I0 = declare(fixed); Q0 = declare(fixed); I = declare(fixed); Q = declare(fixed)
        n_st = declare_stream(); I_st = declare_stream(); Q_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        align()
        with for_each_((sc, on, w1, pm, w2, pe, prep, count, reset, f_ro, ro_sc), tuple(cols[k] for k in keys)):
            with for_(n, 0, n < count, n + 1):
                save(n, n_st)
                wait(reset, xy, rr)
                qubit.align()
                with if_(prep == 1):
                    qubit.xy.play("x180")
                qubit.align()
                with if_(on == 1):
                    qubit.resonator.measure(common.BASE_OP, amplitude_scale=sc, qua_vars=(I0, Q0))
                qubit.resonator.wait(w1)
                qubit.align()
                with if_(pm == 1):
                    qubit.xy.play("x180")
                qubit.align()
                qubit.resonator.wait(w2)
                qubit.align()
                with if_(pe == 1):
                    qubit.xy.play("x180")
                qubit.align()
                update_frequency(rr, f_ro)
                qubit.resonator.measure("readout", amplitude_scale=ro_sc, qua_vars=(I, Q))
                update_frequency(rr, if0)                       # every strong pulse is played at the readout frequency
                save(I, I_st); save(Q, Q_st)
                qubit.resonator.wait(common.DEPLETION_NS // 4)
                qubit.align()
        with stream_processing():
            n_st.save("n")
            I_st.buffer(int(sum(cols["count"]))).save("I")
            Q_st.buffer(int(sum(cols["count"]))).save("Q")
    return prog


def estimate(qubit):
    ro = qubit.resonator.operations["readout"].length + qubit.resonator.time_of_flight
    x180 = qubit.xy.operations["x180"].length
    ns = sum(r[7] * (r[8] + 3 * x180 + (ro if r[1] > 0 else 0) + (r[2] + r[4]) * 1000 + ro + common.DEPLETION_NS)
             for r in rows(qubit))
    return ns * 1e-9, ns * common.SLOPE_MAX * 1e-9


# ---------------- models -----------------------------------------------------------------------------------------
def generator(j, T1_us, x=1.0, kind="ladder"):
    """Rates k / T1 for k -> k-1, changed by x as in the docstring ('ladder': unchanged)."""
    n = j + 1
    G = np.zeros((n, n))
    for k in range(1, n):
        g = k / T1_us
        if kind == "fast" and k == 1:
            g = x / T1_us
        elif (kind == "upper" and k >= 2) or (kind == "upper3" and k >= 3):
            g = x * k / T1_us
        G[k, k] -= g
        if kind == "bypass" and k >= 2:
            G[k - 1, k] += x * g; G[0, k] += (1 - x) * g
        else:
            G[k - 1, k] += g
    return G


def populations(t_us, j, T1_us, x=1.0, kind="ladder"):
    """p[level, t] from level j at t = 0."""
    from scipy.linalg import expm
    G = generator(j, T1_us, x, kind)
    return expm(G[None] * np.asarray(t_us, float)[:, None, None])[:, :, j].T


def fit_extended(t_us, S0, S1, b, h, T1_us, T1_err, kind, j_max=8, x_fixed=None):
    """The method of the paper (and of reanalysis.py): the reads themselves, binomial errors of RES_SHOTS,
        S0 = b p_g + h (1 - p_g),   S1 = h (1 - p_e) + b p_e        (levels above |e> read like |e>),
    with b, h, and T1 fitted within their own errors. Free: the excited fraction R0, the starting level j, and x
    (unless x_fixed; kind 'ladder' has no x). Returns the best j."""
    from scipy.optimize import least_squares
    t_us = np.asarray(t_us, float)
    y = np.concatenate((S0, S1)); s = np.maximum(tc.binom_err(y, RES_SHOTS), 1e-3)
    sb, sh = float(tc.binom_err(b, 1.5 * REF_SHOTS)), float(tc.binom_err(h, 1.5 * REF_SHOTS))
    fixed = kind == "ladder" or x_fixed is not None
    x_fix = 1.0 if kind == "ladder" else x_fixed
    lo, hi, starts = {"fast": (0.2, 20.0, (1.0, 2.5)), "bypass": (0.0, 1.0, (0.6, 0.9)), "upper": (0.05, 20.0, (0.3, 1.0)),
                      "upper3": (0.05, 20.0, (0.3, 1.0)), "ladder": (0, 0, (1.0,))}[kind]
    best = None
    for j in range(3 if kind == "upper3" else 2, j_max + 1):
        def res(p):
            R0, bb, hh, T = p[:4]
            P = populations(t_us, j, T, x_fix if fixed else p[4], kind)
            pg, pe = 1 - R0 * (1 - P[0]), R0 * P[1]
            m = np.concatenate((bb * pg + hh * (1 - pg), hh * (1 - pe) + bb * pe))
            return np.concatenate(((m - y) / s, [(bb - b) / sb, (hh - h) / sh, (T - T1_us) / T1_err]))
        p_lo, p_hi = [0, 0, 0.3, 0.3 * T1_us], [1.2, 0.5, 1.0, 3 * T1_us]
        for x0 in ((None,) if fixed else starts):
            p0 = [0.8, b, h, T1_us] + ([] if fixed else [x0])
            z = least_squares(res, p0, bounds=(p_lo + ([] if fixed else [lo]), p_hi + ([] if fixed else [hi])))
            if best is None or 2 * z.cost < best["chi2"]:
                x_err = 0.0 if fixed else float(np.sqrt(np.linalg.pinv(z.jac.T @ z.jac)[4, 4]))
                best = dict(j=j, R0=float(z.x[0]), b=float(z.x[1]), h=float(z.x[2]), T1=float(z.x[3]),
                            x=float(x_fix if fixed else z.x[4]), x_err=x_err, chi2=float(2 * z.cost),
                            dof=len(y) - (1 if fixed else 2))
    return best


def fit_swap_decay(deltas, D, err, taus):
    """D[tau][delta] = A_tau exp(-delta / T1e): one T1e, one A per tau, no floor."""
    from scipy.optimize import least_squares
    deltas = np.asarray(deltas, float)
    y = np.concatenate([D[t] for t in taus]); s = np.maximum(np.concatenate([err[t] for t in taus]), 1e-3)

    def model(p):
        return np.concatenate([p[1 + k] * np.exp(-deltas / p[0]) for k in range(len(taus))])
    z = least_squares(lambda p: (model(p) - y) / s, [60.0] + [max(D[t][0], 0.05) for t in taus],
                      bounds=([2.0] + [-0.5] * len(taus), [2000.0] + [1.5] * len(taus)))
    cov = np.linalg.pinv(z.jac.T @ z.jac)
    return dict(T1e=float(z.x[0]), T1e_err=float(np.sqrt(cov[0, 0])), A={str(t): float(z.x[1 + k]) for k, t in enumerate(taus)},
                chi2=float(2 * z.cost), dof=len(y) - len(z.x))


def pathway(deficit, e_verdict_, fits, fast_at_swap):
    """The PATHWAY rule of the docstring. fits: kind -> fit dict of the four models."""
    if deficit != "DEFICIT":
        return "NONE_NEEDED", []
    best_all = min(f["chi2"] for f in fits.values())
    if e_verdict_ == "E_FAST":
        return ("FAST_E" if fast_at_swap["chi2"] - best_all < CHI2_STEP else "FAST_E_PLUS"), ["fast"]
    pool = {k: f for k, f in fits.items() if k != "fast" or e_verdict_ == "UNCLEAR"}
    best = min(f["chi2"] for f in pool.values())
    close = [k for k in KINDS if k in pool and pool[k]["chi2"] - best < CHI2_STEP]
    if e_verdict_ == "UNCLEAR":
        return "UNRESOLVED", close
    return "+".join(NAMES[k] for k in close), close


def e_verdict(r, sr):
    if (r - 1) / sr > 3:
        return "E_FAST"
    if abs(r - 1) / sr < 2 and (R_FAST - r) / sr > 3:
        return "E_NORMAL"
    return "UNCLEAR"


# ---------------- analysis ---------------------------------------------------------------------------------------
def analyse(data, qubit, out_dir, n_boot=300, seed=763):
    rng = np.random.default_rng(seed)
    table = rows(qubit)
    top = tc.amp_top(qubit)
    I, Q = np.ravel(data["I"]), np.ravel(data["Q"])
    edges = np.cumsum([0] + [r[7] for r in table])
    block = {r[0]: (I[edges[k]:edges[k + 1]], Q[edges[k]:edges[k + 1]]) for k, r in enumerate(table)}
    theta, thr, is_e = tc.discriminator(*block["ref_g"], *block["ref_e"])
    P = {key: float(is_e(*v).mean()) for key, v in block.items()}
    b = 0.5 * (P["ref_g"] + P["ref_g_end"])
    h = 0.5 * (P["ref_e"] + P["ref_e_end"])
    span = h - b
    report = dict(qubit=qubit.name, amp_top=top, peak_dbm=float(tc.peak_dbm(qubit, top)), b=b, h=h,
                  refs={k: P[k] for k in ("ref_g", "ref_e", "ref_g_end", "ref_e_end")},
                  # the state after the thermal cycle, to compare with 12-02 (readout -36.7 dBm, 2 us; f_r 6403.1, f_q 5095.8 MHz)
                  state=dict(readout_dbm=float(tc.peak_dbm(qubit, 1.0)),
                             readout_ns=int(qubit.resonator.operations["readout"].length),
                             strong_ns=common.STRONG_NS,
                             f_r_mhz=float(qubit.resonator.RF_frequency * 1e-6), f_q_mhz=float(qubit.f_01 * 1e-6)))
    if span < 0.5:
        report.update(code="STOP_CONTROL", message="prepared g and e are not separated: check the qubit")
        return report

    # T1 without a pulse, before and after the strong pulses
    t1_fits = {}
    for tag in ("t1", "t1_end"):
        yy = np.array([P[(tag, t)] for t in T1_DELAYS_US])
        t1_fits[tag] = dict(tc.exp_fit(T1_DELAYS_US, yy, tc.binom_err(yy, T1_SHOTS), b, tc.binom_err(b, 1.5 * REF_SHOTS)), e_like=yy.tolist())
    a_, z_ = t1_fits["t1"], t1_fits["t1_end"]
    if z_["T"] != z_["T"]:
        report.update(code="NO_T1", message="the T1 fit after the pulses failed, so nothing can be compared with it")
        return report
    drift = (z_["T"] - a_["T"]) / np.hypot(a_["err"], z_["err"]) if a_["T"] == a_["T"] else float("nan")
    if abs(drift) < 2:
        yy = np.concatenate((a_["e_like"], z_["e_like"]))
        pooled = tc.exp_fit(np.tile(T1_DELAYS_US, 2), yy, tc.binom_err(yy, T1_SHOTS), b, tc.binom_err(b, 1.5 * REF_SHOTS))
        T1, T1e_ref, t1_used = pooled["T"], pooled["err"], "pooled"
    else:
        T1, T1e_ref, t1_used = z_["T"], z_["err"], "end"
    report["T1"] = dict(T=T1, err=T1e_ref, used=t1_used, drift_sigma=float(drift),
                        verdict="T1_STABLE" if abs(drift) < 2 else "T1_DRIFT", delays_us=list(T1_DELAYS_US),
                        before=t1_fits["t1"], after=t1_fits["t1_end"])

    # weak |g> spectroscopy with the readout pulse: the resonance and kappa on this cooldown
    z = np.array([np.mean(block[("spec", f)][0]) + 1j * np.mean(block[("spec", f)][1]) for f in SPEC_OFFSETS_MHZ])
    spec = tc.fit_notch(SPEC_OFFSETS_MHZ, z, qubit.resonator.operations["readout"].length * 1e-3)
    report["spectroscopy"] = dict(offsets_mhz=list(SPEC_OFFSETS_MHZ), abs_z=np.abs(z).tolist(),
                                  center_mhz=spec["center"], center_err=spec["center_err"], kappa_mhz=spec["kappa"],
                                  kappa_err=spec["kappa_err"], readout_minus_resonance_mhz=-spec["center"])

    # (4) fine amplitude sweep at the readout frequency
    amps = sweep_amps(qubit)
    y = np.array([P[("sweep", a)] for a in amps])
    rise = y - P["ref_g"]
    sweep = dict(amps=amps, db=sweep_db(qubit), e_like=y.tolist(), baseline=P["ref_g"], margin_db={}, onset_dbm={})
    for lv in LEVELS:
        a_th = tc.crossing(amps, rise, lv)
        boot = []
        for _ in range(n_boot):
            yb = rng.binomial(SWEEP_SHOTS, np.clip(y, 0, 1)) / SWEEP_SHOTS
            bb = rng.binomial(REF_SHOTS, np.clip(P["ref_g"], 0, 1)) / REF_SHOTS
            c = tc.crossing(amps, yb - bb, lv)
            if c is not None:
                boot.append(20 * np.log10(c))
        sweep["margin_db"][str(lv)] = dict(value=None if a_th is None else float(20 * np.log10(a_th)),
                                           err=float(np.std(boot)) if len(boot) > 10 else None)
        sweep["onset_dbm"][str(lv)] = None if a_th is None else float(tc.peak_dbm(qubit, a_th))
    report["sweep"] = sweep

    # (3) residual at the power limit
    S0 = np.array([P[("res", t, 0)] for t in RES_DELAYS_US])
    S1 = np.array([P[("res", t, 1)] for t in RES_DELAYS_US])
    e0, e1 = tc.binom_err(S0, RES_SHOTS), tc.binom_err(S1, RES_SHOTS)
    p_g, p_e = (h - S0) / span, (h - S1) / span
    p_h = 1 - p_g - p_e
    ref_err = np.hypot(tc.binom_err(h, 1.5 * REF_SHOTS), tc.binom_err(b, 1.5 * REF_SHOTS))
    err_e, err_h = np.hypot(e1, ref_err) / span, np.sqrt(e0 ** 2 + e1 ** 2 + ref_err ** 2) / span
    dark = tc.fit_dark_level(RES_DELAYS_US, p_e, p_h, err_e, err_h)
    c = fit_extended(RES_DELAYS_US, S0, S1, b, h, T1, T1e_ref, "ladder")
    fits = {kind: fit_extended(RES_DELAYS_US, S0, S1, b, h, T1, T1e_ref, kind) for kind in KINDS}
    tf = np.linspace(0, RES_DELAYS_US[-1], 1401)
    peak_model = float(c["R0"] * populations(tf, c["j"], c["T1"])[1].max())
    k = int(np.argmax(p_e))
    better = [f["chi2"] for kind, f in fits.items() if LOWERS[kind](f["x"])]
    gain = float(c["chi2"] - min(better)) if better else 0.0
    report["residual"] = dict(delays_us=list(RES_DELAYS_US), S0=S0.tolist(), S1=S1.tolist(), p_g=p_g.tolist(), p_e=p_e.tolist(),
                              p_h=p_h.tolist(), err_e=err_e.tolist(), err_h=err_h.tolist(), cascade=c,
                              dark=dark, **fits, cascade_peak=peak_model, p_e_max=float(p_e[k]),
                              p_e_max_err=float(err_e[k]), p_e_max_at=float(RES_DELAYS_US[k]), chi2_gain=gain,
                              verdict="DEFICIT" if gain > CHI2_STEP else "NO_DEFICIT")

    # (2) |e> lifetime after the pulse, from the swap difference
    D, Derr = {}, {}
    for tau in TAUS_US:
        s0 = np.array([P[("diff", tau, d, 0)] for d in DELTAS_US])
        s1 = np.array([P[("diff", tau, d, 1)] for d in DELTAS_US])
        D[tau] = s1 - s0
        Derr[tau] = np.hypot(tc.binom_err(s0, DIFF_SHOTS), tc.binom_err(s1, DIFF_SHOTS))
    joint = fit_swap_decay(DELTAS_US, D, Derr, TAUS_US)
    per_tau = {str(t): fit_swap_decay(DELTAS_US, D, Derr, (t,)) for t in TAUS_US}
    r = T1 / joint["T1e"]
    sr = r * np.hypot(T1e_ref / T1, joint["T1e_err"] / joint["T1e"])
    report["swap"] = dict(taus_us=list(TAUS_US), deltas_us=list(DELTAS_US), D={str(t): D[t].tolist() for t in TAUS_US},
                          D_err={str(t): Derr[t].tolist() for t in TAUS_US}, joint=joint, per_tau=per_tau,
                          r=float(r), r_err=float(sr), verdict=e_verdict(r, sr))

    # which change of the ladder explains the deficit (PATHWAY rule)
    fast_at_swap = fit_extended(RES_DELAYS_US, S0, S1, b, h, T1, T1e_ref, "fast", x_fixed=float(np.clip(r, 0.2, 20)))
    path, survivors = pathway(report["residual"]["verdict"], report["swap"]["verdict"], fits, fast_at_swap)
    report["pathway"] = dict(verdict=path, survivors=survivors, fast_at_swap=fast_at_swap,
                             chi2={"ladder": c["chi2"], **{kind: f["chi2"] for kind, f in fits.items()}})

    # figure
    plt = common.figure()
    fig, ax = plt.subplots(1, 4, figsize=(17, 3.8))
    ax[0].plot(sweep["db"], rise, "o-")
    for lv in LEVELS:
        ax[0].axhline(lv, ls=":", color="0.5")
    ax[0].set_xlabel("pulse above calibrated readout (dB)"); ax[0].set_ylabel("excited-like rise above prepared g")
    ax[0].set_title("(4) onset at the readout frequency", fontsize=9)
    tt = np.geomspace(RES_DELAYS_US[0], RES_DELAYS_US[-1], 200)
    ax[1].errorbar(RES_DELAYS_US, p_h, yerr=err_h, fmt="o", label="above e")
    ax[1].errorbar(RES_DELAYS_US, p_e, yerr=err_e, fmt="s", label="in e")
    pc = populations(tt, c["j"], c["T1"])
    ax[1].plot(tt, c["R0"] * pc[1], "--", color="C1", label=f"cascade j={c['j']}: $\\chi^2$ {c['chi2']:.0f}")
    for kind, ls, col in (("fast", "-", "C3"), ("bypass", "-.", "C2"), ("upper", ":", "C4"), ("upper3", ":", "C5")):
        fit_ = fits[kind]
        pp = populations(tt, fit_["j"], fit_["T1"], fit_["x"], kind)
        ax[1].plot(tt, fit_["R0"] * pp[1], ls, color=col, label=f"{kind} x={fit_['x']:.2f}: $\\chi^2$ {fit_['chi2']:.0f}")
    ax[1].set_xscale("log"); ax[1].set_xlabel("delay ($\\mu$s)"); ax[1].set_ylabel("population"); ax[1].legend(fontsize=6)
    ax[1].set_title(f"(3) residual after x{top}", fontsize=9)
    dd = np.linspace(0, DELTAS_US[-1], 200)
    for k_, tau in enumerate(TAUS_US):
        ax[2].errorbar(DELTAS_US, D[tau], yerr=Derr[tau], fmt="o", color=f"C{k_}", label=f"$\\tau$ = {tau} $\\mu$s")
        A = joint["A"][str(tau)]
        ax[2].plot(dd, A * np.exp(-dd / joint["T1e"]), "-", color=f"C{k_}")
        ax[2].plot(dd, A * np.exp(-dd / T1), ":", color=f"C{k_}")
    ax[2].set_xlabel("$\\delta$ after the swapping $\\pi$ ($\\mu$s)"); ax[2].set_ylabel("$S_\\pi - S_0$")
    ax[2].set_title(f"(2) $T_{{1e}}$ {joint['T1e']:.0f} $\\pm$ {joint['T1e_err']:.0f} $\\mu$s after the pulse; "
                    f"$T_1$ {T1:.0f} (dotted)", fontsize=8)
    ax[2].legend(fontsize=7)
    ff = np.linspace(SPEC_OFFSETS_MHZ[0], SPEC_OFFSETS_MHZ[-1], 400)
    ax[3].plot(SPEC_OFFSETS_MHZ, np.abs(z), "o", ms=3)
    ax[3].plot(ff, np.abs(tc.notch_from(spec, ff)), "-")
    ax[3].set_xlabel("offset from readout frequency (MHz)"); ax[3].set_ylabel("|S| (a.u.)")
    ax[3].set_title(f"|g> resonance {spec['center']:+.3f} MHz, $\\kappa$ {spec['kappa']:.2f}; "
                    f"T1 {a_['T']:.0f} before, {z_['T']:.0f} after the pulses", fontsize=8)
    fig.tight_layout(); fig.savefig(out_dir / "review.png", dpi=150); plt.close(fig)

    m = sweep["margin_db"]["0.1"]
    msg_m = "onset not reached" if m["value"] is None else f"onset {m['value']:.1f} dB above readout"
    report.update(code="MEASURED", message=f"{report['T1']['verdict']}; {report['swap']['verdict']}: T1e {joint['T1e']:.0f} +- {joint['T1e_err']:.0f} us vs T1 "
                  f"{T1:.0f} +- {T1e_ref:.0f} (r {r:.2f} +- {sr:.2f}); {report['residual']['verdict']}: cascade peak "
                  f"{peak_model:.2f} vs p_e {p_e[k]:.2f} +- {err_e[k]:.2f}, chi2 gain {gain:.0f}; pathway {path}; {msg_m}")
    return report


if __name__ == "__main__":
    common.run_cli("trace6_review", build, estimate, analyse, __doc__)
