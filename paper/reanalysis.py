"""Reanalysis of the five runs of 2026-12-02 for the paper, after review. Offline; the runs are pinned in runs.json.

Writes out/analysis/paper_numbers.json and prints a summary.

    cd qolab-start && .venv/bin/python ../final_project_tests/paper/reanalysis.py
"""
import json, pathlib, sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "experiments"))
import common
import trace_common as tc
import trace1b_stark as jb
import transmon_levels as tl

RUNS = {k: common.OUT / v for k, v in json.loads((HERE / "runs.json").read_text()).items()}
report = lambda k: json.loads((RUNS[k] / "report.json").read_text())
raw = lambda k: np.load(RUNS[k] / "raw.npz", allow_pickle=True)
rng = np.random.default_rng(763)
OUT = {}

calib = report("calib")
used = calib["used"]
cg, ce, kap = used["center_g"], used["center_e"], used["kappa"]
two_chi, anharm = used["two_chi"], tc.ANHARM_MHZ["Q6"]


# ---------------- 1. ac-Stark calibration with one phase convention, plus systematics ----------------------------
def stark_ratios():
    d = raw("stark")
    I, Q = np.reshape(d["ref_I"], (jb.REF_SHOTS, 2)), np.reshape(d["ref_Q"], (jb.REF_SHOTS, 2))
    _, _, is_e = tc.discriminator(I[:, 0], Q[:, 0], I[:, 1], Q[:, 1])
    rot = np.exp(-2j * np.pi * np.array(jb.PHASES))
    out = {}
    for key in ("long", "short"):
        amps = jb.AMPS[key]
        I = np.reshape(d[f"{key}_I"], (jb.SHOTS, len(amps), len(jb.PHASES)))
        Q = np.reshape(d[f"{key}_Q"], (jb.SHOTS, len(amps), len(jb.PHASES)))
        pe = is_e(I, Q).mean(axis=0)
        c = (pe * rot).mean(axis=1)
        sig = np.sqrt(np.sum(tc.binom_err(pe, jb.SHOTS) ** 2, axis=1) / 2) / len(jb.PHASES)
        ratio = c / c[0]
        err = np.sqrt(sig ** 2 + (np.abs(ratio) * sig[0]) ** 2) / abs(c[0])
        out[key] = (np.array(amps), ratio, err)
    return out


LENGTH = {"long": calib["readout_length_ns"] * 1e-3, "short": jb.SHORT_NS * 1e-3}
RING = tc.RING_DOWN_NS * 1e-3
ratios = stark_ratios()


def stark_fit(sign, cg_, ce_, kap_):
    fits = {k: tc.fit_stark(a[1:], r[1:], e[1:], cg_, ce_, kap_, LENGTH[k], RING, sign=sign) for k, (a, r, e) in ratios.items()}
    logn = np.array([np.log(fits[k]["n_g_x1"]) for k in fits])
    w = np.array([1 / fits[k]["n_g_x1_rel_err"] ** 2 for k in fits])
    return fits, float(np.exp(np.sum(w * logn) / np.sum(w))), float(1 / np.sqrt(np.sum(w)))


best = None
for sign in (1, -1):
    fits, n1, rel = stark_fit(sign, cg, ce, kap)
    total = sum(f["chi2"] for f in fits.values())
    if best is None or total < best[0]:
        best = (total, sign, fits, n1, rel)
_, SIGN, fits, n1, n1_stat = best
# systematics: kappa and both resonances drawn from their fit uncertainties
samples = []
for _ in range(60):
    k_ = rng.normal(kap, used["kappa_err"])
    g_ = rng.normal(cg, calib["spectroscopy"]["g"]["center_err"])
    e_ = rng.normal(ce, calib["spectroscopy"]["e"]["center_err"])
    samples.append(stark_fit(SIGN, g_, e_, k_)[1])
n1_sys = float(np.std(np.log(samples)))
n1_rel = float(np.hypot(n1_stat, n1_sys))
eps1 = float(np.sqrt(n1 / tc.steady_photons(1.0, cg, kap)))
z = 1 / ((1j * 2 * np.pi * cg + np.pi * kap) * (-1j * 2 * np.pi * ce + np.pi * kap))
OUT["stark"] = dict(sign=SIGN, n_g_x1=n1, rel_stat=n1_stat, rel_sys=n1_sys, rel_total=n1_rel, eps1=eps1,
                    per_length={k: dict(n_g_x1=f["n_g_x1"], rel=f["n_g_x1_rel_err"], n_e_x1=f["n_e_x1"], chi2=f["chi2"], dof=f["dof"],
                                        amps=ratios[k][0].tolist(), visibility=np.abs(ratios[k][1]).tolist(), err=ratios[k][2].tolist(),
                                        model=f["model"])
                                for k, f in fits.items()},
                    re_over_im_at_readout=float(z.real / abs(z.imag)), n_e_x1=float(tc.steady_photons(eps1, ce, kap)))

# ---------------- 2. thresholds: criterion, error floor, Kerr pull, margin ------------------------------------------
thr = report("thresholds")
offsets, amps = np.array(thr["offsets"]), np.array(thr["amps"])
P = np.array(thr["e_like"]) + thr["baseline"]                     # excited-like fraction per (offset, amplitude)
N_SHOTS = 200
kerr_formula = two_chi ** 2 / (4 * anharm)                        # MHz per photon, lowest order (black box, Nigg et al.)
# full transmon (charge basis): levels, g, n_crit; resonator pull from the joint RWA diagonalisation
TL = tl.solve(calib["f_q_mhz"], anharm, calib["f_r_mhz"] + cg, two_chi)
_n_grid = np.unique(np.concatenate([np.linspace(0, 1500, 31), [1.0]])).astype(int)
PULL = tl.pull_curve(TL["ej"], TL["ec"], TL["w_r_bare"], two_chi, _n_grid)
K_CR, G_CR = tl.kerr_with_counter_rotating(TL["ej"], TL["ec"], TL["w_r_bare"], two_chi)
kerr = PULL["K"]                                                  # MHz per photon at small n, same model as the curve
exact_pull = lambda n: float(np.interp(n, PULL["n"], PULL["pull_median"]))


def thresholds(level):
    pts = []
    for j, x in enumerate(offsets):
        a_th = tc.crossing(amps, P[j] - thr["baseline"], level)
        if a_th is None:
            continue
        boot = [tc.crossing(amps, rng.binomial(N_SHOTS, P[j]) / N_SHOTS - thr["baseline"], level) for _ in range(300)]
        boot = [20 * np.log10(b) for b in boot if b is not None]
        pts.append((x, 20 * np.log10(a_th), float(np.std(boot))))
    return pts


OUT["thresholds"] = {}
for level in (0.1, 0.25, 0.5):
    pts = thresholds(level)
    xs, ys, es = (np.array(v) for v in zip(*pts))
    entry = dict(n_points=len(pts), points=[list(map(float, p)) for p in pts])
    for floor in (0.0, 0.3):
        f = tc.fit_thresholds(xs, ys, es, kap, floor_db=floor)
        ff = tc.fit_thresholds(xs, ys, es, kap, free_kappa=True, floor_db=floor)
        n_th = float(tc.steady_photons(eps1 * 10 ** (f["y0_db"] / 20), 0.0, kap))
        entry[f"floor_{floor}"] = dict(fixed=f, free=ff, n_th_fixed=n_th,
                                       n_th_free=float(tc.steady_photons(eps1 * 10 ** (ff["y0_db"] / 20), 0.0, ff["kappa"])),
                                       shift_from_g=f["center"] - cg, shift_err=float(np.hypot(f["center_err"], calib["spectroscopy"]["g"]["center_err"])),
                                       kerr_shift=kerr * n_th, exact_shift=exact_pull(n_th))
    OUT["thresholds"][str(level)] = entry
main = OUT["thresholds"]["0.25"]["floor_0.3"]
fixed = main["fixed"]
# margin at the readout frequency (offset 0): model, and interpolation between the two neighbouring measured offsets
model_db = fixed["y0_db"] + float(tc.lorentz_db(0.0, fixed["center"], kap))
pts = OUT["thresholds"]["0.25"]["points"]
xs = np.array([p[0] for p in pts]); ys = np.array([p[1] for p in pts])
k = int(np.searchsorted(xs, 0.0))
interp_db = float(np.interp(0.0, xs[k - 1:k + 1], ys[k - 1:k + 1]))
OUT["margin_db"] = dict(model=model_db, interpolated=interp_db, neighbours=[float(xs[k - 1]), float(xs[k])])
OUT["margin_db_by_criterion"] = {}
for lv, e in OUT["thresholds"].items():                            # same two estimates for the 0.1 and 0.5 criteria
    f_ = e["floor_0.3"]["fixed"]
    px = np.array([p[0] for p in e["points"]]); py = np.array([p[1] for p in e["points"]])
    k_ = int(np.searchsorted(px, 0.0))
    OUT["margin_db_by_criterion"][lv] = dict(model=f_["y0_db"] + float(tc.lorentz_db(0.0, f_["center"], kap)),
                                             interpolated=float(np.interp(0.0, px[k_ - 1:k_ + 1], py[k_ - 1:k_ + 1])))
OUT["readout_minus_fg_mhz"] = -cg                                 # the readout drives this far from the |g> resonance
OUT["n_at_readout"] = dict(low_power=n1, on_shifted_resonance=float(tc.steady_photons(eps1, 0.0 - fixed["center"], kap)))
OUT["kerr_mhz_per_photon"] = kerr
OUT["kerr_formula_mhz_per_photon"] = kerr_formula
OUT["kerr_counter_rotating_mhz_per_photon"] = K_CR
OUT["pull_curve"] = PULL
OUT["kappa_job4_reference"] = report("rivals")["ref_g"]["kappa"]
OUT["n_crit_ladder"], OUT["g_mhz_ladder"] = calib["n_crit"], calib["g_mhz"]   # chi = g^2 alpha / (delta (delta + alpha))
OUT["transmon"] = TL
OUT["n_crit"], OUT["g_mhz"] = TL["n_crit"], TL["g"]

# ---------------- 3. residual: fits on the raw fractions S0, S1; return time --------------------------------------
res = report("residual")
t = np.array(res["delays_us"]); b, h = res["b"], res["h"]; T1, T1e = res["T1"]["T"], res["T1"]["err"]
NS = 150


REF_N = 450                                                        # 300 + 150 shots for each of the g and e references


def fit_S(S0, S1):
    """Cascade and pi-immune level fitted to S0, S1 with binomial errors; b, h (and T1 for the cascade) are fitted within
    their own errors, so the reference uncertainty reaches every point."""
    from scipy.optimize import least_squares
    e0, e1 = tc.binom_err(S0, NS), tc.binom_err(S1, NS)
    y = np.concatenate((S0, S1)); s = np.concatenate((e0, e1))
    pri = dict(b=(b, float(tc.binom_err(b, REF_N))), h=(h, float(tc.binom_err(h, REF_N))), T1=(T1, T1e))

    def reads(pg, pe, bb, hh):
        return np.concatenate((bb * pg + hh * (1 - pg), hh * (1 - pe) + bb * pe))
    out = {}
    rows = []
    for j in range(1, 13):
        def res(p):
            R0, bb, hh, T = p
            P = tc.cascade_populations(t, j, T)
            pg, pe = 1 - R0 * (1 - P[0]), R0 * P[1]
            prior = [(bb - pri["b"][0]) / pri["b"][1], (hh - pri["h"][0]) / pri["h"][1], (T - pri["T1"][0]) / pri["T1"][1]]
            return np.concatenate(((reads(pg, pe, bb, hh) - y) / s, prior))
        r = least_squares(res, [0.8, b, h, T1], bounds=([0, 0, 0.3, 0.3 * T1], [1.2, 0.5, 1, 3 * T1]))
        rows.append(dict(j=j, R0=float(r.x[0]), b=float(r.x[1]), h=float(r.x[2]), T1=float(r.x[3]), chi2=float(2 * r.cost)))
    out["cascade"] = min(rows, key=lambda r: r["chi2"]); out["cascade"]["dof"] = 2 * len(t) + 3 - 4
    best = None
    for tau0 in (30, 100, 300):
        def res(p):
            R0, tau, bb, hh = p
            pg, pe = 1 - R0 * np.exp(-t / tau), np.zeros_like(t)
            prior = [(bb - pri["b"][0]) / pri["b"][1], (hh - pri["h"][0]) / pri["h"][1]]
            return np.concatenate(((reads(pg, pe, bb, hh) - y) / s, prior))
        r = least_squares(res, [0.8, tau0, b, h], bounds=([0, 3, 0, 0.3], [1.2, 5000, 0.5, 1]))
        if best is None or r.cost < best.cost:
            best = r
    out["dark"] = dict(R0=float(best.x[0]), tau_us=float(best.x[1]), b=float(best.x[2]), h=float(best.x[3]), chi2=float(2 * best.cost),
                       dof=2 * len(t) + 2 - 4)
    return out


def return_time(S0):
    x = (np.asarray(S0) - b) / (h - b)                                 # 1 - p_g
    area = x[0] * t[0] + np.trapezoid(x, t)                            # flat before the first delay
    return float(area / x[0])


OUT["residual"] = dict(T1=T1, T1_err=T1e, per_amp={})
for a, e in res["per_amp"].items():
    S0, S1 = np.array(e["S0"]), np.array(e["S1"])
    tr = return_time(S0)
    boot = []
    for _ in range(500):
        b_ = rng.normal(b, tc.binom_err(b, REF_N)); h_ = rng.normal(h, tc.binom_err(h, REF_N))
        x = (rng.binomial(NS, np.clip(S0, 0, 1)) / NS - b_) / (h_ - b_)
        boot.append(float((x[0] * t[0] + np.trapezoid(x, t)) / x[0]))
    f = fit_S(S0, S1)
    OUT["residual"]["per_amp"][a] = dict(return_time_us=tr, return_time_err=float(np.std(boot)), return_over_T1=tr / T1,
                                         return_over_T1_err=float(np.hypot(np.std(boot) / T1, tr * T1e / T1 ** 2)),
                                         p_e_max=float(np.max(e["p_e"])), p_e_max_at=float(t[int(np.argmax(e["p_e"]))]),
                                         initial=float(e["p_h"][0] + e["p_e"][0]), fits_S=f)
OUT["harmonic"] = {j: float(sum(1 / k for k in range(1, j + 1))) for j in range(1, 7)}

# ---------------- 4. spectroscopy against the residual and the computed level pulls ---------------------------------
riv = report("rivals")
top = res["per_amp"][str(res["amps"][-1])]
p_h, p_e = np.array(top["p_h"]), np.array(top["p_e"])
eh, ee = np.array(top["err_h"]), np.array(top["err_e"])
g_mhz, delta = calib["g_mhz"], calib["f_q_mhz"] - (calib["f_r_mhz"] + cg)


def chi_j(j):                                                     # chi_{j,j+1} = g^2 (j+1) / (w_{j,j+1} - w_r), w_{j,j+1} ~ w_q + j alpha
    return g_mhz ** 2 * (j + 1) / (delta + j * anharm)


f_level = [(-chi_j(0) if k == 0 else chi_j(k - 1) - chi_j(k)) for k in range(7)]
pulls = {k: float(f_level[k] - f_level[0]) for k in range(1, 7)}
pulls["bare"] = float(-f_level[0])
OUT["level_pulls_ladder_mhz"] = pulls
OUT["level_pulls_mhz"] = {str(k): dict(min=TL["pull_min"][k], max=TL["pull_max"][k], median=TL["pull_median"][k]) for k in range(1, 4)}
OUT["level_pulls_mhz"]["bare"] = dict(min=TL["bare_min"], max=TL["bare_max"], median=0.5 * (TL["bare_min"] + TL["bare_max"]))
OUT["spectroscopy"] = {}
for name, e in riv["after"].items():
    tt = e["delay_us"]
    sc = float(np.sqrt(max(e["mixture"]["chi2"] / e["mixture"]["dof"], 1.0)))
    OUT["spectroscopy"][name] = dict(delay_us=tt, p_x=e["mixture"]["p_x"], p_x_err=sc * e["mixture"]["p_x_err"], p_e=e["mixture"]["p_e"],
                                     p_e_err=sc * e["mixture"]["p_e_err"], error_scale=sc, f_x_minus_fg=e["mixture"]["f_x"] - riv["ref_g"]["center"],
                                     f_x_err=sc * e["mixture"]["f_x_err"],
                                     residual_p_above_e=float(np.interp(tt, t, p_h)), residual_p_above_e_err=float(np.interp(tt, t, eh)),
                                     residual_p_e=float(np.interp(tt, t, p_e)), residual_p_e_err=float(np.interp(tt, t, ee)),
                                     chi2_mixture=e["mixture"]["chi2"], chi2_single=e["shifted"]["chi2"], chi2_unchanged=e["chi2_unchanged"],
                                     dof=e["mixture"]["dof"])

# ---------------- 4a. what a cascade would do from the 100 us state, if the dip there were levels 2 and 3 -------------
def cascade_pe_peak(pe0, p2, p3, T1_us, tmax=400.0, dt=0.1):
    P = np.array([0.0, pe0, p2, p3])
    peak = (pe0, 0.0)
    for s in np.arange(dt, tmax, dt):
        d = np.zeros(4)
        for k in (1, 2, 3):
            d[k] -= k * P[k] / T1_us; d[k - 1] += k * P[k] / T1_us
        P = P + d * dt
        if P[1] > peak[0]:
            peak = (float(P[1]), float(s))
    return peak


s100 = OUT["spectroscopy"]["after_100"]
L2, L3 = OUT["level_pulls_mhz"]["2"]["median"], OUT["level_pulls_mhz"]["3"]["median"]
k100 = int(np.searchsorted(t, 100))
pe100, ph100 = float(p_e[k100]), float(p_h[k100])
rows = []
for fx in (s100["f_x_minus_fg"] - s100["f_x_err"], s100["f_x_minus_fg"], s100["f_x_minus_fg"] + s100["f_x_err"], L3):
    x = float(np.clip((fx - L3) / (L2 - L3), 0, 1))                 # share in level 2 if the dip is the weighted mean
    pk, at = cascade_pe_peak(pe100, ph100 * x, ph100 * (1 - x), T1)
    rows.append(dict(f_x=float(fx), share_level2=x, p_e_peak=pk, after_us=at))
OUT["cascade_from_100us"] = dict(p_e_100=pe100, p_above_e_100=ph100, T1_us=T1, rows=rows,
                                 measured_p_e_later=[float(v) for v in p_e[k100:]], measured_p_above_e_later=[float(v) for v in p_h[k100:]],
                                 t_later=[float(v) for v in t[k100:]])

# ---------------- 4b. prepared |f> decay, and the bias it implies for Eq. (7) ---------------------------------------
fd = report("fdecay")
pf_ = fd["free"]["params"]
scf = float(np.sqrt(max(fd["free"]["chi2"] / fd["free"]["dof"], 1.0)))
ef_ = {k: scf * v for k, v in fd["free"]["errors"].items()}
delta_h = pf_["hf"] - pf_["h"]
a_top = str(res["amps"][-1])
p_above_100 = float(np.interp(100, t, res["per_amp"][a_top]["p_h"]))
OUT["fdecay"] = dict(anharm_mhz=fd["anharm_used_mhz"], a_pi=fd["a_pi_used"], pf0=pf_["pf0"], pf0_err=ef_.get("pf0"), G_f_T1=fd["G_f_T1"],
                     G_f_T1_err=scf * fd["G_f_T1_err"], beta=fd["beta"], beta_err=scf * fd["beta_err"], error_scale=scf, h_f=pf_["hf"], h_f_err=ef_.get("hf"), h_fit=pf_["h"],
                     T1=pf_["T1"], T1_err=ef_.get("T1"), chi2_free=fd["free"]["chi2"], dof_free=fd["free"]["dof"], chi2_cascade=fd["cascade"]["chi2"],
                     dof_cascade=fd["cascade"]["dof"], p_e_max=float(max(fd["populations"]["p_e"])),
                     p_e_bias_at_100us=float(-delta_h * p_above_100 / (h - b)), p_above_e_at_100us=p_above_100)

# ---------------- 5. SNR with robust widths ------------------------------------------------------------------------
d = raw("calib")
samps = calib["snr_vs_power"]["amps"]
I = np.reshape(d["snr_I"], (-1, len(samps), 2)); Q = np.reshape(d["snr_Q"], (-1, len(samps), 2))
mad = lambda v: 1.4826 * np.median(np.abs(v - np.median(v)))
snr_rows = []
for k, a in enumerate(samps):
    zg, ze = I[:, k, 0] + 1j * Q[:, k, 0], I[:, k, 1] + 1j * Q[:, k, 1]
    u = (ze.mean() - zg.mean()); u /= abs(u)
    xg, xe = (zg * np.conj(u)).real, (ze * np.conj(u)).real
    sep = abs(np.median(xe) - np.median(xg))
    snr_rows.append(dict(a=a, separation=float(sep), width=float(0.5 * (mad(xg) + mad(xe))), snr_robust=float(sep / (0.5 * (mad(xg) + mad(xe))))))
OUT["snr_robust"] = snr_rows
OUT["fidelity"] = dict(zip(map(str, samps), calib["snr_vs_power"]["fidelity"]))

# ---------------- extended cascades at the power limit (H2; the fits of trace6_review) ----------------------------------
import trace3_residual as j3
import trace6_review as j6
assert (j3.N_SHOTS, j3.REF_SHOTS) == (j6.RES_SHOTS, j6.REF_SHOTS), "trace6 fits assume the shot counts of trace3"
ext = {}
for t1_err, tag in ((res["T1"]["err"], "T1_within_error"), (0.5, "T1_fixed")):
    ext[tag] = {kind: j6.fit_extended(res["delays_us"], np.array(top["S0"]), np.array(top["S1"]), res["b"], res["h"],
                                      res["T1"]["T"], t1_err, kind) for kind in ("ladder",) + j6.KINDS}
OUT["extended_cascade"] = ext

(common.OUT / "analysis").mkdir(exist_ok=True)
(common.OUT / "analysis" / "paper_numbers.json").write_text(json.dumps(OUT, indent=1, default=float))

# ---------------- summary ---------------------------------------------------------------------------------------------
for tag, fits in OUT["extended_cascade"].items():
    print(f"extended cascades at a={res['amps'][-1]} ({tag}):",
          {k: (f["j"], round(f["x"], 2), round(f["x_err"], 2), round(f["T1"]), round(f["chi2"], 1)) for k, f in fits.items()})
s = OUT["stark"]
print(f"Stark (sign {s['sign']:+d} for both): n_g(x1) = {s['n_g_x1']:.0f} +- {100 * s['rel_stat']:.0f}% stat +- {100 * s['rel_sys']:.0f}% sys "
      f"= {100 * s['rel_total']:.0f}%; per length " + ", ".join(f"{k} {v['n_g_x1']:.0f} (chi2 {v['chi2']:.1f}/{v['dof']})" for k, v in s["per_length"].items())
      + f"; n_e {s['n_e_x1']:.0f}; Re/Im at readout {s['re_over_im_at_readout']:.2f}")
for lv, e in OUT["thresholds"].items():
    a0, a3 = e["floor_0.0"], e["floor_0.3"]
    print(f"criterion {lv}: {e['n_points']} offsets; no floor chi2 fixed {a0['fixed']['chi2']:.0f}/{a0['fixed']['dof']} free {a0['free']['chi2']:.0f}/{a0['free']['dof']} "
          f"flat {a0['fixed']['chi2_flat']:.0f}/{a0['fixed']['dof_flat']}; floor 0.3: {a3['fixed']['chi2']:.1f}/{a3['fixed']['dof']}, {a3['free']['chi2']:.1f}/{a3['free']['dof']}, "
          f"flat {a3['fixed']['chi2_flat']:.0f}; shift {a3['shift_from_g']:+.3f}+-{a3['shift_err']:.3f} MHz vs Kerr {a3['kerr_shift']:+.3f}; "
          f"exact {a3['exact_shift']:+.3f}; n_th {a3['n_th_fixed']:.0f} (free {a3['n_th_free']:.0f})")
m = OUT["margin_db"]
print(f"margin at readout: model {m['model']:.1f} dB, interpolated {m['interpolated']:.1f} dB; n at x1: {OUT['n_at_readout']['low_power']:.0f} (low power), "
      f"{OUT['n_at_readout']['on_shifted_resonance']:.0f} (shifted); Kerr {1e3 * kerr:.3f} kHz/photon (with counter-rotating {1e3 * K_CR:.3f}, formula {1e3 * kerr_formula:.3f}; g_rwa {PULL['g_rwa']:.1f}); kappa job4 {OUT['kappa_job4_reference']:.3f}")
for a, e in OUT["residual"]["per_amp"].items():
    c, dk = e["fits_S"]["cascade"], e["fits_S"]["dark"]
    print(f"a={a}: return time {e['return_time_us']:.0f}+-{e['return_time_err']:.0f} us = {e['return_over_T1']:.2f}+-{e['return_over_T1_err']:.2f} T1; "
          f"p_e max {e['p_e_max']:.2f} at {e['p_e_max_at']:.0f} us; S-fit cascade j={c['j']} chi2 {c['chi2']:.0f}/{c['dof']}, "
          f"pi-immune tau {dk['tau_us']:.0f} chi2 {dk['chi2']:.0f}/{dk['dof']}")
print("harmonic H_j:", {j: round(v, 2) for j, v in OUT["harmonic"].items()})
print("level pulls, ladder formula (MHz from f_g):", {k: round(v, 2) for k, v in pulls.items()})
print(f"full transmon: E_J/E_C {TL['ej_over_ec']:.1f}, g {TL['g']:.1f} MHz (ladder {OUT['g_mhz_ladder']:.1f}), n_crit {TL['n_crit']:.0f} "
      f"(ladder {OUT['n_crit_ladder']:.0f}, 1-2 {TL['n_crit_12']:.0f}); pulls", {k: (round(v['min'], 2), round(v['max'], 2)) for k, v in OUT['level_pulls_mhz'].items()},
      "charge dispersion", [round(x, 2) for x in TL["charge_dispersion_mhz"]])
print("margin by criterion (dB):", {k: (round(v["model"], 1), round(v["interpolated"], 1)) for k, v in OUT["margin_db_by_criterion"].items()},
      f"readout - f_g {OUT['readout_minus_fg_mhz']:+.3f} MHz")
for n, e in OUT["spectroscopy"].items():
    print(f"{n}: f_x-f_g {e['f_x_minus_fg']:+.2f}+-{e['f_x_err']:.2f}; p_x {e['p_x']:.2f}+-{e['p_x_err']:.2f} vs p_>e {e['residual_p_above_e']:.2f}+-{e['residual_p_above_e_err']:.2f}; "
          f"p_e {e['p_e']:.2f}+-{e['p_e_err']:.2f} vs {e['residual_p_e']:.2f}+-{e['residual_p_e_err']:.2f}; chi2 mix {e['chi2_mixture']:.0f} single {e['chi2_single']:.0f}")
c = OUT["cascade_from_100us"]
print("cascade from 100 us:", [(round(r["f_x"], 2), round(r["share_level2"], 2), round(r["p_e_peak"], 2), round(r["after_us"])) for r in c["rows"]],
      "measured p_e", [round(v, 2) for v in c["measured_p_e_later"]], "p_>e", [round(v, 2) for v in c["measured_p_above_e_later"]])
f = OUT["fdecay"]
print(f"f decay: anharm {f['anharm_mhz']:.1f} MHz, pf0 {f['pf0']:.3f}, G_f T1 {f['G_f_T1']:.2f}+-{f['G_f_T1_err']:.2f}, beta {f['beta']:.2f}+-{f['beta_err']:.2f}, "
      f"h_f {f['h_f']:.3f}+-{f['h_f_err']:.3f} vs h {f['h_fit']:.3f}; chi2 {f['chi2_free']:.0f}/{f['dof_free']} vs cascade {f['chi2_cascade']:.0f}/{f['dof_cascade']}; "
      f"T1 {f['T1']:.0f}; p_e bias at 100 us (a=6.8) {f['p_e_bias_at_100us']:+.3f}")
print("robust SNR:", [(r["a"], round(r["snr_robust"], 1)) for r in snr_rows])
