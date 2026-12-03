"""Job 4 of 4: is the residual a qubit population or a change in the resonator?

Low-power resonator spectroscopy of prepared g and e (references), and of prepared g at three delays after a pulse
at the power limit. Each shot is in one state, so an averaged spectrum is a mixture of the dips of the states present:
    z = (1 - p_e - p_x) S(f; f_g) + p_e S(f; f_e) + p_x S(f; f_x)
with the line shape S fixed from the g reference. A qubit population in another level shows up as a second dip at
its own dispersive shift f_x; a change in the resonator shows up as one dip that moves or broadens instead.
"""
import numpy as np
import common
import trace_common as tc

PROBE_OFFSETS_MHZ = np.round(np.arange(-2.5, 1.501, 0.1), 3)
PROBE_REL = 0.3
N_REPS = 50
RESET_NS = 1_200_000
CONDITIONS = (("ref_g", 0, 0, 3), ("ref_e", 1, 0, 3), ("after_10", 0, 1, 10), ("after_100", 0, 1, 100), ("after_300", 0, 1, 300))
T1_DELAYS_US = (2, 10, 25, 50, 80, 120, 180, 260)     # T1 in the same job, from averaged I/Q against a g reference
T1_SHOTS = 150
T1_RESET_NS = 500_000


def build(machine, qubit):
    from qm.qua import program, declare, declare_stream, for_, for_each_, save, align, wait, if_, stream_processing, fixed, update_frequency
    common.add_readout_hi(qubit)
    top = tc.amp_top(qubit)
    tc.check_scales(qubit, (top, PROBE_REL))
    if0 = int(qubit.resonator.intermediate_frequency)
    xy, rr = qubit.xy.name, qubit.resonator.name
    freqs = [int(if0 + d * 1e6) for d in PROBE_OFFSETS_MHZ]
    with program() as prog:
        n = declare(int); f = declare(int); w = declare(int); prep = declare(int)
        I0 = declare(fixed); Q0 = declare(fixed); I = declare(fixed); Q = declare(fixed)
        n_st = declare_stream(); I_st = declare_stream(); Q_st = declare_stream(); tI_st = declare_stream(); tQ_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        align()
        with for_(n, 0, n < N_REPS, n + 1):
            save(n, n_st)
            for _, prepared, strong, t_us in CONDITIONS:
                with for_each_(f, freqs):
                    wait(RESET_NS // 4, xy, rr)
                    qubit.align()
                    if prepared:
                        qubit.xy.play("x180")
                    qubit.align()
                    if strong:
                        qubit.resonator.measure(common.BASE_OP, amplitude_scale=top / common.BASE_SCALE, qua_vars=(I0, Q0))
                    qubit.resonator.wait(int(t_us * 250))
                    qubit.align()
                    update_frequency(rr, f)
                    qubit.resonator.measure(common.BASE_OP, amplitude_scale=PROBE_REL / common.BASE_SCALE, qua_vars=(I, Q))
                    update_frequency(rr, if0)
                    save(I, I_st); save(Q, Q_st)
                    qubit.resonator.wait(common.DEPLETION_NS // 4)
                    qubit.align()
        t1_waits = [4] + [int(t * 250) for t in T1_DELAYS_US]
        t1_preps = [0] + [1] * len(T1_DELAYS_US)
        with for_(n, 0, n < T1_SHOTS, n + 1):
            with for_each_((w, prep), (t1_waits, t1_preps)):
                wait(T1_RESET_NS // 4, xy, rr)
                qubit.align()
                with if_(prep == 1):
                    qubit.xy.play("x180")
                qubit.xy.wait(w)
                qubit.align()
                qubit.resonator.measure("readout", qua_vars=(I, Q))
                save(I, tI_st); save(Q, tQ_st)
                qubit.resonator.wait(common.DEPLETION_NS // 4)
                qubit.align()
        with stream_processing():
            n_st.save("n")
            I_st.buffer(len(CONDITIONS), len(freqs)).average().save("I")
            Q_st.buffer(len(CONDITIONS), len(freqs)).average().save("Q")
            tI_st.buffer(len(T1_DELAYS_US) + 1).average().save("t1_I")
            tQ_st.buffer(len(T1_DELAYS_US) + 1).average().save("t1_Q")
    return prog


def estimate(qubit):
    ro = qubit.resonator.operations["readout"].length + qubit.resonator.time_of_flight
    x180 = qubit.xy.operations["x180"].length
    per = [RESET_NS + p * x180 + s * ro + t * 1000 + ro + common.DEPLETION_NS for _, p, s, t in CONDITIONS]
    ns = N_REPS * len(PROBE_OFFSETS_MHZ) * sum(per)
    ns += T1_SHOTS * sum(T1_RESET_NS + x180 + t * 1000 + ro + common.DEPLETION_NS for t in (0,) + T1_DELAYS_US)
    return ns * 1e-9, ns * common.SLOPE_MAX * 1e-9


def _mixture_fit(f, z, ref, center_e, sigma):
    """Free p_e, p_x and f_x; the line shape is the g reference's."""
    from scipy.optimize import least_squares
    S_g, S_e = tc.notch_from(ref, f), tc.notch_from(ref, f, center=center_e)

    def model(p):
        return (1 - p[0] - p[1]) * S_g + p[0] * S_e + p[1] * tc.notch_from(ref, f, center=p[2])
    res = lambda p: np.concatenate(((model(p) - z).real, (model(p) - z).imag)) / sigma
    best = min((least_squares(res, [0.02, 0.2, fx], bounds=([0, 0, f[0] - 1], [1, 1, f[-1] + 1])) for fx in np.linspace(f[0], f[-1], 9)),
               key=lambda r: r.cost)
    cov = np.linalg.pinv(best.jac.T @ best.jac)
    err = np.sqrt(np.abs(np.diag(cov)))
    return dict(p_e=float(best.x[0]), p_e_err=float(err[0]), p_x=float(best.x[1]), p_x_err=float(err[1]), f_x=float(best.x[2]),
                f_x_err=float(err[2]), chi2=float(2 * best.cost), dof=2 * len(f) - 3, model=model(best.x))


def _shifted_fit(f, z, ref, sigma):
    """One dip with its own centre, width and depth: a changed resonator."""
    from scipy.optimize import least_squares
    m = lambda p: tc.notch(f, ref["C"][0] + 1j * ref["C"][1], ref["tau_us"], p[0], ref["phi"], p[1], p[2])
    res = lambda p: np.concatenate(((m(p) - z).real, (m(p) - z).imag)) / sigma
    best = least_squares(res, [ref["depth"], ref["center"], ref["kappa"]], bounds=([0, f[0], 0.05], [1.5, f[-1], 5]))
    return dict(depth=float(best.x[0]), center=float(best.x[1]), kappa=float(best.x[2]), chi2=float(2 * best.cost), dof=2 * len(f) - 3, model=m(best.x))


def analyse(data, qubit, out_dir):
    f = PROBE_OFFSETS_MHZ
    z = np.reshape(data["I"], (len(CONDITIONS), len(f))) + 1j * np.reshape(data["Q"], (len(CONDITIONS), len(f)))
    names = [c[0] for c in CONDITIONS]
    ref = tc.fit_notch(f, z[names.index("ref_g")])
    ref_e = tc.fit_notch(f, z[names.index("ref_e")])
    sigma = np.sqrt(2 * ref["cost"] / max(2 * len(f) - 7, 1)) * np.max(np.abs(z[names.index("ref_g")]))
    res3 = tc.latest_report("trace3_residual", qubit.name)
    expected = None
    if res3 and res3.get("code") == "MEASURED":
        top = res3["per_amp"][str(res3["amps"][-1])]
        expected = {t: float(np.interp(t, res3["delays_us"], top["p_h"])) for t in (10, 100, 300)}
    # T1: averaged I/Q projected on the line from the g reference to the earliest prepared-e point
    zt = np.ravel(data["t1_I"]) + 1j * np.ravel(data["t1_Q"])
    axis = zt[1] - zt[0]
    x = ((zt[1:] - zt[0]) * np.conj(axis)).real / abs(axis) ** 2
    t1 = tc.exp_fit(T1_DELAYS_US, x, np.full(len(x), 0.02), t0=60)
    if t1["T"] == t1["T"]:
        rms = float(np.sqrt(np.mean((x - (t1["a"] * np.exp(-np.array(T1_DELAYS_US) / t1["T"]) + t1["b"])) ** 2) * len(x) / max(len(x) - 3, 1)))
        t1["err"] *= max(rms, 1e-3) / 0.02
    report = dict(qubit=qubit.name, ref_g=ref, ref_e=ref_e, noise=float(sigma), expected_p_above_e_from_trace3=expected, after={},
                  T1=dict(t1, delays_us=list(T1_DELAYS_US), projected=x.tolist()))
    for k, (name, _, strong, t) in enumerate(CONDITIONS):
        if not strong:
            continue
        unchanged = float(np.sum(np.abs(tc.notch_from(ref, f) - z[k]) ** 2) / sigma ** 2)
        mix = _mixture_fit(f, z[k], ref, ref_e["center"], sigma)
        shift = _shifted_fit(f, z[k], ref, sigma)
        report["after"][name] = dict(delay_us=t, chi2_unchanged=unchanged, mixture={k2: v for k2, v in mix.items() if k2 != "model"},
                                     shifted={k2: v for k2, v in shift.items() if k2 != "model"},
                                     preferred="population in another level" if mix["chi2"] < shift["chi2"] else "changed resonator")
        report["after"][name]["_models"] = (mix["model"], shift["model"])

    plt = common.figure()
    fig, axes = plt.subplots(1, 3, figsize=(13, 3.8))
    ff = np.linspace(f[0], f[-1], 400)
    for ax, (name, _, strong, t) in zip(axes, [c for c in CONDITIONS if c[2]]):
        k = names.index(name)
        e = report["after"][name]
        ax.plot(f, np.abs(z[names.index("ref_g")]), ".", color="0.6", label="g reference")
        ax.plot(f, np.abs(z[k]), "o", ms=3, color="C3", label=f"{t} $\\mu$s after x{tc.amp_top(qubit)}")
        mix_m, shift_m = e.pop("_models")
        ax.plot(f, np.abs(mix_m), "-", color="C0", label=f"mixture: $p_x$ {e['mixture']['p_x']:.2f} at {e['mixture']['f_x']:+.2f} MHz, $\\chi^2$ {e['mixture']['chi2']:.0f}")
        ax.plot(f, np.abs(shift_m), "--", color="C2", label=f"shifted dip: $\\chi^2$ {e['shifted']['chi2']:.0f}")
        ax.set_xlabel("offset from readout frequency (MHz)"); ax.legend(fontsize=6)
    axes[0].set_ylabel("|S| (a.u.)")
    fig.tight_layout(); fig.savefig(out_dir / "rivals.png", dpi=150); plt.close(fig)
    for e in report["after"].values():
        e.pop("_models", None)

    if ref["center_err"] > 0.1:
        report.update(code="STOP_CONTROL", message="the g reference spectrum is not resolved")
    else:
        late = report["after"]["after_100"]
        report.update(code="MEASURED", message=f"100 us after: mixture p_x {late['mixture']['p_x']:.2f} at {late['mixture']['f_x']:+.2f} MHz "
                      f"(chi2 {late['mixture']['chi2']:.0f}) vs shifted dip chi2 {late['shifted']['chi2']:.0f}; unchanged {late['chi2_unchanged']:.0f}; T1 {t1['T']:.0f} us")
    return report


if __name__ == "__main__":
    common.run_cli("trace4_rivals", build, estimate, analyse, __doc__)
