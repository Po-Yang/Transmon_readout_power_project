"""Job 6: the three checks the peer review asked for, in one job on the current cooldown.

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
(3) The residual at the power limit, as in trace3 (delays 3-700 us, read with and without pi).
    Is the |e> deficit against the ladder cascade still there?
(4) Prepared g and a 2 us pulse at the readout frequency, in 0.5 dB amplitude steps.
    Where does g start to read as excited (rise 0.1 and 0.25 above prepared g)? This measures the margin above the
    calibrated readout directly, with no fit across offsets.

Decision rules, fixed before the run (r = T1 / T1e from one fit over both waits tau, sigma its error):
    E_FAST      (r - 1) / sigma > 3
    E_NORMAL    |r - 1| / sigma < 2 and (2 - r) / sigma > 3        (excludes the 12-02 value r ~ 2)
    UNCLEAR     otherwise
    DEFICIT     one extra parameter that lowers p_e (|e> faster, r > 1, or bypass, beta < 1) improves chi2 of the
                ladder cascade (T1 of this job) by more than 9; NO_DEFICIT otherwise
"""
import numpy as np
import common
import trace_common as tc

SWEEP_DB = tuple(np.round(np.arange(0.0, 7.01, 0.5), 2))   # pulse amplitude above the calibrated readout
SWEEP_SHOTS = 200
SWEEP_RESET_NS = 1_000_000
RES_DELAYS_US = (3, 10, 30, 60, 100, 160, 250, 400, 700)
RES_SHOTS = 150
TAUS_US = (160, 250)                                        # wait after the pulse before the swapping pi
DELTAS_US = (0, 60, 120)                                    # further wait before the readout
DIFF_SHOTS = 400
PULSE_RESET_NS = 1_200_000
T1_DELAYS_US = (2, 10, 25, 50, 80, 120, 180, 260)
T1_SHOTS = 400
T1_RESET_NS = 500_000
REF_SHOTS = 300
MIN_WAIT_US = 0.016
LEVELS = (0.1, 0.25)
R_FAST = 2.0                                                # the 12-02 residual fits r = 2.10 +- 0.21


def sweep_amps():
    return [float(np.round(10 ** (d / 20), 4)) for d in SWEEP_DB]


def rows(qubit):
    """(label, amplitude, tau us, pi after tau, delta us, pi before readout, prepared, shots, reset ns).

    No strong pulse when the amplitude is 0. Rows without a pulse come first, so their short reset is never
    the one that follows a strong pulse.
    """
    top = tc.amp_top(qubit)
    w0 = MIN_WAIT_US
    out = [("ref_g", 0.0, w0, 0, w0, 0, 0, REF_SHOTS, T1_RESET_NS), ("ref_e", 0.0, w0, 0, w0, 0, 1, REF_SHOTS, T1_RESET_NS)]
    out += [(("t1", t), 0.0, t, 0, w0, 0, 1, T1_SHOTS, T1_RESET_NS) for t in T1_DELAYS_US]
    ring = tc.RING_DOWN_NS * 1e-3
    out += [(("sweep", a), a, ring, 0, w0, 0, 0, SWEEP_SHOTS, SWEEP_RESET_NS) for a in sweep_amps()]
    for t in RES_DELAYS_US:
        for pi in (0, 1):
            out.append((("res", t, pi), top, t, 0, w0, pi, 0, RES_SHOTS, PULSE_RESET_NS))
    for tau in TAUS_US:
        for d in DELTAS_US:
            for pi in (0, 1):
                out.append((("diff", tau, d, pi), top, tau, pi, max(d, w0), 0, 0, DIFF_SHOTS, PULSE_RESET_NS))
    out += [("ref_g_end", 0.0, w0, 0, w0, 0, 0, REF_SHOTS // 2, PULSE_RESET_NS),
            ("ref_e_end", 0.0, w0, 0, w0, 0, 1, REF_SHOTS // 2, PULSE_RESET_NS)]
    return out


def build(machine, qubit):
    from qm.qua import program, declare, declare_stream, for_, for_each_, save, align, wait, if_, stream_processing, fixed
    common.add_readout_hi(qubit)
    table = rows(qubit)
    tc.check_scales(qubit, [r[1] for r in table])
    xy, rr = qubit.xy.name, qubit.resonator.name
    cyc = lambda us: max(int(round(us * 250)), 4)
    cols = dict(sc=[r[1] / common.BASE_SCALE for r in table], on=[int(r[1] > 0) for r in table],
                w1=[cyc(r[2]) for r in table], pm=[r[3] for r in table], w2=[cyc(r[4]) for r in table],
                pe=[r[5] for r in table], prep=[r[6] for r in table], count=[r[7] for r in table],
                reset=[r[8] // 4 for r in table])
    with program() as prog:
        n = declare(int); on = declare(int); w1 = declare(int); pm = declare(int); w2 = declare(int); pe = declare(int)
        prep = declare(int); count = declare(int); reset = declare(int)
        sc = declare(fixed); I0 = declare(fixed); Q0 = declare(fixed); I = declare(fixed); Q = declare(fixed)
        n_st = declare_stream(); I_st = declare_stream(); Q_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        align()
        with for_each_((sc, on, w1, pm, w2, pe, prep, count, reset),
                       tuple(cols[k] for k in ("sc", "on", "w1", "pm", "w2", "pe", "prep", "count", "reset"))):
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
                qubit.resonator.measure("readout", qua_vars=(I, Q))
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
    """Rates k / T1 for k -> k-1. kind 'fast': |e> decays at x / T1. kind 'bypass': each level k >= 2 goes to k-1 with
    probability x and straight to |g> otherwise."""
    n = j + 1
    G = np.zeros((n, n))
    for k in range(1, n):
        g = (x if kind == "fast" and k == 1 else k) / T1_us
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
    p0 = np.zeros(j + 1); p0[j] = 1.0
    return np.array([expm(G * t) @ p0 for t in np.asarray(t_us, float)]).T


def fit_extended(t_us, p_e, p_h, err_e, err_h, T1_us, kind, j_max=8):
    """R0 and x (r for 'fast', beta for 'bypass') for each starting level j, T1 fixed; returns the best j."""
    from scipy.optimize import least_squares
    y = np.concatenate((p_e, p_h)); s = np.maximum(np.concatenate((err_e, err_h)), 1e-3)
    lo, hi, starts = ((0.2, 20.0, (0.7, 1.5, 3.0)) if kind == "fast" else (0.0, 1.0, (0.5, 0.8, 0.95)))
    best = None
    for j in range(2, j_max + 1):
        def res(p):
            P = populations(t_us, j, T1_us, p[1], kind)
            return (p[0] * np.concatenate((P[1], P[2:].sum(axis=0))) - y) / s
        for x0 in starts:
            z = least_squares(res, [0.8, x0], bounds=([0, lo], [1.2, hi]))
            if best is None or z.cost < best[1].cost:
                best = (j, z)
    j, z = best
    cov = np.linalg.pinv(z.jac.T @ z.jac)
    return dict(j=j, R0=float(z.x[0]), x=float(z.x[1]), x_err=float(np.sqrt(cov[1, 1])), chi2=float(2 * z.cost),
                dof=len(y) - 2)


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
                  refs={k: P[k] for k in ("ref_g", "ref_e", "ref_g_end", "ref_e_end")})
    if span < 0.5:
        report.update(code="STOP_CONTROL", message="prepared g and e are not separated: check the qubit")
        return report

    # T1 without a pulse
    t1_y = np.array([P[("t1", t)] for t in T1_DELAYS_US])
    t1 = tc.exp_fit(T1_DELAYS_US, t1_y, tc.binom_err(t1_y, T1_SHOTS), t0=60)
    T1, T1e_ref = t1["T"], t1["err"]
    report["T1"] = dict(t1, delays_us=list(T1_DELAYS_US), e_like=t1_y.tolist())
    if T1 != T1:
        report.update(code="NO_T1", message="the T1 fit failed, so nothing can be compared with it")
        return report

    # (4) fine amplitude sweep at the readout frequency
    amps = sweep_amps()
    y = np.array([P[("sweep", a)] for a in amps])
    rise = y - P["ref_g"]
    sweep = dict(amps=amps, db=list(SWEEP_DB), e_like=y.tolist(), baseline=P["ref_g"], margin_db={})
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
    report["sweep"] = sweep

    # (3) residual at the power limit
    S0 = np.array([P[("res", t, 0)] for t in RES_DELAYS_US])
    S1 = np.array([P[("res", t, 1)] for t in RES_DELAYS_US])
    e0, e1 = tc.binom_err(S0, RES_SHOTS), tc.binom_err(S1, RES_SHOTS)
    p_g, p_e = (h - S0) / span, (h - S1) / span
    p_h = 1 - p_g - p_e
    ref_err = np.hypot(tc.binom_err(h, 1.5 * REF_SHOTS), tc.binom_err(b, 1.5 * REF_SHOTS))
    err_e, err_h = np.hypot(e1, ref_err) / span, np.sqrt(e0 ** 2 + e1 ** 2 + ref_err ** 2) / span
    casc = tc.fit_cascade(RES_DELAYS_US, p_e, p_h, err_e, err_h, T1)
    dark = tc.fit_dark_level(RES_DELAYS_US, p_e, p_h, err_e, err_h)
    fast = fit_extended(RES_DELAYS_US, p_e, p_h, err_e, err_h, T1, "fast")
    byp = fit_extended(RES_DELAYS_US, p_e, p_h, err_e, err_h, T1, "bypass")
    c = casc["best"]
    tf = np.linspace(0, RES_DELAYS_US[-1], 1401)
    peak_model = float(c["R0"] * tc.cascade_populations(tf, c["j"], T1)[1].max())
    k = int(np.argmax(p_e))
    better = [f["chi2"] for f in (fast,) if f["x"] > 1] + [f["chi2"] for f in (byp,) if f["x"] < 1]
    gain = float(c["chi2"] - min(better)) if better else 0.0
    report["residual"] = dict(delays_us=list(RES_DELAYS_US), S0=S0.tolist(), S1=S1.tolist(), p_g=p_g.tolist(), p_e=p_e.tolist(),
                              p_h=p_h.tolist(), err_e=err_e.tolist(), err_h=err_h.tolist(), cascade=c, cascade_dof=casc["dof"],
                              dark=dark, fast=fast, bypass=byp, cascade_peak=peak_model, p_e_max=float(p_e[k]),
                              p_e_max_err=float(err_e[k]), p_e_max_at=float(RES_DELAYS_US[k]), chi2_gain=gain,
                              verdict="DEFICIT" if gain > 9 else "NO_DEFICIT")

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

    # figure
    plt = common.figure()
    fig, ax = plt.subplots(1, 3, figsize=(13, 3.8))
    ax[0].plot(SWEEP_DB, rise, "o-")
    for lv in LEVELS:
        ax[0].axhline(lv, ls=":", color="0.5")
    ax[0].set_xlabel("pulse above calibrated readout (dB)"); ax[0].set_ylabel("excited-like rise above prepared g")
    ax[0].set_title("(4) onset at the readout frequency", fontsize=9)
    tt = np.geomspace(RES_DELAYS_US[0], RES_DELAYS_US[-1], 200)
    ax[1].errorbar(RES_DELAYS_US, p_h, yerr=err_h, fmt="o", label="above e")
    ax[1].errorbar(RES_DELAYS_US, p_e, yerr=err_e, fmt="s", label="in e")
    pc = tc.cascade_populations(tt, c["j"], T1)
    ax[1].plot(tt, c["R0"] * pc[1], "--", color="C1", label=f"cascade j={c['j']}: $\\chi^2$ {c['chi2']:.0f}")
    for fit_, kind, ls in ((fast, "fast", "-"), (byp, "bypass", "-.")):
        pp = populations(tt, fit_["j"], T1, fit_["x"], kind)
        ax[1].plot(tt, fit_["R0"] * pp[1], ls, color="C3" if kind == "fast" else "C2",
                   label=f"{kind} x={fit_['x']:.2f}: $\\chi^2$ {fit_['chi2']:.0f}")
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
    fig.tight_layout(); fig.savefig(out_dir / "review.png", dpi=150); plt.close(fig)

    m = sweep["margin_db"]["0.1"]
    msg_m = "onset not reached" if m["value"] is None else f"onset {m['value']:.1f} dB above readout"
    report.update(code="MEASURED", message=f"{report['swap']['verdict']}: T1e {joint['T1e']:.0f} +- {joint['T1e_err']:.0f} us vs T1 "
                  f"{T1:.0f} +- {T1e_ref:.0f} (r {r:.2f} +- {sr:.2f}); {report['residual']['verdict']}: cascade peak "
                  f"{peak_model:.2f} vs p_e {p_e[k]:.2f} +- {err_e[k]:.2f}, chi2 gain {gain:.0f}; {msg_m}")
    return report


if __name__ == "__main__":
    common.run_cli("trace6_review", build, estimate, analyse, __doc__)
