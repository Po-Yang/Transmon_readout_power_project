"""Threshold photon number from the saved runs, offline.

Drive rate eps1 at a = 1: weighted mean of the two Stark fits (trace1b_stark), in log n.
Thresholds and the fitted high-power resonance Delta0: trace2_thresholds.
n_th = eps1^2 a_th^2 / [(2 pi (Delta - Delta0))^2 + (pi kappa)^2], per offset and from the fitted y0.
"""
import json, pathlib, sys
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))
import common
import trace_common as tc


def latest(name):
    runs = sorted((common.OUT / name).glob("run_2026*"))
    return json.loads((runs[-1] / "report.json").read_text()), runs[-1].name


def main():
    calib, calib_run = latest("trace1_calib")
    stark, stark_run = latest("trace1b_stark")
    thr, thr_run = latest("trace2_thresholds")
    used = calib["used"]
    cg, kap = used["center_g"], used["kappa"]

    # combine the two Stark fits in log n
    fits = stark["fits"]
    logn = np.array([np.log(fits[k]["n_g_x1"]) for k in ("long", "short")])
    w = np.array([1 / fits[k]["n_g_x1_rel_err"] ** 2 for k in ("long", "short")])
    n1 = float(np.exp(np.sum(w * logn) / np.sum(w)))
    n1_rel = float(1 / np.sqrt(np.sum(w)))
    eps1 = float(np.sqrt(n1 / tc.steady_photons(1.0, cg, kap)))

    out = dict(runs=dict(calib=calib_run, stark=stark_run, thresholds=thr_run), n_g_x1=n1, n_g_x1_rel_err=n1_rel, eps1=eps1,
               n_crit=calib.get("n_crit"), g_mhz=calib.get("g_mhz"), kappa_spec=kap, center_g_spec=cg)
    for label, key, kappa in (("kappa fixed", "fit_kappa_fixed", kap), ("kappa free", "fit_kappa_free", thr["fit_kappa_free"]["kappa"])):
        f = thr[key]
        d0 = f["center"]
        per = [float(tc.steady_photons(eps1 * 10 ** (y / 20), x - d0, kappa)) for x, y, _ in thr["points"]]
        n_fit = float(tc.steady_photons(eps1 * 10 ** (f["y0_db"] / 20), 0.0, kappa))
        rel = float(np.sqrt(n1_rel ** 2 + (np.log(10) / 10 * f["y0_err"]) ** 2))
        n_read = float(tc.steady_photons(eps1, 0.0 - d0, kappa))        # calibrated amplitude at the readout frequency, shifted resonance
        out[label] = dict(delta0=d0, kappa=kappa, n_th_per_offset=per, n_th_geomean=float(np.exp(np.mean(np.log(per)))),
                          n_th_spread=float(np.std(np.log(per))), n_th_fit=n_fit, n_th_fit_rel_err=rel,
                          n_th_over_ncrit=n_fit / calib["n_crit"], n_at_readout_x1=n_read)
    path = common.OUT / "analysis"
    path.mkdir(exist_ok=True)
    (path / "n_threshold.json").write_text(json.dumps(out, indent=1))
    print(f"n_g(x1) at low power = {n1:.0f} +- {100 * n1_rel:.0f}%  (eps1 {eps1:.1f} rad/us); n_crit {calib['n_crit']:.0f}")
    for label in ("kappa fixed", "kappa free"):
        o = out[label]
        print(f"{label}: Delta0 {o['delta0']:+.3f} MHz, kappa {o['kappa']:.3f}; n_th from fit {o['n_th_fit']:.0f} +- {100 * o['n_th_fit_rel_err']:.0f}% "
              f"= {o['n_th_over_ncrit']:.1f} n_crit; per offset {[round(v) for v in o['n_th_per_offset']]} (log spread {o['n_th_spread']:.2f}); "
              f"n at x1 on the shifted resonance {o['n_at_readout_x1']:.0f}")


if __name__ == "__main__":
    main()
