"""Job 2 of 4: where does |g> start to read as excited, against amplitude and drive frequency?

Prepared g, a 2 us resonator pulse at relative amplitude a and offset x, a ring-down, the calibrated readout.
Offsets are x0 + k kappa (k = -1.5 ... 1.5), with the g resonance x0 and kappa from the newest trace1_calib report.

Hypothesis (i): the transition is set by the largest photon number the 2 us pulse puts in the resonator, so
20 log10 a_th = y0 + (extra power for that number at offset x - x0'; trace_common.drive_db) with kappa fixed and x0' free.
Line heating would give no frequency dependence. The calibrated photon number turns a_th into n_th, compared with
n_crit = (Delta / 2g)^2.
"""
import numpy as np
import common
import trace1_calib
import trace_common as tc

KAPPA_STEPS = (-1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5)
AMPS = (1, 1.15, 1.3, 1.5, 1.75, 2.1, 2.6, 3.3, 4.5)       # the power limit is appended as the tenth
N_SHOTS = 200
REF_SHOTS = 300
RESET_NS = 1_000_000
MIN_RISE = 0.25
N_BOOT = 300
MAX_BASELINE = 0.25
T1_DELAYS_US = (2, 10, 25, 50, 80, 120, 180, 260)
T1_SHOTS = 150

_CALIB = {}


def grid(qubit):
    if qubit.name not in _CALIB:
        _CALIB[qubit.name] = trace1_calib.saved(qubit)
    c = _CALIB[qubit.name]["used"]
    offsets = [round(c["center_g"] + k * c["kappa"], 4) for k in KAPPA_STEPS]
    top = tc.amp_top(qubit)
    amps = [a for a in AMPS if a < top - 0.05] + [top]
    return offsets, amps


def rows(qubit):
    """(label, offset MHz, amplitude, prepared, shots, wait us before the readout). No strong pulse when the amplitude is 0."""
    offsets, amps = grid(qubit)
    ring = tc.RING_DOWN_NS * 1e-3
    out = [("ref_g", 0.0, 0.0, 0, REF_SHOTS, 0.004), ("ref_e", 0.0, 0.0, 1, REF_SHOTS, 0.004)]
    out += [((x, a), x, a, 0, N_SHOTS, ring) for x in offsets for a in amps]
    out += [(("t1", t), 0.0, 0.0, 1, T1_SHOTS, t) for t in T1_DELAYS_US]
    out += [("ref_g_end", 0.0, 0.0, 0, REF_SHOTS // 2, 0.004)]
    return out


def build(machine, qubit):
    from qm.qua import program, declare, declare_stream, for_, for_each_, save, align, wait, if_, stream_processing, fixed, update_frequency
    common.add_readout_hi(qubit)
    table = rows(qubit)
    tc.check_scales(qubit, [r[2] for r in table])
    if0 = int(qubit.resonator.intermediate_frequency)
    xy, rr = qubit.xy.name, qubit.resonator.name
    freqs = [int(if0 + r[1] * 1e6) for r in table]
    scales = [r[2] / common.BASE_SCALE for r in table]
    preps = [r[3] for r in table]
    shots = [r[4] for r in table]
    strong = [int(r[2] > 0) for r in table]
    waits = [max(int(round(r[5] * 250)), 4) for r in table]
    with program() as prog:
        n = declare(int); f = declare(int); prep = declare(int); count = declare(int); on = declare(int); w = declare(int); sc = declare(fixed)
        I0 = declare(fixed); Q0 = declare(fixed); I = declare(fixed); Q = declare(fixed)
        n_st = declare_stream(); I_st = declare_stream(); Q_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        align()
        with for_each_((f, sc, prep, count, on, w), (freqs, scales, preps, shots, strong, waits)):
            with for_(n, 0, n < count, n + 1):
                save(n, n_st)
                wait(RESET_NS // 4, xy, rr)
                qubit.align()
                with if_(prep == 1):
                    qubit.xy.play("x180")
                qubit.align()
                with if_(on == 1):
                    update_frequency(rr, f)
                    qubit.resonator.measure(common.BASE_OP, amplitude_scale=sc, qua_vars=(I0, Q0))
                    update_frequency(rr, if0)
                qubit.resonator.wait(w)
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
    ns = sum(r[4] * (RESET_NS + x180 + (ro if r[2] > 0 else 0) + r[5] * 1000 + ro + common.DEPLETION_NS) for r in rows(qubit))
    return ns * 1e-9, ns * common.SLOPE_MAX * 1e-9


def analyse(data, qubit, out_dir):
    table = rows(qubit)
    offsets, amps = grid(qubit)
    c = trace1_calib.latest(qubit)
    used, stark = c["used"], c.get("stark", {})
    I, Q = np.ravel(data["I"]), np.ravel(data["Q"])
    edges = np.cumsum([0] + [r[4] for r in table])
    block = {r[0]: (I[edges[k]:edges[k + 1]], Q[edges[k]:edges[k + 1]]) for k, r in enumerate(table)}
    theta, thr, is_e = tc.discriminator(*block["ref_g"], *block["ref_e"])
    P = {key: float(is_e(*v).mean()) for key, v in block.items()}
    baseline = 0.5 * (P["ref_g"] + P["ref_g_end"])
    contrast = P["ref_e"] - P["ref_g"]
    rise = np.array([[P[(x, a)] - baseline for a in amps] for x in offsets])
    t1_y = np.array([P[("t1", t)] for t in T1_DELAYS_US])
    t1 = tc.exp_fit(T1_DELAYS_US, t1_y, tc.binom_err(t1_y, T1_SHOTS), baseline, tc.binom_err(baseline, 1.5 * REF_SHOTS))

    rng = np.random.default_rng(0)
    thresholds, points = {}, []
    for j, x in enumerate(offsets):
        a_th = tc.crossing(amps, rise[j], MIN_RISE)
        thresholds[str(x)] = a_th
        if a_th is None:
            continue
        boot = [tc.crossing(amps, rng.binomial(N_SHOTS, [P[(x, a)] for a in amps]) / N_SHOTS - baseline, MIN_RISE) for _ in range(N_BOOT)]
        boot = [20 * np.log10(b) for b in boot if b is not None]
        points.append((x, float(20 * np.log10(a_th)), float(np.std(boot)) if len(boot) > 20 else 3.0))

    report = dict(qubit=qubit.name, calib_report=c.get("_path"), offsets=offsets, amps=amps, baseline=baseline, contrast=contrast,
                  e_like=rise.tolist(), thresholds=thresholds, points=[list(p) for p in points], kappa=used["kappa"], center_g=used["center_g"],
                  T1=dict(t1, delays_us=list(T1_DELAYS_US), e_like=t1_y.tolist()))
    resonance = used["center_g"]                              # for the photon numbers: the fitted resonance once there is one
    if len(points) >= 4:
        xs, ys, es = zip(*points)
        fixed = tc.fit_thresholds(xs, ys, es, used["kappa"], tc.STRONG_US)
        free = tc.fit_thresholds(xs, ys, es, used["kappa"], tc.STRONG_US, free_kappa=True)
        resonance = fixed["center"]
        report.update(fit_kappa_fixed=fixed, fit_kappa_free=free,
                      center_shift_mhz=fixed["center"] - used["center_g"])
        # margin: threshold at the readout frequency itself, from the fit
        a_read = 10 ** ((fixed["y0_db"] + float(tc.drive_db(0.0, fixed["center"], used["kappa"], tc.STRONG_US))) / 20)
        report["margin_db_at_readout"] = float(20 * np.log10(a_read))
        if stark.get("eps1"):
            n_th = [float(tc.photons(stark["eps1"] * 10 ** (y / 20), x - resonance, used["kappa"], tc.STRONG_US)) for x, y, _ in points]
            report.update(n_threshold=n_th, n_threshold_geomean=float(np.exp(np.mean(np.log(n_th)))),
                          n_threshold_spread=float(np.std(np.log(n_th))), n_crit=c.get("n_crit"))

    plt = common.figure()
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
    eps1 = stark.get("eps1")
    for j, x in enumerate(offsets):
        xs_plot = tc.photons((eps1 or 1.0) * np.array(amps), x - resonance, used["kappa"], tc.STRONG_US)
        if not eps1:
            xs_plot = xs_plot / tc.photons(1.0, 0.0, used["kappa"], tc.STRONG_US)
        ax[0].plot(xs_plot, rise[j], "o-", ms=3, color=plt.cm.viridis(j / (len(offsets) - 1)), label=f"{x - used['center_g']:+.2f} MHz")
    ax[0].set_xscale("log"); ax[0].axhline(MIN_RISE, color="k", ls=":")
    ax[0].set_xlabel("photons, linear response" if eps1 else "relative photons (x1 on resonance = 1)"); ax[0].set_ylabel("prepared g, reads e (above baseline)")
    ax[0].legend(fontsize=6, title="offset from g", title_fontsize=7)
    if points:
        xs, ys, es = zip(*points)
        ax[1].errorbar(np.array(xs) - used["center_g"], ys, yerr=es, fmt="o", label="measured")
        if "fit_kappa_fixed" in report:
            xx = np.linspace(min(offsets), max(offsets), 200)
            fx = report["fit_kappa_fixed"]
            ax[1].plot(xx - used["center_g"], fx["y0_db"] + tc.drive_db(xx, fx["center"], used["kappa"], tc.STRONG_US),
                       label=f"photon number, $\\kappa$ fixed: $\\chi^2$/dof {fx['chi2'] / fx['dof']:.1f}")
            flat = np.sum(np.array(ys) / np.array(es) ** 2) / np.sum(1 / np.array(es) ** 2)
            ax[1].axhline(flat, color="k", ls="--", label=f"no frequency dependence: $\\chi^2$/dof {fx['chi2_flat'] / fx['dof_flat']:.1f}")
    ax[1].set_xlabel("drive offset from g resonance (MHz)"); ax[1].set_ylabel("threshold (dB above calibrated readout)"); ax[1].legend(fontsize=7)
    fig.tight_layout(); fig.savefig(out_dir / "thresholds.png", dpi=150); plt.close(fig)

    if baseline > MAX_BASELINE or contrast < 0.5:
        report.update(code="STOP_CONTROL", message="the references are off: check the qubit")
    elif len(points) < 4:
        report.update(code="TOO_FEW", message=f"only {len(points)} offsets crossed the threshold inside the amplitude range")
    else:
        fx = report["fit_kappa_fixed"]
        report.update(code="MEASURED", message=f"{len(points)} thresholds; photon model chi2/dof {fx['chi2'] / fx['dof']:.1f} vs flat {fx['chi2_flat'] / fx['dof_flat']:.1f}; "
                      f"margin {report['margin_db_at_readout']:.1f} dB; T1 {t1['T']:.0f} us")
    return report


if __name__ == "__main__":
    common.run_cli("trace2_thresholds", build, estimate, analyse, __doc__)
