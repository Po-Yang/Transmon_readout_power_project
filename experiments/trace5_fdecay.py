"""Job 5: how a prepared |f> decays, read with the g/e readout only.

Hypothesis (ii) says a level k decays to k-1 at k/T1, so |f> should decay at 2/T1 and always through |e>. The residual
experiment, as first analysed, found less population in |e> than that. Here the starting state is known, so the cascade is
tested directly.

Job 1  e-f spectroscopy over 270-330 MHz below the g-e line (h_gef_blobs job 1 on a finer grid)
Job 2  e-f Rabi (h_gef_blobs job 2)
Job 3  prepare g, e (references), or f; wait t; then one of three reads:
         R0  nothing                         S0 = b p_g + h p_e + h_f p_f
         R1  pi_ge                           S1 = h p_g + b p_e + h_f p_f
         R3  pi_ef then pi_ge (f -> g)       S3 = h p_g + h_f p_e + b p_f
       b, h: excited-like fraction of prepared g, e. h_f, the same for f, is fitted, so the three reads give p_g, p_e, p_f
       without a three-state readout, and also test the h_k = h assumption of the residual analysis. T1 in the same job.
Fit: p_f = p_f0 exp(-G_f t); a fraction beta of it goes to e, the rest straight to g; e decays at 1/T1.
The cascade predicts G_f T1 = 2 and beta = 1.

    cd qolab-start
    .venv/bin/python ../final_project_tests/experiments/trace5_fdecay.py                       # no token
    .venv/bin/python ../final_project_tests/experiments/trace5_fdecay.py --execute             # spends token
"""
import argparse, datetime, json
import numpy as np
import common
import h_gef_blobs as hg
import trace_common as tc

hg.ANHARM_MHZ = np.arange(270, 330.1, 1.5)          # the line was at 298 MHz on 2026-11-04
TOKEN_CAP_S = 60
JOB_TIMEOUT_S = 20
RESET_NS = 500_000
REF_SHOTS = 500
DELAYS_US = (0.02, 5, 15, 30, 50, 80, 120, 180, 260)
READS = (0, 1, 3)
F_SHOTS = 300
T1_DELAYS_US = (2, 10, 25, 50, 80, 120, 180, 260)
T1_SHOTS = 150


def rows():
    """(label, prepared 0/1/2, wait us, read, shots)."""
    out = [("ref_g", 0, 0.02, 0, REF_SHOTS), ("ref_e", 1, 0.02, 0, REF_SHOTS)]
    out += [(("f", t, r), 2, t, r, F_SHOTS) for t in DELAYS_US for r in READS]
    out += [(("t1", t), 1, t, 0, T1_SHOTS) for t in T1_DELAYS_US]
    return out


def decay_program(machine, qubit, anharm_mhz, a_pi):
    from qm.qua import program, declare, declare_stream, for_, for_each_, save, align, if_, stream_processing, update_frequency, fixed
    hg.check_xy(qubit, a_pi)
    f_if = hg.ef_if(qubit, anharm_mhz)
    if0 = int(qubit.xy.intermediate_frequency)
    table = rows()
    preps = [r[1] for r in table]; waits = [max(int(round(r[2] * 250)), 4) for r in table]
    reads = [r[3] for r in table]; shots = [r[4] for r in table]
    xy = qubit.xy.name
    with program() as prog:
        n = declare(int); prep = declare(int); w = declare(int); rd = declare(int); count = declare(int)
        I = declare(fixed); Q = declare(fixed)
        n_st = declare_stream(); I_st = declare_stream(); Q_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        align()
        with for_each_((prep, w, rd, count), (preps, waits, reads, shots)):
            with for_(n, 0, n < count, n + 1):
                save(n, n_st)
                hg._reset(qubit, RESET_NS)
                with if_(prep >= 1):
                    qubit.xy.play("x180")
                with if_(prep == 2):
                    update_frequency(xy, f_if)
                    qubit.xy.play(hg.EF_OP, amplitude_scale=a_pi)
                    update_frequency(xy, if0)
                qubit.align()
                qubit.xy.wait(w)
                with if_(rd == 3):
                    update_frequency(xy, f_if)
                    qubit.xy.play(hg.EF_OP, amplitude_scale=a_pi)
                    update_frequency(xy, if0)
                with if_(rd >= 1):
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
    spec, rabi, _ = hg.estimate(qubit)
    ns = sum(r[4] * (RESET_NS + 4 * x180 + r[2] * 1000 + ro + common.DEPLETION_NS) for r in rows())
    return [spec, rabi, ns * 1e-9]


# ---------------- analysis of job 3 -------------------------------------------------------------------------
def model(params, t):
    """params = (G, beta, pe0, pf0, hf, b, h, T1). Returns p_g, p_e, p_f and the three reads (S0, S1, S3)."""
    G, beta, pe0, pf0, hf, b, h, T1 = params
    g = 1 / T1
    if abs(g - G) < 1e-9:
        G = G + 1e-9
    pf = pf0 * np.exp(-G * t)
    pe = pe0 * np.exp(-g * t) + beta * G * pf0 * (np.exp(-G * t) - np.exp(-g * t)) / (g - G)
    pg = 1 - pe - pf
    return pg, pe, pf, (b * pg + h * pe + hf * pf, h * pg + b * pe + hf * pf, h * pg + hf * pe + b * pf)


NAMES = ["G", "beta", "pe0", "pf0", "hf", "b", "h", "T1"]


def fit_decay(t, S, n, priors, fixed=None):
    """S: dict read -> array over t. priors: name -> (value, sigma) for b, h, T1, which are fitted within them, so their
    uncertainty reaches every parameter. fixed: name -> value, or a callable of the other parameters."""
    from scipy.optimize import least_squares
    T1 = priors["T1"][0]
    start = dict(G=2 / T1, beta=1.0, pe0=0.03, pf0=0.9, hf=priors["h"][0], b=priors["b"][0], h=priors["h"][0], T1=T1)
    lo = dict(G=0.1 / T1, beta=0.0, pe0=0.0, pf0=0.0, hf=0.0, b=0.0, h=0.3, T1=0.3 * T1)
    hi = dict(G=10 / T1, beta=1.0, pe0=0.5, pf0=1.0, hf=1.0, b=0.5, h=1.0, T1=3 * T1)
    fixed = fixed or {}
    free = [k for k in NAMES if k not in fixed]
    y = np.concatenate([S[r] for r in READS]); s = np.concatenate([tc.binom_err(S[r], n) for r in READS])

    def full(p):
        d = dict(zip(free, p))
        for k, v in fixed.items():
            d[k] = v(d) if callable(v) else v
        return [d[k] for k in NAMES]

    def res(p):
        par = dict(zip(NAMES, full(p)))
        data = (np.concatenate(model(full(p), t)[3]) - y) / s
        prior = [(par[k] - v) / e for k, (v, e) in priors.items()]
        return np.concatenate((data, prior))
    r = least_squares(res, [start[k] for k in free], bounds=([lo[k] for k in free], [hi[k] for k in free]))
    cov = np.linalg.pinv(r.jac.T @ r.jac)
    err = dict(zip(free, np.sqrt(np.abs(np.diag(cov)))))
    p = dict(zip(NAMES, full(r.x)))
    return dict(params={k: float(v) for k, v in p.items()}, errors={k: float(v) for k, v in err.items()}, chi2=float(2 * r.cost),
                dof=len(y) + len(priors) - len(free), cov=cov.tolist(), free=free)


def populations(S0, S1, S3, b, h, hf):
    M = np.array([[b, h, hf], [h, b, hf], [h, hf, b]])
    return np.linalg.solve(M, np.vstack((S0, S1, S3)))


def analyse_decay(I, Q, out_dir):
    table = rows()
    I, Q = np.ravel(I), np.ravel(Q)
    edges = np.cumsum([0] + [r[4] for r in table])
    assert len(I) == edges[-1], (len(I), edges[-1])
    block = {r[0]: (I[edges[k]:edges[k + 1]], Q[edges[k]:edges[k + 1]]) for k, r in enumerate(table)}
    _, _, is_e = tc.discriminator(*block["ref_g"], *block["ref_e"])
    P = {key: float(is_e(*v).mean()) for key, v in block.items()}
    b, h = P["ref_g"], P["ref_e"]
    t1_y = np.array([P[("t1", t)] for t in T1_DELAYS_US])
    t1 = tc.exp_fit(T1_DELAYS_US, t1_y, tc.binom_err(t1_y, T1_SHOTS), b, tc.binom_err(b, REF_SHOTS))
    T1 = t1["T"]
    t = np.array(DELAYS_US)
    S = {r: np.array([P[("f", tt, r)] for tt in DELAYS_US]) for r in READS}
    priors = dict(b=(b, float(tc.binom_err(b, REF_SHOTS))), h=(h, float(tc.binom_err(h, REF_SHOTS))), T1=(T1, t1["err"]))
    free = fit_decay(t, S, F_SHOTS, priors)
    casc = fit_decay(t, S, F_SHOTS, priors, fixed=dict(G=lambda d: 2 / d["T1"], beta=1.0))
    p = free["params"]; e = free["errors"]
    hf = p["hf"]
    pops = populations(S[0], S[1], S[3], p["b"], p["h"], hf)
    # G T1 and its error, with the G-T1 covariance from the fit
    iG, iT = free["free"].index("G"), free["free"].index("T1")
    C = np.array(free["cov"])
    gt = p["G"] * p["T1"]
    gt_err = float(gt * np.sqrt(C[iG, iG] / p["G"] ** 2 + C[iT, iT] / p["T1"] ** 2 + 2 * C[iG, iT] / (p["G"] * p["T1"])))
    report = dict(b=b, h=h, T1=dict(t1, delays_us=list(T1_DELAYS_US), e_like=t1_y.tolist()), delays_us=list(DELAYS_US),
                  S={str(r): S[r].tolist() for r in READS}, populations=dict(p_g=pops[0].tolist(), p_e=pops[1].tolist(), p_f=pops[2].tolist()),
                  free={k: v for k, v in free.items() if k != "cov"}, cascade={k: v for k, v in casc.items() if k != "cov"},
                  G_f_T1=float(gt), G_f_T1_err=gt_err, beta=p["beta"], beta_err=e.get("beta"), h_f=hf, h_f_err=e.get("hf"))

    plt = common.figure()
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
    tt = np.linspace(0, t[-1], 300)
    for k, (name, c) in enumerate((("$p_g$", "C0"), ("$p_e$", "C1"), ("$p_f$", "C2"))):
        ax[0].plot(t, pops[k], "o", color=c, label=name)
        ax[0].plot(tt, model([p[n] for n in NAMES], tt)[k], "-", color=c)
        ax[0].plot(tt, model([casc["params"][n] for n in NAMES], tt)[k], "--", color=c, lw=1)
    ax[0].set_xlabel("t after preparing f ($\\mu$s)"); ax[0].set_ylabel("population")
    ax[0].set_title(f"free: $\\Gamma_f T_1$={report['G_f_T1']:.2f}, $\\beta$={p['beta']:.2f}, $\\chi^2$ {free['chi2']:.0f}/{free['dof']}; "
                    f"cascade (dashed) $\\chi^2$ {casc['chi2']:.0f}/{casc['dof']}", fontsize=8)
    ax[0].legend(fontsize=7)
    ax[1].plot(T1_DELAYS_US, t1_y, "o")
    if T1 == T1:
        u = np.linspace(0, T1_DELAYS_US[-1], 200)
        ax[1].plot(u, t1["a"] * np.exp(-u / T1) + t1["b"], label=f"$T_1$ = {T1:.0f} $\\pm$ {t1['err']:.0f} $\\mu$s")
    ax[1].set_xlabel("delay ($\\mu$s)"); ax[1].set_ylabel("prepared e, reads excited"); ax[1].legend(fontsize=7)
    fig.tight_layout(); fig.savefig(out_dir / "fdecay.png", dpi=150); plt.close(fig)

    if h - b < 0.5:
        report.update(code="STOP_CONTROL", message="prepared g and e are not separated")
    elif p["pf0"] < 0.5:
        report.update(code="F_NOT_PREPARED", message=f"only {p['pf0']:.2f} of the population reached f: check the e-f pulse")
    else:
        report.update(code="MEASURED", message=f"G_f T1 = {report['G_f_T1']:.2f} +- {report['G_f_T1_err']:.2f} (cascade 2), "
                      f"beta = {p['beta']:.2f} +- {e.get('beta', 0):.2f} (cascade 1), h_f = {hf:.3f} vs h = {h:.3f}; "
                      f"chi2 free {free['chi2']:.0f}/{free['dof']}, cascade {casc['chi2']:.0f}/{casc['dof']}")
    return report


def _warm(data, report):
    fridge = common.fridge_temperatures(data)
    if fridge:
        report.setdefault("fridge", []).append(fridge)
        print("fridge: " + ", ".join(f"{k} {v:.3g} K" for k, v in fridge.items()))
        mxc = fridge.get("MCX_flange", fridge.get("MXC_flange"))
        if mxc is not None and mxc > common.MAX_MXC_K:
            report.update(code="FRIDGE_WARM", message=f"mixing chamber at {mxc:.3g} K: stopped")
            return True
    return False


def run_all(machine, qubit, runner, out_dir, anharm=None, a_pi=None):
    report = {}
    if anharm is None:
        data = runner(hg.spec_program(machine, qubit))
        np.savez(out_dir / "job1_spec.npz", **data)
        if _warm(data, report):
            return report
        line = hg.find_line(data["I"], data["Q"])
        report["spec"] = {k: v for k, v in line.items() if k != "distance"}
        if not line["found"]:
            report.update(code="NO_EF_LINE", message=f"no e-f line between {hg.ANHARM_MHZ[0]:.0f} and {hg.ANHARM_MHZ[-1]:.0f} MHz")
            return report
        anharm = line["anharm_mhz"]
    if a_pi is None:
        data = runner(hg.rabi_program(machine, qubit, anharm))
        np.savez(out_dir / "job2_rabi.npz", **data)
        if _warm(data, report):
            return report
        fits, _ = hg.fit_rabi(data["I"], data["Q"])
        best = max(fits, key=lambda g: g["contrast"])
        report["rabi"] = dict(fits=fits, best=best)
        anharm += best["offset_mhz"]
        a_pi = best["a_pi"]
    report.update(anharm_used_mhz=anharm, a_pi_used=a_pi)
    data = runner(decay_program(machine, qubit, anharm, a_pi))
    np.savez(out_dir / "job3_decay.npz", **data)
    if _warm(data, report):
        return report
    report.update(analyse_decay(data["I"], data["Q"], out_dir))
    return report


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--execute", action="store_true", help="submit to the machine and spend the shared token")
    ap.add_argument("--anharm-mhz", type=float, default=None, help="skip job 1 with this value")
    ap.add_argument("--a-pi", type=float, default=None, help="skip job 2 with this amplitude scale")
    ap.add_argument("--qubit", default=common.DEFAULT_QUBIT)
    args = ap.parse_args()
    before = common.fingerprint()
    machine, qubit = hg.load(args.qubit)
    from qm import generate_qua_script
    config = machine.generate_config()
    out = common.out_root(qubit.name) / "trace5_fdecay"
    out.mkdir(parents=True, exist_ok=True)
    import profiles
    g_anharm, g_api = profiles.ef_guess(qubit.name)
    guess = args.anharm_mhz or g_anharm
    for name, prog in (("spec", hg.spec_program(machine, qubit)), ("rabi", hg.rabi_program(machine, qubit, guess)),
                       ("decay", decay_program(machine, qubit, guess, args.a_pi or g_api))):
        (out / f"dry_run_{name}.py").write_text(generate_qua_script(prog, config))
    pulses = estimate(qubit)
    n_jobs = 3 - bool(args.anharm_mhz) - bool(args.a_pi)
    used = pulses[3 - n_jobs:]
    low, high = sum(used) + n_jobs * common.OVERHEAD_S[0], sum(used) * common.SLOPE_MAX + n_jobs * common.OVERHEAD_S[1]
    assert all(p * common.SLOPE_MAX + common.OVERHEAD_S[1] < common.limits(machine, JOB_TIMEOUT_S, TOKEN_CAP_S)[0]
               for p in used), used
    ledger = common.ledger_file(out, machine)
    print(f"\ntrace5_fdecay: {qubit.name}, XY LO {hg.XY_LO_HZ / 1e9:.1f} GHz in this job, IF {qubit.xy.intermediate_frequency / 1e6:.1f} MHz, "
          f"e-f IF {hg.ef_if(qubit, hg.ANHARM_MHZ[0]) / 1e6:.0f} to {hg.ef_if(qubit, hg.ANHARM_MHZ[-1]) / 1e6:.0f} MHz")
    print(f"TOKEN  {n_jobs} jobs, pulses {[round(p, 1) for p in used]} s, total {low:.1f}-{high:.1f} s, cap {TOKEN_CAP_S} s, "
          f"spent on this test {common.ledger_spent(common.read_ledger(ledger)):.1f} s")
    if args.execute:
        print(f"\nThis spends the shared token: about {low:.0f}-{high:.0f} s, never past {TOKEN_CAP_S} s on this test.")
        if input("Type RUN to submit: ").strip() != "RUN":
            print("Not submitted.")
            return
        run_dir = out / datetime.datetime.now().strftime("run_%Y%m%d_%H%M%S")
        run_dir.mkdir(parents=True)
        common.snapshot_state(run_dir)
        runner = common.cloud_runner(machine, config, ledger, *common.limits(machine, JOB_TIMEOUT_S, TOKEN_CAP_S))
        report = run_all(machine, qubit, runner, run_dir, args.anharm_mhz, args.a_pi)
        (run_dir / "report.json").write_text(json.dumps(report, indent=1, default=float))
        print(json.dumps({k: v for k, v in report.items() if not isinstance(v, (list, dict))}, indent=1, default=str))
        print(f"\n{report['code']}: {report['message']}")
    assert common.fingerprint() == before, "state or wiring changed"
    print("state.json and wiring.json unchanged")


if __name__ == "__main__":
    main()
