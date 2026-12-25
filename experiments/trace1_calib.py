"""Job 1 of 4: the calibrations the other jobs use, all in one program.

A  prepared g and e, for the discriminator
B  low-power resonator spectroscopy of g and e: both resonances, kappa, and 2 chi (with the cable delay fitted). The probe
   pulse is only about 2 field time constants long, so the line is that of a filling resonator (trace_common.notch)
C  T1 in the same job
D  ac-Stark Ramsey: x90, a resonator drive at relative amplitude a, ring-down, x90 with a swept phase. The coherence
   ratio c(a)/c(0) gives the phase and the measurement-induced dephasing; both are fitted with the two-coherent-state
   model to get the photon number at the calibrated readout amplitude.
E  readout with the strong pulse itself, prepared g and e: SNR and assignment fidelity against power
"""
import pathlib, tempfile
import numpy as np
import common
import trace_common as tc

REF_SHOTS = 300
RESET_NS = 500_000
SPEC_OFFSETS_MHZ = np.round(np.arange(-2.0, 2.001, 0.1), 3)
SPEC_REL = 0.3
SPEC_REPS = 60
T1_DELAYS_US = (1, 5, 10, 20, 40, 70, 100, 150, 220, 320)
T1_SHOTS = 150
STARK_AMPS = (0, 0.03, 0.06, 0.1, 0.15, 0.22, 0.3)
STARK_PHASES = tuple(k / 8 for k in range(8))
STARK_SHOTS = 150
SNR_AMPS = (0.3, 0.5, 0.7, 1, 1.3, 1.6, 2, 2.5, 3)
SNR_SHOTS = 300
RESET_LONG_NS = 1_000_000


def build(machine, qubit):
    from qm.qua import (program, declare, declare_stream, for_, for_each_, save, align, wait, stream_processing, fixed,
                        update_frequency, frame_rotation_2pi, reset_frame)
    common.add_readout_hi(qubit)
    tc.check_scales(qubit, SNR_AMPS + STARK_AMPS + (SPEC_REL,))
    if0 = int(qubit.resonator.intermediate_frequency)
    xy, rr = qubit.xy.name, qubit.resonator.name
    spec_freqs = [int(if0 + d * 1e6) for d in SPEC_OFFSETS_MHZ]
    t1_cycles = [int(t * 250) for t in T1_DELAYS_US]
    stark_scales = [a / common.BASE_SCALE for a in STARK_AMPS]
    snr_scales = [a / common.BASE_SCALE for a in SNR_AMPS]
    with program() as prog:
        n = declare(int); f = declare(int); t = declare(int); sc = declare(fixed); ph = declare(fixed)
        I = declare(fixed); Q = declare(fixed); I0 = declare(fixed); Q0 = declare(fixed)
        n_st = declare_stream()
        streams = {k: (declare_stream(), declare_stream()) for k in ("ref", "spec", "t1", "stark", "snr")}

        def keep(key, i, q):
            save(i, streams[key][0]); save(q, streams[key][1])

        def reset(ns):
            wait(ns // 4, xy, rr)
            qubit.align()

        def readout(key):
            qubit.align()
            qubit.resonator.measure("readout", qua_vars=(I, Q))
            keep(key, I, Q)
            qubit.resonator.wait(common.DEPLETION_NS // 4)
            qubit.align()

        machine.initialize_qpu(target=qubit)
        align()
        # A: discriminator
        with for_(n, 0, n < REF_SHOTS, n + 1):
            save(n, n_st)
            for prepared in (0, 1):
                reset(RESET_NS)
                if prepared:
                    qubit.xy.play("x180")
                readout("ref")
        # B: spectroscopy of g and e at low power
        with for_(n, 0, n < SPEC_REPS, n + 1):
            with for_each_(f, spec_freqs):
                for prepared in (0, 1):
                    reset(RESET_NS)
                    if prepared:
                        qubit.xy.play("x180")
                    qubit.align()
                    update_frequency(rr, f)
                    qubit.resonator.measure(common.BASE_OP, amplitude_scale=SPEC_REL / common.BASE_SCALE, qua_vars=(I0, Q0))
                    update_frequency(rr, if0)
                    keep("spec", I0, Q0)
                    qubit.resonator.wait(common.DEPLETION_NS // 4)
                    qubit.align()
        # C: T1
        with for_(n, 0, n < T1_SHOTS, n + 1):
            with for_each_(t, t1_cycles):
                reset(RESET_NS)
                qubit.xy.play("x180")
                qubit.xy.wait(t)
                readout("t1")
        # D: ac-Stark Ramsey
        with for_(n, 0, n < STARK_SHOTS, n + 1):
            with for_each_(sc, stark_scales):
                with for_each_(ph, list(STARK_PHASES)):
                    reset_frame(xy)
                    reset(RESET_NS)
                    qubit.xy.play("x90")
                    qubit.align()
                    qubit.resonator.measure(common.BASE_OP, amplitude_scale=sc, qua_vars=(I0, Q0))
                    qubit.resonator.wait(tc.RING_DOWN_NS // 4)
                    qubit.align()
                    frame_rotation_2pi(ph, xy)
                    qubit.xy.play("x90")
                    readout("stark")
        # E: readout with the strong pulse, against power
        with for_(n, 0, n < SNR_SHOTS, n + 1):
            with for_each_(sc, snr_scales):
                for prepared in (0, 1):
                    reset(RESET_LONG_NS)
                    if prepared:
                        qubit.xy.play("x180")
                    qubit.align()
                    qubit.resonator.measure(common.BASE_OP, amplitude_scale=sc, qua_vars=(I0, Q0))
                    keep("snr", I0, Q0)
                    qubit.resonator.wait(common.DEPLETION_NS // 4)
                    qubit.align()
        with stream_processing():
            n_st.save("n")
            shapes = dict(ref=(REF_SHOTS, 2), t1=(T1_SHOTS, len(T1_DELAYS_US)), stark=(STARK_SHOTS, len(STARK_AMPS), len(STARK_PHASES)),
                          snr=(SNR_SHOTS, len(SNR_AMPS), 2))
            for key, shape in shapes.items():
                streams[key][0].buffer(int(np.prod(shape))).save(f"{key}_I")
                streams[key][1].buffer(int(np.prod(shape))).save(f"{key}_Q")
            streams["spec"][0].buffer(len(spec_freqs), 2).average().save("spec_I")
            streams["spec"][1].buffer(len(spec_freqs), 2).average().save("spec_Q")
    return prog


def estimate(qubit):
    ro = qubit.resonator.operations["readout"].length + qubit.resonator.time_of_flight
    x180 = qubit.xy.operations["x180"].length
    dep = common.DEPLETION_NS
    ns = (REF_SHOTS * 2 * (RESET_NS + x180 + ro + dep)
          + SPEC_REPS * len(SPEC_OFFSETS_MHZ) * 2 * (RESET_NS + x180 + ro + dep)
          + T1_SHOTS * sum(RESET_NS + x180 + t * 1000 + ro + dep for t in T1_DELAYS_US)
          + STARK_SHOTS * len(STARK_AMPS) * len(STARK_PHASES) * (RESET_NS + 2 * x180 + 2 * ro + tc.RING_DOWN_NS + dep)
          + SNR_SHOTS * len(SNR_AMPS) * 2 * (RESET_LONG_NS + x180 + ro + dep))
    return ns * 1e-9, ns * common.SLOPE_MAX * 1e-9


def _shots(data, key, shape):
    return np.reshape(data[f"{key}_I"], shape), np.reshape(data[f"{key}_Q"], shape)


def analyse(data, qubit, out_dir):
    I, Q = _shots(data, "ref", (REF_SHOTS, 2))
    theta, thr, is_e = tc.discriminator(I[:, 0], Q[:, 0], I[:, 1], Q[:, 1])
    p_ref = [float(is_e(I[:, s], Q[:, s]).mean()) for s in (0, 1)]
    contrast = p_ref[1] - p_ref[0]
    report = dict(qubit=qubit.name, theta=theta, threshold=float(thr), ref_e_like=p_ref, contrast=contrast,
                  readout_amplitude=float(qubit.resonator.operations["readout"].amplitude), amp_top=tc.amp_top(qubit),
                  f_q_mhz=float(qubit.f_01 * 1e-6), f_r_mhz=float(qubit.resonator.RF_frequency * 1e-6),
                  readout_length_ns=int(qubit.resonator.operations["readout"].length),
                  strong_length_ns=common.STRONG_NS)

    # B: spectroscopy
    z = np.reshape(data["spec_I"], (len(SPEC_OFFSETS_MHZ), 2)) + 1j * np.reshape(data["spec_Q"], (len(SPEC_OFFSETS_MHZ), 2))
    spec = [tc.fit_notch(SPEC_OFFSETS_MHZ, z[:, s], tc.STRONG_US) for s in (0, 1)]
    usable = all(s["center_err"] < 0.1 for s in spec) and 0.1 < spec[0]["kappa"] < 3 and spec[0]["kappa_err"] < 0.3 * spec[0]["kappa"]
    used = dict(center_g=spec[0]["center"], center_e=spec[1]["center"], kappa=spec[0]["kappa"], kappa_err=spec[0]["kappa_err"],
                two_chi=spec[1]["center"] - spec[0]["center"],
                two_chi_err=float(np.hypot(spec[0]["center_err"], spec[1]["center_err"])), pulse_us=tc.STRONG_US)
    report.update(spectroscopy=dict(g=spec[0], e=spec[1]), used=used, stored_two_chi=float(2 * qubit.chi * 1e-6))

    # C: T1
    I, Q = _shots(data, "t1", (T1_SHOTS, len(T1_DELAYS_US)))
    y = is_e(I, Q).mean(axis=0)
    t1 = tc.exp_fit(T1_DELAYS_US, y, tc.binom_err(y, T1_SHOTS), p_ref[0], tc.binom_err(p_ref[0], REF_SHOTS))
    report["T1"] = dict(t1, delays_us=list(T1_DELAYS_US), e_like=y.tolist())

    # D: ac-Stark Ramsey. c(a) = mean_k P(phase_k) exp(-2 pi i phase_k)
    I, Q = _shots(data, "stark", (STARK_SHOTS, len(STARK_AMPS), len(STARK_PHASES)))
    pe = is_e(I, Q).mean(axis=0)
    rot = np.exp(-2j * np.pi * np.array(STARK_PHASES))
    c = (pe * rot).mean(axis=1)
    sig = np.sqrt(np.sum(tc.binom_err(pe, STARK_SHOTS) ** 2, axis=1) / 2) / len(STARK_PHASES)
    ratio = c / c[0]
    ratio_err = np.sqrt(sig ** 2 + (np.abs(ratio) * sig[0]) ** 2) / abs(c[0])
    ring_us = tc.RING_DOWN_NS * 1e-3
    drive_us = report["strong_length_ns"] * 1e-3          # the Stark drive is the strong pulse, not the readout
    stark = dict(amps=list(STARK_AMPS), visibility=np.abs(ratio).tolist(), phase=np.angle(ratio).tolist(), ratio_err=ratio_err.tolist(),
                 ramsey_contrast_a0=float(2 * abs(c[0])))
    if usable and stark["ramsey_contrast_a0"] > 0.2:
        stark.update(tc.fit_stark(STARK_AMPS[1:], ratio[1:], ratio_err[1:], used["center_g"], used["center_e"], used["kappa"], drive_us, ring_us))
    report["stark"] = stark

    # E: SNR and fidelity of the strong pulse used as a readout
    I, Q = _shots(data, "snr", (SNR_SHOTS, len(SNR_AMPS), 2))
    snr, fid = [], []
    for k in range(len(SNR_AMPS)):
        zg, ze = I[:, k, 0] + 1j * Q[:, k, 0], I[:, k, 1] + 1j * Q[:, k, 1]
        axis = np.mean(ze) - np.mean(zg)
        xg, xe = (zg * np.conj(axis)).real / abs(axis), (ze * np.conj(axis)).real / abs(axis)
        snr.append(float(abs(axis) / (0.5 * (np.std(xg) + np.std(xe)))))
        t = common.balanced_threshold(xg, xe)
        fid.append(float(1 - 0.5 * (np.mean(xg > t) + np.mean(xe <= t))))
    report["snr_vs_power"] = dict(amps=list(SNR_AMPS), snr=snr, fidelity=fid)

    anharm = tc.ANHARM_MHZ.get(qubit.name)
    if anharm is not None and usable:
        g, n_crit = tc.coupling_and_ncrit(report["f_q_mhz"], report["f_r_mhz"] + used["center_g"], used["two_chi"], anharm)
        report.update(g_mhz=g, n_crit=n_crit, anharm_mhz=anharm)

    plt = common.figure()
    fig, ax = plt.subplots(2, 2, figsize=(11, 7.5))
    ff = np.linspace(SPEC_OFFSETS_MHZ[0], SPEC_OFFSETS_MHZ[-1], 400)
    for s, name in enumerate("ge"):
        ax[0, 0].plot(SPEC_OFFSETS_MHZ, np.abs(z[:, s]), "o", ms=3, color=f"C{s}")
        ax[0, 0].plot(ff, np.abs(tc.notch_from(spec[s], ff)), color=f"C{s}", label=f"{name}: {spec[s]['center']:+.3f} MHz, $\\kappa$ {spec[s]['kappa']:.2f}")
    ax[0, 0].set_xlabel("offset from readout frequency (MHz)"); ax[0, 0].set_ylabel("|S| (a.u.)"); ax[0, 0].legend(fontsize=7)
    tt = np.linspace(0, T1_DELAYS_US[-1], 200)
    ax[0, 1].plot(T1_DELAYS_US, y, "o")
    if t1["T"] == t1["T"]:
        ax[0, 1].plot(tt, t1["a"] * np.exp(-tt / t1["T"]) + t1["b"], label=f"$T_1$ = {t1['T']:.0f} $\\pm$ {t1['err']:.0f} $\\mu$s")
    ax[0, 1].set_xlabel("delay ($\\mu$s)"); ax[0, 1].set_ylabel("reads e"); ax[0, 1].legend(fontsize=7)
    a2 = np.array(STARK_AMPS) ** 2
    ax[1, 0].errorbar(a2, np.abs(ratio), yerr=ratio_err, fmt="o", label="visibility")
    ax[1, 0].errorbar(a2, np.unwrap(np.angle(ratio)), yerr=ratio_err / np.maximum(np.abs(ratio), 0.05), fmt="s", label="phase (rad)")
    if "model" in stark:
        m = np.array([complex(*x) for x in stark["model"]])
        ax[1, 0].plot(a2[1:], np.abs(m), "-", color="C0"); ax[1, 0].plot(a2[1:], np.unwrap(np.angle(m)), "-", color="C1")
        ax[1, 0].set_title(f"$\\bar n_g$(x1) = {stark['n_g_x1']:.1f}, $\\bar n_e$(x1) = {stark['n_e_x1']:.1f}", fontsize=9)
    ax[1, 0].set_xlabel("(drive amplitude / readout)$^2$"); ax[1, 0].legend(fontsize=7)
    ax[1, 1].plot(SNR_AMPS, snr, "o-", label="SNR"); ax2 = ax[1, 1].twinx(); ax2.plot(SNR_AMPS, fid, "s-", color="C1", label="fidelity")
    ax[1, 1].set_xlabel("readout amplitude / calibrated"); ax[1, 1].set_ylabel("SNR"); ax2.set_ylabel("assignment fidelity")
    fig.tight_layout(); fig.savefig(out_dir / "calib.png", dpi=150); plt.close(fig)

    if contrast < 0.5:
        report.update(code="STOP_CONTROL", message="prepared g and e are not separated: check the qubit before the other jobs")
    elif not usable:
        report.update(code="SPEC_UNUSABLE", message="the spectroscopy fit is too uncertain; the other jobs need the resonance and kappa")
    else:
        n1 = stark.get("n_g_x1")
        report.update(code="CALIBRATED", message=f"kappa {used['kappa']:.3f} MHz, 2chi {used['two_chi']:+.3f} MHz, T1 {t1['T']:.0f} us"
                      + (f", n_g(x1) {n1:.1f}" if n1 else ", Stark fit not available"))
    return report


def saved(qubit):
    """The newest calibration of this qubit as that run reported it. Its kappa and resonances set the offsets of the threshold job."""
    report = tc.latest_report("trace1_calib", qubit.name)
    if report is None or report.get("code") != "CALIBRATED":
        raise RuntimeError(f"run trace1_calib on {qubit.name} first: the other jobs need its resonance and kappa")
    return report


def latest(qubit):
    """The newest calibration of this qubit for use in an analysis. Runs from before 2026-12-25 were reported with the
    steady-state line, which makes kappa almost twice too large, so they are analysed again here from their raw data."""
    report = saved(qubit)
    if "pulse_us" in report["used"]:
        return report
    path = report["_path"]
    raw = dict(np.load(pathlib.Path(path).parent / "raw.npz", allow_pickle=True))
    report = dict(analyse(raw, qubit, pathlib.Path(tempfile.mkdtemp())), _path=path)
    if report["code"] != "CALIBRATED":
        raise RuntimeError(f"run trace1_calib on {qubit.name} again; {path}, analysed again: {report['message']}")
    return report


if __name__ == "__main__":
    common.run_cli("trace1_calib", build, estimate, analyse, __doc__)
