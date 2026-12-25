"""Job 3 of 4: what remains after a strong pulse, and does it decay the way a cascade would?

Prepared g, a 2 us pulse at the readout frequency with amplitude a, wait t, an optional pi pulse, the calibrated readout.
T1 and references are measured in the same job.

Every level above e reads like e at this readout, so with h the e-like fraction of prepared e and b that of prepared g,
the reads without (S0) and with (S1) the pi pulse give
    p_g = (h - S0) / (h - b),   p_e = (h - S1) / (h - b),   p_h = 1 - p_g - p_e   (levels above e).
Null model (ii): from level j the population steps down at k / T1, so it must pass through |e>, where a pi pulse acts.
Alternative: a pi-immune level that returns straight to g with its own lifetime.
"""
import numpy as np
import common
import trace_common as tc

AMPS = (1.5, 2.2, 3.3)                                    # the power limit is appended as the fourth
DELAYS_US = (3, 10, 30, 60, 100, 160, 250, 400, 700)
N_SHOTS = 150
RESET_NS = 1_200_000
T1_DELAYS_US = (2, 10, 25, 50, 80, 120, 180, 260)
T1_SHOTS = 150
T1_RESET_NS = 500_000
REF_SHOTS = 300


def amps(qubit):
    return list(AMPS) + [tc.amp_top(qubit)]


def rows(qubit):
    """(label, amplitude, wait us, pi after, prepared, shots, reset ns)."""
    out = [("ref_g", 0.0, 0.004, 0, 0, REF_SHOTS, RESET_NS), ("ref_e", 0.0, 0.004, 0, 1, REF_SHOTS, RESET_NS)]
    for a in amps(qubit):
        for t in DELAYS_US:
            for pi in (0, 1):
                out.append((("res", a, t, pi), a, t, pi, 0, N_SHOTS, RESET_NS))
    out += [(("t1", t), 0.0, t, 0, 1, T1_SHOTS, T1_RESET_NS) for t in T1_DELAYS_US]
    out += [("ref_g_end", 0.0, 0.004, 0, 0, REF_SHOTS // 2, RESET_NS), ("ref_e_end", 0.0, 0.004, 0, 1, REF_SHOTS // 2, RESET_NS)]
    return out


def build(machine, qubit):
    from qm.qua import program, declare, declare_stream, for_, for_each_, save, align, wait, if_, stream_processing, fixed
    common.add_readout_hi(qubit)
    table = rows(qubit)
    tc.check_scales(qubit, [r[1] for r in table])
    xy, rr = qubit.xy.name, qubit.resonator.name
    scales = [r[1] / common.BASE_SCALE for r in table]
    strong = [int(r[1] > 0) for r in table]
    waits = [max(int(round(r[2] * 250)), 4) for r in table]
    pis = [r[3] for r in table]
    preps = [r[4] for r in table]
    shots = [r[5] for r in table]
    resets = [r[6] // 4 for r in table]
    with program() as prog:
        n = declare(int); w = declare(int); pi = declare(int); prep = declare(int); on = declare(int); count = declare(int); reset = declare(int)
        sc = declare(fixed); I0 = declare(fixed); Q0 = declare(fixed); I = declare(fixed); Q = declare(fixed)
        n_st = declare_stream(); I_st = declare_stream(); Q_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        align()
        with for_each_((sc, on, w, pi, prep, count, reset), (scales, strong, waits, pis, preps, shots, resets)):
            with for_(n, 0, n < count, n + 1):
                save(n, n_st)
                wait(reset, xy, rr)
                qubit.align()
                with if_(prep == 1):
                    qubit.xy.play("x180")
                qubit.align()
                with if_(on == 1):
                    qubit.resonator.measure(common.BASE_OP, amplitude_scale=sc, qua_vars=(I0, Q0))
                qubit.resonator.wait(w)
                qubit.align()
                with if_(pi == 1):
                    qubit.xy.play("x180")
                qubit.align()
                qubit.resonator.measure("readout", qua_vars=(I, Q))
                save(I, I_st); save(Q, Q_st)
                qubit.resonator.wait(common.DEPLETION_NS // 4)
                qubit.align()
        with stream_processing():
            n_st.save("n")
            I_st.buffer(sum(shots)).save("I")
            Q_st.buffer(sum(shots)).save("Q")
    return prog


def estimate(qubit):
    ro = qubit.resonator.operations["readout"].length + qubit.resonator.time_of_flight
    x180 = qubit.xy.operations["x180"].length
    ns = sum(r[5] * (r[6] + 2 * x180 + (ro if r[1] > 0 else 0) + r[2] * 1000 + ro + common.DEPLETION_NS) for r in rows(qubit))
    return ns * 1e-9, ns * common.SLOPE_MAX * 1e-9


def analyse(data, qubit, out_dir):
    table = rows(qubit)
    I, Q = np.ravel(data["I"]), np.ravel(data["Q"])
    edges = np.cumsum([0] + [r[5] for r in table])
    block = {r[0]: (I[edges[k]:edges[k + 1]], Q[edges[k]:edges[k + 1]]) for k, r in enumerate(table)}
    count = {r[0]: r[5] for r in table}
    theta, thr, is_e = tc.discriminator(*block["ref_g"], *block["ref_e"])
    P = {key: float(is_e(*v).mean()) for key, v in block.items()}
    b = 0.5 * (P["ref_g"] + P["ref_g_end"])
    h = 0.5 * (P["ref_e"] + P["ref_e_end"])
    span = h - b

    t1_y = np.array([P[("t1", t)] for t in T1_DELAYS_US])
    t1 = tc.exp_fit(T1_DELAYS_US, t1_y, tc.binom_err(t1_y, T1_SHOTS), b, tc.binom_err(b, 1.5 * REF_SHOTS))
    T1 = t1["T"]
    report = dict(qubit=qubit.name, b=b, h=h, refs={k: P[k] for k in ("ref_g", "ref_e", "ref_g_end", "ref_e_end")},
                  T1=dict(t1, delays_us=list(T1_DELAYS_US), e_like=t1_y.tolist()), delays_us=list(DELAYS_US), amps=amps(qubit), per_amp={})
    for a in amps(qubit):
        S0 = np.array([P[("res", a, t, 0)] for t in DELAYS_US])
        S1 = np.array([P[("res", a, t, 1)] for t in DELAYS_US])
        e0, e1 = tc.binom_err(S0, N_SHOTS), tc.binom_err(S1, N_SHOTS)
        p_g, p_e = (h - S0) / span, (h - S1) / span
        p_h = 1 - p_g - p_e
        # the references set the scale for every point, so their uncertainty is added to each
        ref_err = np.hypot(tc.binom_err(h, 1.5 * REF_SHOTS), tc.binom_err(b, 1.5 * REF_SHOTS))
        err_e, err_h = np.hypot(e1, ref_err) / span, np.sqrt(e0 ** 2 + e1 ** 2 + ref_err ** 2) / span
        entry = dict(S0=S0.tolist(), S1=S1.tolist(), p_g=p_g.tolist(), p_e=p_e.tolist(), p_h=p_h.tolist(), err_e=err_e.tolist(), err_h=err_h.tolist())
        if T1 == T1:
            casc = tc.fit_cascade(DELAYS_US, p_e, p_h, err_e, err_h, T1)
            dark = tc.fit_dark_level(DELAYS_US, p_e, p_h, err_e, err_h)
            entry.update(cascade=casc["best"], cascade_dof=casc["dof"], cascade_all=casc["all"], dark=dark,
                         preferred="dark level" if dark["chi2"] < casc["best"]["chi2"] else "cascade")
        report["per_amp"][str(a)] = entry

    plt = common.figure()
    A = amps(qubit)
    fig, axes = plt.subplots(1, len(A) + 1, figsize=(4 * (len(A) + 1), 3.8), sharey=False)
    tt = np.geomspace(DELAYS_US[0], DELAYS_US[-1], 200)
    for ax, a in zip(axes, A):
        e = report["per_amp"][str(a)]
        ax.errorbar(DELAYS_US, e["p_h"], yerr=e["err_h"], fmt="o", label="above e (reads e, $\\pi$-immune)")
        ax.errorbar(DELAYS_US, e["p_e"], yerr=e["err_e"], fmt="s", label="in e (moved by $\\pi$)")
        if "cascade" in e:
            c = e["cascade"]
            p = tc.cascade_populations(tt, c["j"], T1)
            ax.plot(tt, c["R0"] * p[2:].sum(axis=0), "--", color="C0")
            ax.plot(tt, c["R0"] * p[1], "--", color="C1", label=f"cascade from j={c['j']}: $\\chi^2$ {c['chi2']:.0f}")
            d = e["dark"]
            ax.plot(tt, d["R0"] * np.exp(-tt / d["tau_us"]), "-", color="C0", label=f"dark level, $\\tau$ {d['tau_us']:.0f} $\\mu$s: $\\chi^2$ {d['chi2']:.0f}")
        ax.set_xscale("log"); ax.set_title(f"x{a}", fontsize=9); ax.set_xlabel("delay ($\\mu$s)"); ax.legend(fontsize=6)
    axes[-1].plot(T1_DELAYS_US, t1_y, "o")
    if T1 == T1:
        u = np.linspace(0, T1_DELAYS_US[-1], 200)
        axes[-1].plot(u, t1["a"] * np.exp(-u / T1) + t1["b"], label=f"$T_1$ {T1:.0f} $\\pm$ {t1['err']:.0f} $\\mu$s")
    axes[-1].set_xlabel("delay ($\\mu$s)"); axes[-1].set_title("T1, same job", fontsize=9); axes[-1].legend(fontsize=7)
    axes[0].set_ylabel("population")
    fig.tight_layout(); fig.savefig(out_dir / "residual.png", dpi=150); plt.close(fig)

    if span < 0.5:
        report.update(code="STOP_CONTROL", message="prepared g and e are not separated: check the qubit")
    elif T1 != T1:
        report.update(code="NO_T1", message="the T1 fit failed, so the cascade cannot be tested")
    else:
        top = report["per_amp"][str(A[-1])]
        report.update(code="MEASURED", message=f"T1 {T1:.0f} us; at x{A[-1]}: cascade j={top['cascade']['j']} chi2 {top['cascade']['chi2']:.0f}, "
                      f"dark level tau {top['dark']['tau_us']:.0f} us chi2 {top['dark']['chi2']:.0f} ({top['cascade_dof']} points)")
    return report


if __name__ == "__main__":
    common.run_cli("trace3_residual", build, estimate, analyse, __doc__)
