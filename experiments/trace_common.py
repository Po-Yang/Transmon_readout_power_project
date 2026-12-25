"""Shared models for the four measurement jobs of the final project (trace1 ... trace4).

Units: frequencies in MHz, times in us, angular rates in rad/us. Offsets are relative to the readout IF stored
in the state, which is where every strong pulse is played unless an offset is given.
"""
import glob, json, pathlib
import numpy as np
import common

POWER_LIMIT_DBM = -20.0          # agreed top for the resonator drive
STRONG_US = common.STRONG_NS * 1e-3   # photon numbers "at amplitude a" are those of a pulse of this length
RING_DOWN_NS = 3000              # wait after a strong pulse before anything else touches the qubit (6 / kappa on Q6)
ANHARM_MHZ = {"Q6": -298.1}      # measured with h_gef_blobs on 2026-11-04; the state still stores 215.5


def amp_top(qubit):
    """Largest amplitude, relative to the calibrated readout, that stays at or below POWER_LIMIT_DBM."""
    ro = qubit.resonator.operations["readout"].amplitude
    full = qubit.resonator.opx_output.full_scale_power_dbm
    return float(np.floor(100 * 10 ** ((POWER_LIMIT_DBM - full) / 20) / ro) / 100)


def peak_dbm(qubit, rel):
    ro = qubit.resonator.operations["readout"].amplitude
    return qubit.resonator.opx_output.full_scale_power_dbm + 20 * np.log10(ro * rel)


def check_scales(qubit, rels):
    rels = np.asarray(rels, float)
    assert np.all(rels / common.BASE_SCALE < 2), "QUA amplitude scale must stay below 2"
    assert peak_dbm(qubit, rels.max()) <= POWER_LIMIT_DBM + 0.05, peak_dbm(qubit, rels.max())


def latest_report(name, qubit_name):
    """The newest report of a job for this qubit, or None."""
    for path in sorted(glob.glob(str(common.out_root(qubit_name) / name / "run_*" / "report.json")), reverse=True):
        report = json.loads(pathlib.Path(path).read_text())
        if report.get("qubit") == qubit_name and report.get("code") not in ("STOP_CONTROL",):
            report["_path"] = path
            return report
    return None


def binom_err(p, n):
    return np.sqrt(np.clip(np.asarray(p) * (1 - np.asarray(p)), 1e-4, None) / n)


def discriminator(I_g, Q_g, I_e, Q_e):
    """Rotation angle and balanced threshold from prepared g and e shots."""
    theta = float(np.arctan2(np.mean(Q_e) - np.mean(Q_g), np.mean(I_e) - np.mean(I_g)))
    rot = lambda I, Q: np.asarray(I) * np.cos(theta) + np.asarray(Q) * np.sin(theta)
    thr = common.balanced_threshold(rot(I_g, Q_g), rot(I_e, Q_e))
    return theta, thr, (lambda I, Q: rot(I, Q) > thr)


# ---------------- resonator response --------------------------------------------------------------
# A pulse of a few 1 / kappa that starts with an empty resonator does not reach the steady state: the field is
# (1 - exp(-rate t)) times its steady-state value. On Q6 (kappa / 2 pi = 0.31 MHz) it builds up with a time constant of
# 1.0 us, so a 2 us probe sees a dip almost twice as wide as the line. pulse_us is therefore a required argument below.
def field_rate(detuning_mhz, kappa_mhz):
    """kappa / 2 + i detuning in rad/us."""
    return np.pi * kappa_mhz + 2j * np.pi * np.asarray(detuning_mhz, float)


def notch(f, C, tau, d, phi, f0, kappa, pulse_us):
    """Notch resonator with a cable delay tau (us) and an asymmetry phase phi, averaged over a square probe pulse of length
    pulse_us that starts with an empty resonator. pulse_us = None gives the steady state."""
    f = np.asarray(f, float)
    filled = 1.0
    if pulse_us is not None:
        x = field_rate(f - f0, kappa) * pulse_us
        filled = 1 - (1 - np.exp(-x)) / x
    return C * np.exp(-2j * np.pi * f * tau) * (1 - d * np.exp(1j * phi) * filled / (1 + 2j * (f - f0) / kappa))


def fit_notch(f, z, pulse_us):
    """Least-squares notch fit. The delay is seeded from the unwrapped phase, which test F lacked."""
    from scipy.optimize import least_squares
    f, z = np.asarray(f, float), np.asarray(z, complex)
    slope = np.polyfit(f, np.unwrap(np.angle(z)), 1)[0]
    tau0 = -slope / (2 * np.pi)
    i = int(np.argmin(np.abs(z)))
    far = z[np.argmax(np.abs(f - f[i]))] * np.exp(2j * np.pi * f[np.argmax(np.abs(f - f[i]))] * tau0)
    unpack = lambda p: (p[0] + 1j * p[1], p[2], p[3], p[4], p[5], p[6])

    def residual(p):
        m = notch(f, *unpack(p), pulse_us)
        return np.concatenate(((m - z).real, (m - z).imag)) / np.max(np.abs(z))
    starts = [[far.real, far.imag, tau0, 0.6, ph, f[i], k] for ph in (0.0, 0.5, -0.5) for k in (0.3, 0.8)]
    best = min((least_squares(residual, s, bounds=([-np.inf, -np.inf, tau0 - 2, 0, -np.pi, f[0], 0.02], [np.inf, np.inf, tau0 + 2, 3, np.pi, f[-1], 4]))
                for s in starts), key=lambda r: r.cost)
    dof = max(2 * len(f) - 7, 1)
    cov = np.linalg.pinv(best.jac.T @ best.jac) * 2 * best.cost / dof
    err = np.sqrt(np.abs(np.diag(cov)))
    C, tau, d, phi, f0, kappa = unpack(best.x)
    return dict(C=[float(C.real), float(C.imag)], tau_us=float(tau), depth=float(d), phi=float(phi), center=float(f0), center_err=float(err[5]),
                kappa=float(kappa), kappa_err=float(err[6]), cost=float(best.cost), pulse_us=pulse_us)


def notch_from(fit, f, center=None, kappa=None, depth=None):
    C = fit["C"][0] + 1j * fit["C"][1]
    return notch(f, C, fit["tau_us"], fit["depth"] if depth is None else depth, fit["phi"], fit["center"] if center is None else center,
                 fit["kappa"] if kappa is None else kappa, fit["pulse_us"])


# ---------------- photons and the ac-Stark Ramsey -----------------------------------------------------
def photons(eps, detuning_mhz, kappa_mhz, pulse_us, at_end=False):
    """|alpha|^2 of a linear resonator, driven at rate eps (rad/us) and detuned by detuning_mhz, for a square pulse of length
    pulse_us that starts with an empty resonator: its largest value during the pulse, or the one at the end. The two agree near
    the resonance; off resonance the field overshoots and beats, so the largest value comes earlier."""
    rate = field_rate(detuning_mhz, kappa_mhz)
    t = np.array([pulse_us]) if at_end else np.linspace(0, pulse_us, 401)
    n = np.abs((1 - np.exp(-rate[..., None] * t)) / rate[..., None]) ** 2
    return np.asarray(eps, float) ** 2 * n.max(axis=-1)


def stark_phase_and_dephasing(eps, delta_g_mhz, delta_e_mhz, kappa_mhz, drive_us, ring_us, dt_us=0.002):
    """Phase theta and dephasing exponent D from the two coherent states (Gambetta et al., PRA 74, 042318), over the
    actual pulse and ring-down.

    The g-e coherence picks up exp(-i theta - D) with theta = S int Re(a_g a_e*) dt and D = |S int Im(a_g a_e*) dt|,
    S = 2 pi (f_e - f_g). delta_s is that state's resonance minus the drive frequency.
    """
    kap = 2 * np.pi * kappa_mhz
    S = 2 * np.pi * (delta_e_mhz - delta_g_mhz)
    t = np.arange(0, drive_us + ring_us, dt_us)
    out = []
    for delta in (delta_g_mhz, delta_e_mhz):
        rate = 1j * 2 * np.pi * delta + kap / 2
        ss = -1j * eps / rate                            # steady state while the drive is on
        on = ss * (1 - np.exp(-rate * np.minimum(t, drive_us)))
        out.append(np.where(t < drive_us, on, ss * (1 - np.exp(-rate * drive_us)) * np.exp(-rate * (t - drive_us))))
    prod = out[0] * np.conj(out[1])
    return float(S * np.sum(prod.real) * dt_us), float(abs(S * np.sum(prod.imag) * dt_us))


def fit_stark(amps, ratio, ratio_err, delta_g, delta_e, kappa, drive_us, ring_us, sign=None):
    """Fit the drive rate at amplitude 1 to the measured coherence ratios c(a)/c(0). n_g_x1 and n_e_x1 are the photon numbers
    of a pulse of STRONG_US at amplitude 1, whatever the length drive_us of the pulse in the Ramsey sequence."""
    from scipy.optimize import minimize_scalar
    amps, ratio = np.asarray(amps, float), np.asarray(ratio, complex)
    w = 1 / np.maximum(np.asarray(ratio_err, float), 0.02) ** 2
    n_ref = float(photons(1.0, delta_g, kappa, STRONG_US))          # photons per eps^2 at the drive frequency, state g

    def model(eps1, sign):
        m = []
        for a in amps:
            th, D = stark_phase_and_dephasing(eps1 * a, delta_g, delta_e, kappa, drive_us, ring_us)
            m.append(np.exp(-D + sign * 1j * th))
        return np.array(m)

    def cost(log_n1, sign):
        eps1 = np.sqrt(np.exp(log_n1) / n_ref)
        return float(np.sum(w * np.abs(model(eps1, sign) - ratio) ** 2))
    best = None
    for sign in ((1, -1) if sign is None else (sign,)):
        grid = np.linspace(np.log(0.05), np.log(2e4), 80)
        k = int(np.argmin([cost(g, sign) for g in grid]))
        r = minimize_scalar(lambda g: cost(g, sign), bounds=(grid[max(k - 1, 0)], grid[min(k + 1, len(grid) - 1)]), method="bounded")
        if best is None or r.fun < best[1]:
            best = (r.x, r.fun, sign)
    n1 = float(np.exp(best[0]))
    eps1 = float(np.sqrt(n1 / n_ref))
    # curvature of the cost in log n1 gives the uncertainty
    h = 0.05
    c0, cp, cm = best[1], cost(best[0] + h, best[2]), cost(best[0] - h, best[2])
    curv = max((cp + cm - 2 * c0) / h ** 2, 1e-9)
    dof = max(2 * len(amps) - 1, 1)
    scale = max(c0 / dof, 1.0)
    return dict(n_g_x1=n1, n_g_x1_rel_err=float(np.sqrt(2 * scale / curv)), eps1=eps1, sign=int(best[2]), chi2=float(c0), dof=dof,
                n_e_x1=float(photons(eps1, delta_e, kappa, STRONG_US)), model=[[float(x.real), float(x.imag)] for x in model(eps1, best[2])])


# ---------------- thresholds --------------------------------------------------------------------------
def crossing(amps, rise, level):
    """First upward crossing of `level`, interpolated in log amplitude. None if it starts above or never reaches it."""
    rise = np.asarray(rise, float)
    if rise[0] >= level or rise.max() < level:
        return None
    k = int(np.argmax(rise >= level))
    return float(np.exp(np.interp(level, [rise[k - 1], rise[k]], np.log([amps[k - 1], amps[k]]))))


def drive_db(offset, center, kappa, pulse_us, at_end=False):
    """Extra drive power (dB) that puts as many photons in the resonator at this offset as on resonance, for a pulse of length
    pulse_us. At the end of a long pulse this is 10 log10(1 + (2 (offset - center) / kappa)^2)."""
    n = photons(1.0, np.asarray(offset, float) - center, kappa, pulse_us, at_end)
    return -10 * np.log10(n / photons(1.0, 0.0, kappa, pulse_us, at_end))


def fit_thresholds(offsets, y_db, err_db, kappa, pulse_us, free_kappa=False, floor_db=0.3, at_end=False):
    """y = y0 + drive_db(x, x0, kappa): one photon number at every offset. y0 and x0 free, kappa fixed unless free_kappa.
    The number is the largest during the pulse, or the last with at_end.

    floor_db is added as a lower bound on every threshold error, for interpolating between amplitude steps of up to
    3.6 dB, which the binomial bootstrap does not cover. Report fits with floor_db=0 as well."""
    from scipy.optimize import least_squares
    x, y, s = np.asarray(offsets, float), np.asarray(y_db, float), np.maximum(np.asarray(err_db, float), floor_db)
    lo, hi = [-20, x.min() - 1], [40, x.max() + 1]
    if free_kappa:
        res = lambda p: (p[0] + drive_db(x, p[1], p[2], pulse_us, at_end) - y) / s
        lo, hi, last = lo + [0.05], hi + [5], [kappa]
    else:
        res = lambda p: (p[0] + drive_db(x, p[1], kappa, pulse_us, at_end) - y) / s
        last = []
    r = min((least_squares(res, [y.min(), x[np.argmin(y)] + d] + last, bounds=(lo, hi)) for d in (-0.3, -0.15, 0.0, 0.15, 0.3)),
            key=lambda q: q.cost)
    dof = max(len(x) - len(r.x), 1)
    cov = np.linalg.pinv(r.jac.T @ r.jac) * max(2 * r.cost / dof, 1.0)
    flat = float(np.sum(y / s ** 2) / np.sum(1 / s ** 2))
    out = dict(y0_db=float(r.x[0]), y0_err=float(np.sqrt(cov[0, 0])), center=float(r.x[1]), center_err=float(np.sqrt(cov[1, 1])),
               chi2=float(2 * r.cost), dof=dof, chi2_flat=float(np.sum(((y - flat) / s) ** 2)), dof_flat=max(len(x) - 1, 1))
    if free_kappa:
        out.update(kappa=float(r.x[2]), kappa_err=float(np.sqrt(cov[2, 2])))
    return out


def coupling_and_ncrit(f_q_mhz, f_r_mhz, chi_sep_mhz, anharm_mhz):
    """Transmon dispersive shift chi = g^2 alpha / (Delta (Delta + alpha)), Delta = f_q - f_r, chi = half the separation."""
    delta = f_q_mhz - f_r_mhz
    chi = chi_sep_mhz / 2
    g = float(np.sqrt(abs(chi * delta * (delta + anharm_mhz) / anharm_mhz)))
    return g, float((delta / (2 * g)) ** 2)


# ---------------- residual: cascade and a dark level --------------------------------------------------
def cascade_populations(t_us, j, T1_us, levels=None):
    """Start in level j, decay k -> k-1 at k / T1. Returns p[level, t]."""
    from scipy.linalg import expm
    n = (levels or j) + 1
    G = np.zeros((n, n))
    for k in range(1, n):
        G[k, k] -= k / T1_us
        G[k - 1, k] += k / T1_us
    p0 = np.zeros(n); p0[j] = 1.0
    return np.array([expm(G * t) @ p0 for t in np.asarray(t_us, float)]).T


def fit_cascade(t_us, p_e, p_h, err_e, err_h, T1_us, j_max=12):
    """For each starting level j, the best initial fraction R0 (linear); returns every j and the best."""
    t_us = np.asarray(t_us, float)
    y = np.concatenate((p_e, p_h)); s = np.maximum(np.concatenate((err_e, err_h)), 1e-3)
    rows = []
    for j in range(1, j_max + 1):
        p = cascade_populations(t_us, j, T1_us)
        m = np.concatenate((p[1], p[2:].sum(axis=0)))
        R0 = float(np.sum(m * y / s ** 2) / np.sum(m ** 2 / s ** 2))
        rows.append(dict(j=j, R0=R0, chi2=float(np.sum(((R0 * m - y) / s) ** 2))))
    best = min(rows, key=lambda r: r["chi2"])
    return dict(best=best, all=rows, dof=len(y) - 1)


def fit_dark_level(t_us, p_e, p_h, err_e, err_h):
    """A pi-immune level that decays straight to g: p_h = R0 exp(-t / tau), p_e = 0."""
    t_us = np.asarray(t_us, float)
    y = np.concatenate((p_e, p_h)); s = np.maximum(np.concatenate((err_e, err_h)), 1e-3)
    best = None
    for tau in np.geomspace(5, 5000, 400):
        m = np.concatenate((np.zeros_like(t_us), np.exp(-t_us / tau)))
        R0 = float(np.sum(m * y / s ** 2) / np.sum(m ** 2 / s ** 2))
        chi2 = float(np.sum(((R0 * m - y) / s) ** 2))
        if best is None or chi2 < best["chi2"]:
            best = dict(tau_us=float(tau), R0=R0, chi2=chi2)
    # one-sigma range of tau from delta chi2 = 1
    taus = np.geomspace(5, 5000, 400)
    chis = []
    for tau in taus:
        m = np.concatenate((np.zeros_like(t_us), np.exp(-t_us / tau)))
        R0 = float(np.sum(m * y / s ** 2) / np.sum(m ** 2 / s ** 2))
        chis.append(float(np.sum(((R0 * m - y) / s) ** 2)))
    ok = taus[np.array(chis) <= best["chi2"] + 1]
    best.update(tau_lo=float(ok.min()), tau_hi=float(ok.max()), dof=len(y) - 2)
    return best


def exp_fit(t, y, sigma, floor, floor_err, t0=60.0):
    """a exp(-t / T) + b. A relaxing qubit ends where the |g> reference sits, so b is fitted within the error of that reading
    (floor +- floor_err): left free, it can fall below the reference and make T too long. The error of T is scaled by
    sqrt(chi2 / dof) when that is above 1."""
    from scipy.optimize import least_squares
    t, y, sigma = np.asarray(t, float), np.asarray(y, float), np.maximum(np.asarray(sigma, float), 1e-3)
    res = lambda p: np.append((p[0] * np.exp(-t / p[1]) + p[2] - y) / sigma, (p[2] - floor) / floor_err)
    r = least_squares(res, [max(y[0] - floor, 0.05), t0, floor], bounds=([0, 1, -1], [1.3, 5000, 2]), x_scale=[0.1, 10, 0.01])
    dof = len(t) - 2
    if not r.success or r.x[1] > 4999:
        return dict(T=float("nan"), err=float("nan"), a=float("nan"), b=float("nan"), chi2=float("nan"), dof=dof)
    chi2 = float(2 * r.cost)
    err = np.sqrt(np.linalg.pinv(r.jac.T @ r.jac)[1, 1] * max(chi2 / dof, 1.0))
    return dict(T=float(r.x[1]), err=float(err), a=float(r.x[0]), b=float(r.x[2]), chi2=chi2, dof=dof)
