"""Job 1b: the ac-Stark Ramsey again, at amplitudes small enough to keep the coherence visible.

Job 1 found the coherence gone already at a = 0.06, so its photon number rested on one point. Two drive lengths here:
A  the 2 us pulse of the other jobs at a = 0.008-0.03
B  a 200 ns pulse at a = 0.04-0.16, which puts far fewer photons in for the same amplitude and so avoids the
   smallest DAC amplitudes
Both are fitted with the same two-coherent-state model (trace_common.fit_stark), using kappa and both resonances from
the newest trace1_calib report. Agreement between A and B checks the model and the amplitude scale.
"""
import numpy as np
import common
import trace_common as tc

REF_SHOTS = 300
RESET_NS = 500_000
SHORT_OP, SHORT_NS = "stark_short", 200
AMPS = {"long": (0, 0.008, 0.012, 0.016, 0.02, 0.025, 0.03), "short": (0, 0.04, 0.06, 0.08, 0.1, 0.13, 0.16)}
PHASES = tuple(k / 8 for k in range(8))
SHOTS = 200

_CALIB = {}


def calib(qubit):
    if qubit.name not in _CALIB:
        report = tc.latest_report("trace1_calib", qubit.name)
        if report is None or report.get("code") != "CALIBRATED":
            raise RuntimeError(f"run trace1_calib on {qubit.name} first")
        _CALIB[qubit.name] = report
    return _CALIB[qubit.name]


def add_short(qubit):
    from quam.components.pulses import SquareReadoutPulse
    ro = qubit.resonator.operations["readout"]
    qubit.resonator.operations[SHORT_OP] = SquareReadoutPulse(
        length=SHORT_NS, amplitude=ro.amplitude * common.BASE_SCALE, digital_marker=ro.digital_marker,
        integration_weights_angle=ro.integration_weights_angle)


def build(machine, qubit):
    from qm.qua import program, declare, declare_stream, for_, for_each_, save, align, wait, stream_processing, fixed, frame_rotation_2pi, reset_frame
    common.add_readout_hi(qubit)
    add_short(qubit)
    calib(qubit)
    tc.check_scales(qubit, AMPS["long"] + AMPS["short"])
    xy, rr = qubit.xy.name, qubit.resonator.name
    with program() as prog:
        n = declare(int); sc = declare(fixed); ph = declare(fixed)
        I = declare(fixed); Q = declare(fixed); I0 = declare(fixed); Q0 = declare(fixed)
        n_st = declare_stream()
        st = {k: (declare_stream(), declare_stream()) for k in ("ref", "long", "short")}

        def reset():
            wait(RESET_NS // 4, xy, rr)
            qubit.align()

        def readout(key):
            qubit.align()
            qubit.resonator.measure("readout", qua_vars=(I, Q))
            save(I, st[key][0]); save(Q, st[key][1])
            qubit.resonator.wait(common.DEPLETION_NS // 4)
            qubit.align()

        machine.initialize_qpu(target=qubit)
        align()
        with for_(n, 0, n < REF_SHOTS, n + 1):
            save(n, n_st)
            for prepared in (0, 1):
                reset()
                if prepared:
                    qubit.xy.play("x180")
                readout("ref")
        with for_(n, 0, n < SHOTS, n + 1):
            for key, op in (("long", common.BASE_OP), ("short", SHORT_OP)):
                with for_each_(sc, [a / common.BASE_SCALE for a in AMPS[key]]):
                    with for_each_(ph, list(PHASES)):
                        reset_frame(xy)
                        reset()
                        qubit.xy.play("x90")
                        qubit.align()
                        qubit.resonator.measure(op, amplitude_scale=sc, qua_vars=(I0, Q0))
                        qubit.resonator.wait(tc.RING_DOWN_NS // 4)
                        qubit.align()
                        frame_rotation_2pi(ph, xy)
                        qubit.xy.play("x90")
                        readout(key)
        with stream_processing():
            n_st.save("n")
            st["ref"][0].buffer(REF_SHOTS * 2).save("ref_I"); st["ref"][1].buffer(REF_SHOTS * 2).save("ref_Q")
            for key in ("long", "short"):
                size = SHOTS * len(AMPS[key]) * len(PHASES)
                st[key][0].buffer(size).save(f"{key}_I"); st[key][1].buffer(size).save(f"{key}_Q")
    return prog


def estimate(qubit):
    ro = qubit.resonator.operations["readout"].length + qubit.resonator.time_of_flight
    x180 = qubit.xy.operations["x180"].length
    ns = REF_SHOTS * 2 * (RESET_NS + x180 + ro + common.DEPLETION_NS)
    for key, length in (("long", ro), ("short", SHORT_NS + qubit.resonator.time_of_flight)):
        ns += SHOTS * len(AMPS[key]) * len(PHASES) * (RESET_NS + 2 * x180 + length + tc.RING_DOWN_NS + ro + common.DEPLETION_NS)
    return ns * 1e-9, ns * common.SLOPE_MAX * 1e-9


def analyse(data, qubit, out_dir):
    c = calib(qubit)
    used = c["used"]
    I, Q = np.reshape(data["ref_I"], (REF_SHOTS, 2)), np.reshape(data["ref_Q"], (REF_SHOTS, 2))
    theta, thr, is_e = tc.discriminator(I[:, 0], Q[:, 0], I[:, 1], Q[:, 1])
    contrast = float(is_e(I[:, 1], Q[:, 1]).mean() - is_e(I[:, 0], Q[:, 0]).mean())
    report = dict(qubit=qubit.name, calib_report=c.get("_path"), contrast=contrast, fits={})
    rot = np.exp(-2j * np.pi * np.array(PHASES))
    lengths = {"long": c.get("strong_length_ns", c["readout_length_ns"]) * 1e-3, "short": SHORT_NS * 1e-3}   # Q6 reports: equal
    plt = common.figure()
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    for col, key in enumerate(("long", "short")):
        amps = AMPS[key]
        I = np.reshape(data[f"{key}_I"], (SHOTS, len(amps), len(PHASES)))
        Q = np.reshape(data[f"{key}_Q"], (SHOTS, len(amps), len(PHASES)))
        pe = is_e(I, Q).mean(axis=0)
        cc = (pe * rot).mean(axis=1)
        sig = np.sqrt(np.sum(tc.binom_err(pe, SHOTS) ** 2, axis=1) / 2) / len(PHASES)
        ratio = cc / cc[0]
        err = np.sqrt(sig ** 2 + (np.abs(ratio) * sig[0]) ** 2) / abs(cc[0])
        fit = tc.fit_stark(amps[1:], ratio[1:], err[1:], used["center_g"], used["center_e"], used["kappa"], lengths[key], tc.RING_DOWN_NS * 1e-3)
        report["fits"][key] = dict(fit, amps=list(amps), visibility=np.abs(ratio).tolist(), phase=np.angle(ratio).tolist(),
                                   ratio_err=err.tolist(), ramsey_contrast_a0=float(2 * abs(cc[0])))
        a2 = np.array(amps) ** 2
        m = np.array([complex(*x) for x in fit["model"]])
        ax[col].errorbar(a2, np.abs(ratio), yerr=err, fmt="o", label="visibility")
        ax[col].errorbar(a2, np.angle(ratio), yerr=err / np.maximum(np.abs(ratio), 0.05), fmt="s", label="phase (rad)")
        ax[col].plot(a2[1:], np.abs(m), "-", color="C0"); ax[col].plot(a2[1:], np.angle(m), "-", color="C1")
        ax[col].set_title(f"{key} ({lengths[key] * 1e3:.0f} ns): $\\bar n_g$(x1) = {fit['n_g_x1']:.0f} $\\pm$ {100 * fit['n_g_x1_rel_err']:.0f}%, "
                          f"$\\chi^2$/dof {fit['chi2']:.1f}/{fit['dof']}", fontsize=9)
        ax[col].set_xlabel("(drive amplitude / readout)$^2$"); ax[col].legend(fontsize=7)
    fig.tight_layout(); fig.savefig(out_dir / "stark.png", dpi=150); plt.close(fig)
    L, S = report["fits"]["long"], report["fits"]["short"]
    ratio_ls = L["n_g_x1"] / S["n_g_x1"]
    rel = float(np.hypot(L["n_g_x1_rel_err"], S["n_g_x1_rel_err"]))
    report.update(n_g_x1_long=L["n_g_x1"], n_g_x1_short=S["n_g_x1"], long_over_short=float(ratio_ls), long_over_short_rel_err=rel)
    if contrast < 0.5:
        report.update(code="STOP_CONTROL", message="prepared g and e are not separated")
    else:
        report.update(code="MEASURED", message=f"n_g(x1): 2 us {L['n_g_x1']:.0f} +- {100 * L['n_g_x1_rel_err']:.0f}%, "
                      f"200 ns {S['n_g_x1']:.0f} +- {100 * S['n_g_x1_rel_err']:.0f}%; ratio {ratio_ls:.2f} +- {rel * ratio_ls:.2f}")
    return report


if __name__ == "__main__":
    common.run_cli("trace1b_stark", build, estimate, analyse, __doc__)
