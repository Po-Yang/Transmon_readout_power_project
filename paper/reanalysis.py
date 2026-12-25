"""Reanalysis of the five runs of 2026-12-02 for the paper, after review. Offline; the runs are pinned in runs.json.

Writes out/analysis/paper_numbers.json and prints a summary.

    cd qolab-start && .venv/bin/python ../final_project_tests/paper/reanalysis.py
"""
import json, pathlib, sys, tempfile
import numpy as np
from scipy.linalg import expm
from scipy.optimize import least_squares, minimize, nnls

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "experiments"))
import common
import trace_common as tc
import trace1_calib as j1
import trace1b_stark as jb
import trace2_thresholds as j2
import trace3_residual as j3
import trace4_rivals as j4
import trace5_fdecay as j5
import trace6_review as j6
import transmon_levels as tl

RUNS = {k: common.OUT / v for k, v in json.loads((HERE / "runs.json").read_text()).items()}
report = lambda k: json.loads((RUNS[k] / "report.json").read_text())
raw = lambda k: np.load(RUNS[k] / "raw.npz", allow_pickle=True)
rng = np.random.default_rng(763)
OUT = {}

calib = report("calib")
anharm = tc.ANHARM_MHZ["Q6"]


# ---------------- 1. calibration: the spectroscopy and both ac-Stark drives, fitted together --------------------------
# Shared parameters: the line (gain, delay, depth, asymmetry), kappa, both resonances, and the drive rate eps1 at a = 1.
# Every pulse starts with an empty resonator and is too short for the steady state, so the model follows the field in time.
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


LENGTH = {"long": tc.STRONG_US, "short": jb.SHORT_NS * 1e-3}
RING = tc.RING_DOWN_NS * 1e-3
ratios = stark_ratios()
f_spec = np.array(j1.SPEC_OFFSETS_MHZ)
z_spec = np.reshape(raw("calib")["spec_I"], (len(f_spec), 2)) + 1j * np.reshape(raw("calib")["spec_Q"], (len(f_spec), 2))


def stark_model(key, sign, cg_, ce_, kap_, eps_):
    """Coherence ratios at the nonzero amplitudes; phase and dephasing are proportional to the drive power."""
    th, D = tc.stark_phase_and_dephasing(1.0, cg_, ce_, kap_, LENGTH[key], RING)
    power = (eps_ * ratios[key][0][1:]) ** 2
    return np.exp(power * (sign * 1j * th - D))


def stark_residual(sign, cg_, ce_, kap_, eps_, keys=("long", "short")):
    r = np.concatenate([(stark_model(k, sign, cg_, ce_, kap_, eps_) - ratios[k][1][1:]) / ratios[k][2][1:] for k in keys])
    return np.concatenate((r.real, r.imag))


def calibrate(pulse_us):
    """Joint fit with a probe line of this pulse length (None: steady state). The noise of the spectra is their scatter around
    separate fits. Returns the best fit over the sign of the Stark phase."""
    alone = [tc.fit_notch(f_spec, z_spec[:, s], pulse_us) for s in (0, 1)]
    noise = np.sqrt(sum(a["cost"] * np.max(np.abs(z_spec[:, s])) ** 2 for s, a in enumerate(alone)) * 2 / (4 * len(f_spec) - 14))
    scale = np.max(np.abs(z_spec))

    def spectra(p):
        m = np.stack([tc.notch(f_spec, (p[0] + 1j * p[1]) * scale, *p[2:5], c, p[7], pulse_us) for c in p[5:7]], axis=1)
        r = ((m - z_spec) / noise).ravel()
        return np.concatenate((r.real, r.imag))
    a = alone[0]
    p0 = [a["C"][0] / scale, a["C"][1] / scale, a["tau_us"], a["depth"], a["phi"], a["center"], alone[1]["center"], a["kappa"]]
    best = None
    for sign in (1, -1):
        for eps0 in (15.0, 30.0, 45.0):
            fit = least_squares(lambda p: np.concatenate((spectra(p), stark_residual(sign, *p[5:9]))), p0 + [eps0],
                                x_scale=[0.1, 0.1, 0.02, 0.1, 0.1, 0.05, 0.05, 0.1, 5.0])
            if best is None or fit.cost < best[0].cost:
                best = (fit, sign)
    fit, sign = best
    chi2_spec = float(np.sum(spectra(fit.x) ** 2))
    return dict(p=fit.x, cov=np.linalg.inv(fit.jac.T @ fit.jac), sign=sign, chi2_spec=chi2_spec, dof_spec=4 * len(f_spec) - 8,
                chi2_stark=float(2 * fit.cost - chi2_spec), dof_stark=2 * sum(len(ratios[k][0]) - 1 for k in ratios) - 1, alone=alone)


CAL = calibrate(tc.STRONG_US)
cg, ce, kap, eps1 = (float(v) for v in CAL["p"][5:9])
sg, se, sk, seps = (float(v) for v in np.sqrt(np.diag(CAL["cov"]))[5:9])
two_chi = ce - cg
draws = rng.multivariate_normal(CAL["p"][5:9], CAL["cov"][5:9, 5:9], 2000)
photons_g = lambda c, k, e: tc.photons(e, c, k, tc.STRONG_US)     # |g>, readout frequency, a = 1, 2 us pulse
n1 = float(photons_g(cg, kap, eps1))
n1_rel = float(np.std([np.log(photons_g(c, k, e)) for c, _, k, e in draws]))
steady = calibrate(None)                                         # what the steady-state line would give, for comparison
per_length = {}
for key, (a_, r_, e_) in ratios.items():                         # each drive alone, with the line of the joint fit
    alone_ = least_squares(lambda q: stark_residual(CAL["sign"], cg, ce, kap, q[0], (key,)), [eps1])
    e1 = float(alone_.x[0]); rel = float(2 / np.sqrt((alone_.jac.T @ alone_.jac)[0, 0]) / e1)
    per_length[key] = dict(n_g_x1=float(photons_g(cg, kap, e1)), rel=rel, chi2=float(2 * alone_.cost), dof=2 * len(a_) - 3,
                           amps=a_.tolist(), visibility=np.abs(r_).tolist(), err=e_.tolist(),
                           model=[[float(x.real), float(x.imag)] for x in stark_model(key, CAL["sign"], cg, ce, kap, eps1)])
OUT["calibration"] = dict(
    kappa_mhz=kap, kappa_err=sk, center_g_mhz=cg, center_g_err=sg, center_e_mhz=ce, center_e_err=se, two_chi_mhz=two_chi,
    two_chi_err=float(np.std(draws[:, 1] - draws[:, 0])), eps1=eps1, eps1_err=seps, n_g_x1=n1, n_g_x1_rel=n1_rel,
    n_e_x1_largest=float(tc.photons(eps1, ce, kap, tc.STRONG_US)), n_e_x1_at_end=float(tc.photons(eps1, ce, kap, tc.STRONG_US, at_end=True)),
    **{k: CAL[k] for k in ("sign", "chi2_spec", "dof_spec", "chi2_stark", "dof_stark")},
    spectroscopy_alone={s: {k: CAL["alone"][i][k] for k in ("center", "center_err", "kappa", "kappa_err")} for i, s in enumerate("ge")},
    steady_state_line=dict(kappa_mhz=float(steady["p"][7]), **{k: steady[k] for k in ("chi2_spec", "chi2_stark")}))
OUT["stark"] = dict(sign=CAL["sign"], eps1=eps1, per_length=per_length)

# ---------------- 2. thresholds: criterion, error floor, pull of the resonator, margin -------------------------------
thr = report("thresholds")
offsets, amps = np.array(thr["offsets"]), np.array(thr["amps"])
P = np.array(thr["e_like"]) + thr["baseline"]                     # excited-like fraction per (offset, amplitude)
N_SHOTS = 200
kerr_formula = two_chi ** 2 / (4 * anharm)                        # MHz per photon, lowest order (black box, Nigg et al.)
# full transmon (charge basis): levels, g, n_crit; resonator pull from the joint RWA diagonalisation
TL = tl.solve(calib["f_q_mhz"], anharm, calib["f_r_mhz"] + cg, two_chi)
_n_grid = np.unique(np.concatenate([np.linspace(0, 2600, 53), [1.0]])).astype(int)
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


def n_at_threshold(f, k=None):
    """Photons at the fitted threshold on the shifted resonance (linear response, largest number during the pulse)."""
    return float(tc.photons(eps1 * 10 ** (f["y0_db"] / 20), 0.0, k or kap, tc.STRONG_US))


OUT["thresholds"] = {}
for level in (0.1, 0.25, 0.5):
    pts = thresholds(level)
    xs, ys, es = (np.array(v) for v in zip(*pts))
    entry = dict(n_points=len(pts), points=[list(map(float, p)) for p in pts])
    for floor in (0.0, 0.3):
        f = tc.fit_thresholds(xs, ys, es, kap, tc.STRONG_US, floor_db=floor)
        ff = tc.fit_thresholds(xs, ys, es, kap, tc.STRONG_US, free_kappa=True, floor_db=floor)
        n_th = n_at_threshold(f)
        entry[f"floor_{floor}"] = dict(fixed=f, free=ff, n_th_fixed=n_th, n_th_free=n_at_threshold(ff, ff["kappa"]),
                                       shift_from_g=f["center"] - cg, shift_err=float(np.hypot(f["center_err"], sg)),
                                       kerr_shift=kerr * n_th, exact_shift=exact_pull(n_th))
    c0 = entry["floor_0.3"]["fixed"]["center"]
    per_offset = tc.photons(eps1 * 10 ** (ys / 20), xs - c0, kap, tc.STRONG_US)
    entry["n_th_per_offset"] = per_offset.tolist()
    entry["n_th_spread"] = float(np.std(np.log(per_offset)))
    # the same fit with the steady-state photon number, and with the number left at the end of the pulse
    entry["other_photon_numbers"] = dict(steady_state=tc.fit_thresholds(xs, ys, es, kap, 100.0, at_end=True),
                                         end_of_pulse=tc.fit_thresholds(xs, ys, es, kap, tc.STRONG_US, at_end=True))
    # margin at the readout frequency (offset 0): model, and interpolation between the two neighbouring measured offsets
    k = int(np.searchsorted(xs, 0.0))
    entry["margin_db"] = dict(model=entry["floor_0.3"]["fixed"]["y0_db"] + float(tc.drive_db(0.0, c0, kap, tc.STRONG_US)),
                              interpolated=float(np.interp(0.0, xs[k - 1:k + 1], ys[k - 1:k + 1])), neighbours=[float(xs[k - 1]), float(xs[k])])
    OUT["thresholds"][str(level)] = entry
OUT["readout_minus_fg_mhz"] = -cg                                 # the readout drives this far from the |g> resonance
OUT["n_at_readout"] = dict(low_power=n1, on_shifted_resonance=float(photons_g(OUT["thresholds"]["0.25"]["floor_0.3"]["fixed"]["center"], kap, eps1)))
OUT["kerr_mhz_per_photon"] = kerr
OUT["kerr_formula_mhz_per_photon"] = kerr_formula
OUT["kerr_counter_rotating_mhz_per_photon"] = K_CR
OUT["pull_curve"] = PULL
OUT["transmon"] = TL
OUT["n_crit"], OUT["g_mhz"] = TL["n_crit"], TL["g"]
delta = calib["f_q_mhz"] - (calib["f_r_mhz"] + cg)                # ladder approximation: chi = g^2 alpha / (delta (delta + alpha))
g_ladder = float(np.sqrt(0.5 * two_chi * delta * (delta + anharm) / anharm))
OUT["n_crit_ladder"], OUT["g_mhz_ladder"] = (delta / (2 * g_ladder)) ** 2, g_ladder

# ---------------- 3. T1 of every run, with the floor tied to that run's |g> reading ------------------------------------
res = report("residual")
fd_saved = report("fdecay")
t1_runs = dict(calib=(calib["T1"], calib["ref_e_like"][0], j1.T1_SHOTS, j1.REF_SHOTS), thresholds=(thr["T1"], thr["baseline"], j2.T1_SHOTS, 1.5 * j2.REF_SHOTS),
               residual=(res["T1"], res["b"], j3.T1_SHOTS, 1.5 * j3.REF_SHOTS), rivals=(report("rivals")["T1"], 0.0, None, None),
               fdecay=(fd_saved["T1"], fd_saved["b"], j5.T1_SHOTS, j5.REF_SHOTS))
OUT["T1"] = {}
for name, (saved, floor, shots, ref_shots) in t1_runs.items():
    y = np.array(saved["projected"] if shots is None else saved["e_like"])       # rivals: averaged I/Q on the g-e axis, scatter 0.02
    err = np.full(len(y), 0.02) if shots is None else tc.binom_err(y, shots)
    fit = tc.exp_fit(saved["delays_us"], y, err, floor, 0.02 if shots is None else tc.binom_err(floor, ref_shots))
    miss = (y - fit["a"] * np.exp(-np.array(saved["delays_us"]) / fit["T"]) - fit["b"]) / err
    k = int(np.argmax(np.abs(miss)))
    OUT["T1"][name] = dict(fit, largest_miss=dict(delay_us=saved["delays_us"][k], in_counting_errors=float(miss[k])),
                           saved_free_floor=dict(T=saved["T"], err=saved["err"], b=saved["b"]))
w_ = np.array([1 / v["err"] ** 2 for v in OUT["T1"].values()]); T_ = np.array([v["T"] for v in OUT["T1"].values()])
OUT["T1_day_mean"] = dict(T=float(np.sum(w_ * T_) / np.sum(w_)), err=float(1 / np.sqrt(np.sum(w_))), chi2=float(np.sum(w_ * (T_ - np.sum(w_ * T_) / np.sum(w_)) ** 2)),
                          dof=len(T_) - 1)

# ---------------- 4. residual: fits on the raw fractions S0, S1; return time --------------------------------------
t = np.array(res["delays_us"]); b, h = res["b"], res["h"]; T1, T1e = OUT["T1"]["residual"]["T"], OUT["T1"]["residual"]["err"]
NS, REF_N = j3.N_SHOTS, j3.REF_SHOTS * 3 // 2                      # 300 + 150 shots for each of the g and e references


def fit_S(S0, S1):
    """Cascade and pi-immune level fitted to S0, S1 with binomial errors; b, h (and T1 for the cascade) are fitted within
    their own errors, so the reference uncertainty reaches every point."""
    e0, e1 = tc.binom_err(S0, NS), tc.binom_err(S1, NS)
    y = np.concatenate((S0, S1)); s = np.concatenate((e0, e1))
    pri = dict(b=(b, float(tc.binom_err(b, REF_N))), h=(h, float(tc.binom_err(h, REF_N))), T1=(T1, T1e))

    def reads(pg, pe, bb, hh):
        return np.concatenate((bb * pg + hh * (1 - pg), hh * (1 - pe) + bb * pe))
    out = {}
    rows = []
    for j in range(1, 13):
        def resid(p):
            R0, bb, hh, T = p
            P = tc.cascade_populations(t, j, T)
            pg, pe = 1 - R0 * (1 - P[0]), R0 * P[1]
            prior = [(bb - pri["b"][0]) / pri["b"][1], (hh - pri["h"][0]) / pri["h"][1], (T - pri["T1"][0]) / pri["T1"][1]]
            return np.concatenate(((reads(pg, pe, bb, hh) - y) / s, prior))
        r = least_squares(resid, [0.8, b, h, T1], bounds=([0, 0, 0.3, 0.3 * T1], [1.2, 0.5, 1, 3 * T1]))
        rows.append(dict(j=j, R0=float(r.x[0]), b=float(r.x[1]), h=float(r.x[2]), T1=float(r.x[3]), chi2=float(2 * r.cost)))
    out["cascade"] = min(rows, key=lambda r: r["chi2"]); out["cascade"]["dof"] = 2 * len(t) + 3 - 4
    fine = tc.cascade_populations(np.linspace(0, t[-1], 1401), out["cascade"]["j"], out["cascade"]["T1"])
    out["cascade"]["p_e_max"] = float(out["cascade"]["R0"] * fine[1].max())
    best = None
    for tau0 in (30, 100, 300):
        def resid(p):
            R0, tau, bb, hh = p
            pg, pe = 1 - R0 * np.exp(-t / tau), np.zeros_like(t)
            prior = [(bb - pri["b"][0]) / pri["b"][1], (hh - pri["h"][0]) / pri["h"][1]]
            return np.concatenate(((reads(pg, pe, bb, hh) - y) / s, prior))
        r = least_squares(resid, [0.8, tau0, b, h], bounds=([0, 3, 0, 0.3], [1.2, 5000, 0.5, 1]))
        if best is None or r.cost < best.cost:
            best = r
    out["dark"] = dict(R0=float(best.x[0]), tau_us=float(best.x[1]), b=float(best.x[2]), h=float(best.x[3]), chi2=float(2 * best.cost),
                       dof=2 * len(t) + 2 - 4)
    return out


LEVELS = 13                                                       # levels 0 to 12


def fit_any_start(t, S0, S1, b, h, T1, T1_err, kind="ladder", without=None):
    """Cascade from any mixture of starting levels: plain ("ladder"), or with one rate changed by a factor x (trace6_review.generator).

    Non-negative least squares gives the shares of the starting levels. b, h and T1 vary within their errors. The levels above
    |e> read between h and 1, because a prepared |f> reads higher than |e>. without: a delay (us) left out of the fit.
    p_e, p_e_max and curve are the reads of the model converted like the measured ones, with every upper level reading h."""
    keep = np.asarray(t) != without
    t, y = np.asarray(t, float)[keep], np.concatenate((np.asarray(S0)[keep], np.asarray(S1)[keep]))
    s, sb, sh = tc.binom_err(y, NS), tc.binom_err(b, REF_N), tc.binom_err(h, REF_N)
    changed = kind != "ladder"
    lo, hi = (0.0, 1.0) if kind == "bypass" else (0.03, 20.0)

    def reads_of(pop, bb, hh, up):
        """Excited-like fraction without and with the pi pulse, one block of delays each, per starting level."""
        pg, pe, ph = pop[:, 0], pop[:, 1], pop[:, 2:].sum(axis=1)
        return np.concatenate((bb * pg + hh * pe + up * ph, hh * pg + bb * pe + up * ph))

    def solve(p):
        bb, hh, T = b + sb * p[0], h + sh * p[1], max(T1 + T1_err * p[2], 5.0)
        up = hh + (1 - hh) * np.clip(p[3], 0, 1)
        x = float(np.clip(p[4] if kind == "bypass" else np.exp(p[4]), lo, hi)) if changed else 1.0
        G = j6.generator(LEVELS - 1, T, x, kind)
        A = reads_of(expm(G[None] * t[:, None, None]), bb, hh, up)    # expm: [delay, level, starting level]
        big = 1e4                                                 # weight of the constraint that the shares add to 1
        w = nnls(np.vstack((A / s[:, None], big * np.ones(LEVELS))), np.append(y / s, big), maxiter=40000)[0]
        pull = (A @ w - y) / s
        return float(np.sum(pull ** 2) + np.sum(np.square(p[:3]))), dict(G=G, w=w, pull=pull, T1=T, x=x, levels=(bb, hh, float(up)))

    best = None
    for x0 in {"ladder": (None,), "bypass": (0.95, 0.8)}.get(kind, (np.log(0.5), np.log(2.0))):
        p0 = np.array([0.0, 0.0, 0.0, 0.5] + ([x0] if changed else []))
        steps = np.diag([0.6, 0.6, 0.6, 0.4] + ([-0.1 if kind == "bypass" else 0.4] if changed else []))
        r = minimize(lambda p: solve(p)[0], p0, method="Nelder-Mead",
                     options=dict(maxfev=900, xatol=2e-3, fatol=5e-3, initial_simplex=np.vstack((p0, p0 + steps))))
        if best is None or r.fun < best.fun:
            best = r
    chi2, m = solve(best.x)
    fine = np.geomspace(t[0], t[-1], 120)
    as_measured = lambda times: (h - (reads_of(expm(m["G"][None] * times[:, None, None]), *m["levels"]) @ m["w"]).reshape(2, -1)) / (h - b)
    p_g, p_e = as_measured(fine)
    return dict(chi2=chi2, n_points=len(y), x=m["x"], T1=float(m["T1"]), upper=m["levels"][2], start=m["w"].tolist(),
                chi2_by_delay=(m["pull"] ** 2).reshape(2, -1).sum(axis=0).tolist(), p_e=as_measured(t)[1].tolist(), p_e_max=float(p_e.max()),
                curve=dict(t_us=fine.tolist(), p_e=p_e.tolist(), p_above_e=(1 - p_g - p_e).tolist()))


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
    k = int(np.argmax(e["p_e"]))
    OUT["residual"]["per_amp"][a] = dict(return_time_us=tr, return_time_err=float(np.std(boot)), return_over_T1=tr / T1,
                                         return_over_T1_err=float(np.hypot(np.std(boot) / T1, tr * T1e / T1 ** 2)),
                                         p_e_max=float(e["p_e"][k]), p_e_max_err=float(e["err_e"][k]), p_e_max_at=float(t[k]),
                                         initial=float(e["p_h"][0] + e["p_e"][0]), fits_S=fit_S(S0, S1))
OUT["harmonic"] = {j: float(sum(1 / k for k in range(1, j + 1))) for j in range(1, 7)}

# a = 6.8: cascades with a spread of starting levels, and cascades with one changed rate (the fits of trace6_review)
top = res["per_amp"][str(res["amps"][-1])]
S0, S1 = np.array(top["S0"]), np.array(top["S1"])
q2 = json.loads((common.out_root("q2") / "trace6_review/run_20261215_151308/report.json").read_text())
sets = {"Q6": (t, S0, S1, b, h, T1, T1e, None), "Q6 without 160 us": (t, S0, S1, b, h, T1, T1e, 160),
        "q2": (*(q2["residual"][k] for k in ("delays_us", "S0", "S1")), q2["b"], q2["h"], q2["T1"]["T"], q2["T1"]["err"], None)}
OUT["any_start"] = {n: {kind: fit_any_start(*d[:-1], kind, d[-1]) for kind in ("ladder",) + j6.KINDS} for n, d in sets.items()}
for n, fits in OUT["any_start"].items():
    for kind, e in fits.items():
        if (n, kind) != ("Q6", "ladder"):
            del e["curve"]                                        # the figure draws the plain cascade on Q6
assert (j3.N_SHOTS, j3.REF_SHOTS) == (j6.RES_SHOTS, j6.REF_SHOTS), "trace6 fits assume the shot counts of trace3"
ext = {}
for t1_err, tag in ((T1e, "T1_within_error"), (0.5, "T1_fixed")):
    ext[tag] = {kind: j6.fit_extended(res["delays_us"], S0, S1, b, h, T1, t1_err, kind) for kind in ("ladder",) + j6.KINDS}
OUT["extended_cascade"] = ext

# ---------------- 5. resonator spectra after the pulse, against the residual and the computed level pulls -----------
d = raw("rivals")
f_probe = np.array(j4.PROBE_OFFSETS_MHZ)
z_probe = np.reshape(d["I"], (len(j4.CONDITIONS), -1)) + 1j * np.reshape(d["Q"], (len(j4.CONDITIONS), -1))
riv, _ = j4.fit_spectra(f_probe, z_probe)
p_h, p_e = np.array(top["p_h"]), np.array(top["p_e"])
eh, ee = np.array(top["err_h"]), np.array(top["err_e"])


def chi_j(j):                                                     # chi_{j,j+1} = g^2 (j+1) / (w_{j,j+1} - w_r), w_{j,j+1} ~ w_q + j alpha
    return g_ladder ** 2 * (j + 1) / (delta + j * anharm)


f_level = [(-chi_j(0) if k == 0 else chi_j(k - 1) - chi_j(k)) for k in range(7)]
pulls = {k: float(f_level[k] - f_level[0]) for k in range(1, 7)}
pulls["bare"] = float(-f_level[0])
OUT["level_pulls_ladder_mhz"] = pulls
OUT["level_pulls_mhz"] = {str(k): dict(min=TL["pull_min"][k], max=TL["pull_max"][k], median=TL["pull_median"][k]) for k in range(1, 8)}
OUT["level_pulls_mhz"]["bare"] = dict(min=TL["bare_min"], max=TL["bare_max"], median=0.5 * (TL["bare_min"] + TL["bare_max"]))
OUT["spectroscopy_fits"] = riv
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

# what a cascade would do from the 100 us state, if the dip there were levels 2 and 3
u_later = lambda later: np.exp(-(later - 100.0) / T1)
k100 = int(np.searchsorted(t, 100))
pe100, ph100 = float(p_e[k100]), float(p_h[k100])
L2, L3, fx100 = (OUT["level_pulls_mhz"]["2"]["median"], OUT["level_pulls_mhz"]["3"]["median"], OUT["spectroscopy"]["after_100"]["f_x_minus_fg"])
rows = []
for name, x in (("level 2", 1.0), ("weighted mean", float(np.clip((fx100 - L3) / (L2 - L3), 0, 1))), ("level 3", 0.0)):   # x: share in level 2
    u = u_later(t[k100:])
    pe_ = pe100 * u + ph100 * (x * 2 * u * (1 - u) + (1 - x) * 3 * u * (1 - u) ** 2)
    ph_ = ph100 * (x * u ** 2 + (1 - x) * (3 * u ** 2 * (1 - u) + u ** 3))
    rows.append(dict(start=name, share_level2=x, p_e=pe_.tolist(), p_above_e=ph_.tolist()))
OUT["cascade_from_100us"] = dict(T1_us=T1, t=t[k100:].tolist(), rows=rows, measured_p_e=p_e[k100:].tolist(), err_p_e=ee[k100:].tolist(),
                                 measured_p_above_e=p_h[k100:].tolist(), err_p_above_e=eh[k100:].tolist())

# ---------------- 6. prepared |f> decay, analysed again with its own held-floor T1; the bias it implies for p_e -------
j3d = np.load(RUNS["fdecay"] / "job3_decay.npz", allow_pickle=True)
fd = j5.analyse_decay(j3d["I"], j3d["Q"], pathlib.Path(tempfile.mkdtemp()))
pf_ = fd["free"]["params"]
scf = float(np.sqrt(max(fd["free"]["chi2"] / fd["free"]["dof"], 1.0)))
ef_ = {k: scf * v for k, v in fd["free"]["errors"].items()}
p_above_100 = float(np.interp(100, t, p_h))
OUT["fdecay"] = dict(anharm_mhz=fd_saved["anharm_used_mhz"], a_pi=fd_saved["a_pi_used"], pf0=pf_["pf0"], pf0_err=ef_.get("pf0"), G_f_T1=fd["G_f_T1"],
                     G_f_T1_err=scf * fd["G_f_T1_err"], beta=fd["beta"], beta_err=scf * fd["beta_err"], error_scale=scf, h_f=pf_["hf"], h_f_err=ef_.get("hf"), h_fit=pf_["h"],
                     T1=pf_["T1"], T1_err=ef_.get("T1"), chi2_free=fd["free"]["chi2"], dof_free=fd["free"]["dof"], chi2_cascade=fd["cascade"]["chi2"],
                     dof_cascade=fd["cascade"]["dof"], p_e_max=float(max(fd["populations"]["p_e"])), delays_us=fd["delays_us"], populations=fd["populations"],
                     cascade_params=fd["cascade"]["params"], p_e_bias_at_100us=float(-(pf_["hf"] - pf_["h"]) * p_above_100 / (h - b)),
                     p_above_e_at_100us=p_above_100)

# ---------------- 7. SNR with robust widths ------------------------------------------------------------------------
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

(common.OUT / "analysis").mkdir(exist_ok=True)
(common.OUT / "analysis" / "paper_numbers.json").write_text(json.dumps(OUT, indent=1, default=float))

# ---------------- summary ---------------------------------------------------------------------------------------------
c = OUT["calibration"]
print(f"calibration: kappa/2pi {c['kappa_mhz']:.3f}+-{c['kappa_err']:.3f} MHz, |g> {c['center_g_mhz']:+.3f}, |e> {c['center_e_mhz']:+.3f}, 2chi {c['two_chi_mhz']:+.3f}+-{c['two_chi_err']:.3f}; "
      f"chi2 spectroscopy {c['chi2_spec']:.0f}/{c['dof_spec']}, Stark {c['chi2_stark']:.1f}/{c['dof_stark']}; eps1 {c['eps1']:.2f}+-{c['eps1_err']:.2f} rad/us; "
      f"photons at a = 1 after 2 us: {c['n_g_x1']:.0f}+-{100 * c['n_g_x1_rel']:.0f}% (|g>), {c['n_e_x1_at_end']:.0f} (|e>); per Stark drive "
      + ", ".join(f"{k} {v['n_g_x1']:.0f}+-{100 * v['rel']:.0f}% (chi2 {v['chi2']:.1f}/{v['dof']})" for k, v in OUT["stark"]["per_length"].items()))
s = c["steady_state_line"]
print(f"  steady-state line instead: kappa {s['kappa_mhz']:.3f}, chi2 spectroscopy {s['chi2_spec']:.0f}, Stark {s['chi2_stark']:.1f}; spectroscopy alone:",
      {k: (round(v["center"], 3), round(v["kappa"], 3), round(v["kappa_err"], 3)) for k, v in c["spectroscopy_alone"].items()})
for lv, e in OUT["thresholds"].items():
    a0, a3, o = e["floor_0.0"], e["floor_0.3"], e["other_photon_numbers"]
    print(f"criterion {lv}: {e['n_points']} offsets; no floor chi2 fixed {a0['fixed']['chi2']:.0f}/{a0['fixed']['dof']} free {a0['free']['chi2']:.0f}/{a0['free']['dof']} "
          f"flat {a0['fixed']['chi2_flat']:.0f}/{a0['fixed']['dof_flat']}; floor 0.3: {a3['fixed']['chi2']:.1f}/{a3['fixed']['dof']}, free {a3['free']['chi2']:.1f}/{a3['free']['dof']} "
          f"(kappa {a3['free']['kappa']:.3f}), flat {a3['fixed']['chi2_flat']:.0f}, steady-state photons {o['steady_state']['chi2']:.0f}, photons at the end {o['end_of_pulse']['chi2']:.0f}; "
          f"shift {a3['shift_from_g']:+.3f}+-{a3['shift_err']:.3f} MHz, full transmon {a3['exact_shift']:+.3f}, K n {a3['kerr_shift']:+.3f}; "
          f"n_th {a3['n_th_fixed']:.0f} = {a3['n_th_fixed'] / OUT['n_crit']:.1f} n_crit (free {a3['n_th_free']:.0f}), spread over offsets {100 * e['n_th_spread']:.0f}%; "
          f"margin model {e['margin_db']['model']:.2f} dB, interpolated {e['margin_db']['interpolated']:.2f} dB")
print(f"readout - f_g {OUT['readout_minus_fg_mhz']:+.3f} MHz; photons at a = 1: {OUT['n_at_readout']['low_power']:.0f} = {OUT['n_at_readout']['low_power'] / OUT['n_crit']:.1f} n_crit, "
      f"{OUT['n_at_readout']['on_shifted_resonance']:.0f} with the resonance shifted as at threshold; K {1e3 * kerr:.3f} kHz/photon (counter-rotating {1e3 * K_CR:.3f}, formula {1e3 * kerr_formula:.3f}; g_rwa {PULL['g_rwa']:.1f})")
print(f"full transmon: E_J/E_C {TL['ej_over_ec']:.1f}, g {TL['g']:.1f} MHz (ladder {OUT['g_mhz_ladder']:.1f}), n_crit {TL['n_crit']:.0f} "
      f"(ladder {OUT['n_crit_ladder']:.0f}, 1-2 {TL['n_crit_12']:.0f}); pulls", {k: (round(v['min'], 2), round(v['max'], 2)) for k, v in OUT['level_pulls_mhz'].items()},
      "charge dispersion", [round(x, 2) for x in TL["charge_dispersion_mhz"]])
print("level pulls, ladder formula (MHz from f_g):", {k: round(v, 2) for k, v in pulls.items()})
print("T1 (us), floor tied to the |g> reading:", {k: f"{v['T']:.1f}+-{v['err']:.1f} (chi2 {v['chi2']:.1f}/{v['dof']}; saved {v['saved_free_floor']['T']:.1f}; "
      f"largest miss {v['largest_miss']['in_counting_errors']:+.1f} errors at {v['largest_miss']['delay_us']} us)" for k, v in OUT["T1"].items()},
      f"weighted mean {OUT['T1_day_mean']['T']:.1f}+-{OUT['T1_day_mean']['err']:.1f} (chi2 {OUT['T1_day_mean']['chi2']:.1f}/{OUT['T1_day_mean']['dof']})")
for a, e in OUT["residual"]["per_amp"].items():
    c, dk = e["fits_S"]["cascade"], e["fits_S"]["dark"]
    print(f"a={a}: return time {e['return_time_us']:.0f}+-{e['return_time_err']:.0f} us = {e['return_over_T1']:.2f}+-{e['return_over_T1_err']:.2f} T1; "
          f"p_e max {e['p_e_max']:.2f}+-{e['p_e_max_err']:.2f} at {e['p_e_max_at']:.0f} us; one-level cascade j={c['j']} p_e max {c['p_e_max']:.2f} chi2 {c['chi2']:.0f}/{c['dof']}, "
          f"pi-immune tau {dk['tau_us']:.0f} chi2 {dk['chi2']:.0f}/{dk['dof']}")
print("harmonic H_j:", {j: round(v, 2) for j, v in OUT["harmonic"].items()})
for n, fits in OUT["any_start"].items():
    print(f"cascade from any mixture of levels, {n} ({fits['ladder']['n_points']} points): " + ", ".join(
        f"{kind} chi2 {e['chi2']:.1f}" + (f" (x {e['x']:.2f})" if kind != "ladder" else f" (T1 {e['T1']:.0f}, p_e max {e['p_e_max']:.2f})") for kind, e in fits.items()))
    print(f"  plain cascade: p_e {np.round(fits['ladder']['p_e'], 2).tolist()}, chi2 by delay {np.round(fits['ladder']['chi2_by_delay']).astype(int).tolist()}")
print("  measured p_e", np.round(p_e, 2).tolist(), "+-", np.round(ee, 2).tolist())
c = OUT["cascade_from_100us"]
print(f"cascade from the 100 us state at t = {np.round(c['t']).tolist()}: measured p_e {np.round(c['measured_p_e'], 2).tolist()}, p_>e {np.round(c['measured_p_above_e'], 2).tolist()};",
      {r["start"]: (np.round(r["p_e"], 2).tolist(), np.round(r["p_above_e"], 2).tolist()) for r in c["rows"]})
for tag, fits in OUT["extended_cascade"].items():
    print(f"changed cascades at a={res['amps'][-1]} ({tag}; j, x, error, T1, chi2):",
          {k: (f["j"], round(f["x"], 2), round(f["x_err"], 2), round(f["T1"]), round(f["chi2"], 1)) for k, f in fits.items()})
for n, e in OUT["spectroscopy"].items():
    print(f"{n}: f_x-f_g {e['f_x_minus_fg']:+.2f}+-{e['f_x_err']:.2f}; p_x {e['p_x']:.2f}+-{e['p_x_err']:.2f} vs p_>e {e['residual_p_above_e']:.2f}+-{e['residual_p_above_e_err']:.2f}; "
          f"p_e {e['p_e']:.2f}+-{e['p_e_err']:.2f} vs {e['residual_p_e']:.2f}+-{e['residual_p_e_err']:.2f}; chi2 mix {e['chi2_mixture']:.0f} single {e['chi2_single']:.0f}")
f = OUT["fdecay"]
print(f"f decay: anharm {f['anharm_mhz']:.1f} MHz, pf0 {f['pf0']:.3f}, G_f T1 {f['G_f_T1']:.2f}+-{f['G_f_T1_err']:.2f}, beta {f['beta']:.2f}+-{f['beta_err']:.2f}, "
      f"h_f {f['h_f']:.3f}+-{f['h_f_err']:.3f} vs h {f['h_fit']:.3f}; chi2 {f['chi2_free']:.0f}/{f['dof_free']} vs cascade {f['chi2_cascade']:.0f}/{f['dof_cascade']}; "
      f"T1 {f['T1']:.0f}; p_e bias at 100 us (a=6.8) {f['p_e_bias_at_100us']:+.3f}")
print("robust SNR:", [(r["a"], round(r["snr_robust"], 1)) for r in snr_rows])
