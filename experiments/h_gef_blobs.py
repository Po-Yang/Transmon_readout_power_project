"""Test H: g, e, f IQ blobs on Q6, and where the signal left by a strong pulse sits among them.

The sequences follow Qfort nodes 12a, 12b and 13, with these changes: a qubit.align() after every drive pulse,
no state update, and the Q6 XY LO at 5.0 GHz inside this job so the e-f frequency stays well inside the IF range.
Nothing is saved to the state.

Job 1  e-f spectroscopy. x180, a short e-f probe, then x180 again, so e goes back to g while f stays put.
Job 2  e-f Rabi at the line and on either side of it.
Job 3  Blobs: g, e, f, f with e removed, f after waits, and the residual after x6.8 at three delays.

    cd qolab-start
    .venv/bin/python ../final_project_tests/experiments/h_gef_blobs.py                 # no token
    .venv/bin/python ../final_project_tests/experiments/h_gef_blobs.py --execute       # spends token
"""
import argparse, dataclasses, datetime, json
import numpy as np
import common

QUBIT = "Q6"
XY_LO_HZ = 5.0e9
TOKEN_CAP_S = 60
JOB_TIMEOUT_S = 20
RESET_NS = 500_000
RESET_LONG_NS = 1_000_000
RING_DOWN_NS = 3000

PROBE_OP, EF_OP = "ef_probe", "EF_x180"
PROBE_NS = 100
ANHARM_MHZ = np.arange(150, 351, 4.0)
N_SPEC = 100
MIN_LINE_Z = 5.0

RABI_OFFSETS_MHZ = (-2.5, 0.0, 2.5)
RABI_SCALES = np.linspace(0, 1.4, 15)
N_RABI = 100
MIN_RABI_FRACTION = 0.3          # of the g-e blob separation

N_BLOB = 500
N_DELAY = 300
RESIDUAL_AMP = 6.8
RESIDUAL_DELAYS_US = (3, 30, 100)
F_DELAYS_US = (30, 100, 200)


def prepare(qubit):
    """In memory only: XY LO at 5.0 GHz, the strong readout pulse, an e-f probe and an e-f pi pulse."""
    qubit.xy.opx_output.upconverter_frequency = XY_LO_HZ
    common.add_readout_hi(qubit)
    x180 = qubit.xy.operations["x180"]
    from quam.components.pulses import SquarePulse
    # e-f Rabi is about sqrt(2) faster than g-e
    qubit.xy.operations[PROBE_OP] = SquarePulse(length=PROBE_NS, amplitude=x180.amplitude * x180.length / 2 / PROBE_NS / np.sqrt(2), axis_angle=0)
    qubit.xy.operations[EF_OP] = dataclasses.replace(x180, alpha=0.0)


def load(qubit_name=QUBIT):
    machine, qubit = common.load_machine(qubit_name)
    prepare(qubit)
    return machine, qubit


def ef_if(qubit, anharm_mhz):
    return int(qubit.xy.intermediate_frequency - anharm_mhz * 1e6)


def _reset(qubit, reset_ns):
    from qm.qua import wait
    wait(reset_ns // 4, qubit.xy.name, qubit.resonator.name)
    qubit.align()


def _to_f(qubit, f_if, scale=None):
    """x180, then the e-f pulse. With scale None, the short probe at full strength."""
    from qm.qua import update_frequency
    if0 = int(qubit.xy.intermediate_frequency)
    update_frequency(qubit.xy.name, if0)
    qubit.xy.play("x180")
    update_frequency(qubit.xy.name, f_if)
    if scale is None:
        qubit.xy.play(PROBE_OP)
    else:
        qubit.xy.play(EF_OP, amplitude_scale=scale)
    update_frequency(qubit.xy.name, if0)
    qubit.align()


# ---------------- programs -----------------------------------------------------------------------
def spec_program(machine, qubit):
    from qm.qua import program, declare, declare_stream, for_, for_each_, save, align, stream_processing, fixed, update_frequency
    freqs = [ef_if(qubit, a) for a in ANHARM_MHZ]
    if0 = int(qubit.xy.intermediate_frequency)
    with program() as prog:
        n = declare(int); f = declare(int); I = declare(fixed); Q = declare(fixed)
        n_st = declare_stream(); I_st = declare_stream(); Q_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        align()
        with for_(n, 0, n < N_SPEC, n + 1):
            save(n, n_st)
            with for_each_(f, freqs):
                _reset(qubit, RESET_NS)
                _to_f_var(qubit, f, if0, None)
                qubit.xy.play("x180")                    # e goes back to g, f stays
                qubit.align()
                qubit.resonator.measure("readout", qua_vars=(I, Q))
                save(I, I_st); save(Q, Q_st)
                qubit.resonator.wait(common.DEPLETION_NS // 4)
                qubit.align()
        with stream_processing():
            n_st.save("n")
            I_st.buffer(len(freqs)).average().save("I")
            Q_st.buffer(len(freqs)).average().save("Q")
    return prog


def _to_f_var(qubit, f, if0, scale):
    """The same as _to_f, for a frequency held in a QUA variable."""
    from qm.qua import update_frequency
    update_frequency(qubit.xy.name, if0)
    qubit.xy.play("x180")
    update_frequency(qubit.xy.name, f)
    if scale is None:
        qubit.xy.play(PROBE_OP)
    else:
        qubit.xy.play(EF_OP, amplitude_scale=scale)
    update_frequency(qubit.xy.name, if0)
    qubit.align()


def check_xy(qubit, scale):
    """The scaled e-f pulse must stay inside the output range (q2's x180 is 0.80, Q6's was 0.09)."""
    peak = abs(qubit.xy.operations["x180"].amplitude) * float(scale)
    assert peak < 0.99, f"xy amplitude {peak:.2f} at scale {scale}: past the output range"


def rabi_program(machine, qubit, anharm_mhz):
    from qm.qua import program, declare, declare_stream, for_, for_each_, save, align, stream_processing, fixed
    check_xy(qubit, max(RABI_SCALES))
    freqs = [ef_if(qubit, anharm_mhz + d) for d in RABI_OFFSETS_MHZ]
    if0 = int(qubit.xy.intermediate_frequency)
    with program() as prog:
        n = declare(int); f = declare(int); a = declare(fixed); I = declare(fixed); Q = declare(fixed)
        n_st = declare_stream(); I_st = declare_stream(); Q_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        align()
        with for_(n, 0, n < N_RABI, n + 1):
            save(n, n_st)
            with for_each_(f, freqs):
                with for_each_(a, [float(s) for s in RABI_SCALES]):
                    _reset(qubit, RESET_NS)
                    _to_f_var(qubit, f, if0, a)
                    qubit.xy.play("x180")
                    qubit.align()
                    qubit.resonator.measure("readout", qua_vars=(I, Q))
                    save(I, I_st); save(Q, Q_st)
                    qubit.resonator.wait(common.DEPLETION_NS // 4)
                    qubit.align()
        with stream_processing():
            n_st.save("n")
            I_st.buffer(len(freqs), len(RABI_SCALES)).average().save("I")
            Q_st.buffer(len(freqs), len(RABI_SCALES)).average().save("Q")
    return prog


def blob_table():
    """label, shots, reset ns, wait ns before readout."""
    rows = [("g", N_BLOB, RESET_LONG_NS, 16), ("e", N_BLOB, RESET_LONG_NS, 16), ("f", N_BLOB, RESET_LONG_NS, 16), ("f_clean", N_BLOB, RESET_LONG_NS, 16)]
    rows += [(("f_after", t), N_DELAY, RESET_LONG_NS, t * 1000) for t in F_DELAYS_US]
    rows += [(("residual", t), N_BLOB, RESET_LONG_NS, t * 1000) for t in RESIDUAL_DELAYS_US]
    return rows


def blob_program(machine, qubit, anharm_mhz, a_pi):
    from qm.qua import program, declare, declare_stream, for_, save, align, stream_processing, fixed
    f_if = ef_if(qubit, anharm_mhz)
    rows = blob_table()
    total = sum(r[1] for r in rows)
    with program() as prog:
        n = declare(int); I0 = declare(fixed); Q0 = declare(fixed); I = declare(fixed); Q = declare(fixed)
        n_st = declare_stream(); I_st = declare_stream(); Q_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        align()
        for label, shots, reset_ns, wait_ns in rows:
            kind = label if isinstance(label, str) else label[0]
            with for_(n, 0, n < shots, n + 1):
                save(n, n_st)
                _reset(qubit, reset_ns)
                if kind == "e":
                    qubit.xy.play("x180")
                elif kind in ("f", "f_clean", "f_after"):
                    _to_f(qubit, f_if, a_pi)
                    if kind == "f_clean":
                        qubit.xy.play("x180")            # what stayed in e goes to g, and is easy to set aside
                elif kind == "residual":
                    qubit.resonator.measure(common.BASE_OP, amplitude_scale=RESIDUAL_AMP / common.BASE_SCALE, qua_vars=(I0, Q0))
                qubit.align()
                qubit.resonator.wait(wait_ns // 4)
                qubit.resonator.measure("readout", qua_vars=(I, Q))
                save(I, I_st); save(Q, Q_st)
                qubit.resonator.wait(common.DEPLETION_NS // 4)
                qubit.align()
        with stream_processing():
            n_st.save("n")
            I_st.buffer(total).save("I")
            Q_st.buffer(total).save("Q")
    return prog


def estimate(qubit):
    """Pulse seconds for each job, nominal."""
    ro = qubit.resonator.operations["readout"].length + qubit.resonator.time_of_flight
    x180 = qubit.xy.operations["x180"].length
    spec = len(ANHARM_MHZ) * N_SPEC * (RESET_NS + 2 * x180 + PROBE_NS + ro + common.DEPLETION_NS)
    rabi = len(RABI_OFFSETS_MHZ) * len(RABI_SCALES) * N_RABI * (RESET_NS + 3 * x180 + ro + common.DEPLETION_NS)
    blobs = sum(s * (r + w + 3 * x180 + 2 * ro + RING_DOWN_NS + common.DEPLETION_NS) for _, s, r, w in blob_table())
    return [v * 1e-9 for v in (spec, rabi, blobs)]


# ---------------- analysis -------------------------------------------------------------------------
def find_line(I, Q):
    z = np.ravel(I) + 1j * np.ravel(Q)
    d = np.abs(z - np.median(z.real) - 1j * np.median(z.imag))
    noise = 1.4826 * np.median(np.abs(d - np.median(d)))
    k = int(np.argmax(d))
    score = float((d[k] - np.median(d)) / max(noise, 1e-12))
    near = np.abs(ANHARM_MHZ - ANHARM_MHZ[k]) <= 8
    w = np.maximum(d[near] - np.median(d), 0)
    center = float(np.sum(w * ANHARM_MHZ[near]) / np.sum(w)) if np.sum(w) > 0 else float(ANHARM_MHZ[k])
    return dict(anharm_mhz=center, score=score, found=bool(score >= MIN_LINE_Z), distance=d.tolist())


def fit_rabi(I, Q):
    from scipy.optimize import curve_fit
    z = np.reshape(I, (len(RABI_OFFSETS_MHZ), len(RABI_SCALES))) + 1j * np.reshape(Q, (len(RABI_OFFSETS_MHZ), len(RABI_SCALES)))
    fits = []
    for j in range(len(RABI_OFFSETS_MHZ)):
        d = np.abs(z[j] - z[j, 0])
        f = lambda a, A, a_pi, b: A * np.sin(np.pi * a / (2 * a_pi)) ** 2 + b
        try:
            popt, _ = curve_fit(f, RABI_SCALES, d, p0=[max(d.max(), 1e-6), 0.7, 0.0], bounds=([0, 0.2, -1], [1, 1.9, 1]), maxfev=5000)
            fits.append(dict(offset_mhz=RABI_OFFSETS_MHZ[j], contrast=float(popt[0]), a_pi=float(popt[1])))
        except RuntimeError:
            fits.append(dict(offset_mhz=RABI_OFFSETS_MHZ[j], contrast=0.0, a_pi=0.7))
    return fits, np.abs(z - z[:, :1]).tolist()


def analyse_blobs(I, Q, out_dir):
    rows = blob_table()
    edges = np.cumsum([0] + [r[1] for r in rows])
    z = (np.ravel(I) + 1j * np.ravel(Q)) * 1e3
    assert len(z) == edges[-1], (len(z), edges[-1])
    data = {r[0]: z[edges[k]:edges[k + 1]] for k, r in enumerate(rows)}
    median = lambda c: complex(np.median(c.real), np.median(c.imag))

    def boot_err(c, n=200, seed=0):
        rng = np.random.default_rng(seed)
        return float(np.std([abs(median(rng.choice(c, len(c))) - median(c)) for _ in range(n)]) + 1e-6)

    centers = {str(k): median(v) for k, v in data.items()}
    cg, ce = median(data["g"]), median(data["e"])
    sigma = float(np.mean([1.4826 * np.median(np.abs(data["g"].real - cg.real)), 1.4826 * np.median(np.abs(data["g"].imag - cg.imag))]))
    # every cluster is taken from the shots away from g, so f, e and the residual are compared alike
    away_from_g = lambda c: c[np.abs(c - cg) > np.abs(ce - cg) / 2]
    # f_clean: x180 after the e-f pulse sends what stayed in e to g, so the shots away from g are f
    clean = data["f_clean"]
    away = away_from_g(clean)
    f_fraction = float(len(away) / len(clean))
    f_pool = away if len(away) >= 50 else data["f"]
    e_pool = away_from_g(data["e"])
    res_pool = away_from_g(np.concatenate([data[("residual", t)] for t in RESIDUAL_DELAYS_US[:2]]))
    cf, cr, ce_clean = median(f_pool), median(res_pool), median(e_pool)
    err_r, err_f, err_e = boot_err(res_pool), boot_err(f_pool), boot_err(e_pool)
    to_f, to_e = abs(cr - cf), abs(cr - ce_clean)
    z_f, z_e = to_f / np.hypot(err_r, err_f), to_e / np.hypot(err_r, err_e)
    sep_ef = abs(cf - ce_clean) / sigma

    def classify(c):
        d = np.abs(c[:, None] - np.array([cg, ce, cf])[None, :])
        k = np.argmin(d, axis=1)
        return [float(np.mean(k == i)) for i in range(3)]

    conf = {str(k): classify(v) for k, v in data.items()}
    plt = common.figure()
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    for key, color in (("g", "C0"), ("e", "C1"), ("f", "C2"), (("residual", RESIDUAL_DELAYS_US[1]), "C3")):
        axes[0].plot(data[key].real, data[key].imag, ".", ms=1.5, color=color, label=str(key))
    for name, c in (("g", cg), ("e", ce), ("f", cf), ("residual", cr)):
        axes[0].plot(c.real, c.imag, "k+", ms=12); axes[0].annotate(name, (c.real, c.imag))
    axes[0].set_xlabel("I (demod units x 1e3)"); axes[0].set_ylabel("Q"); axes[0].legend(markerscale=6, fontsize=7)
    for t, marker in zip(RESIDUAL_DELAYS_US, "os^"):
        c = median(data[("residual", t)])
        axes[1].plot(c.real, c.imag, marker, label=f"residual {t} us")
    for t, marker in zip(F_DELAYS_US, "vPX"):
        c = median(data[("f_after", t)])
        axes[1].plot(c.real, c.imag, marker, mfc="none", label=f"f after {t} us")
    for name, c in (("g", cg), ("e", ce), ("f", cf)):
        axes[1].plot(c.real, c.imag, "k*"); axes[1].annotate(name, (c.real, c.imag))
    axes[1].set_xlabel("I (x 1e3)"); axes[1].set_ylabel("Q"); axes[1].legend(fontsize=7)
    fig.tight_layout(); fig.savefig(out_dir / "gef_blobs.png", dpi=150); plt.close(fig)

    cplx = lambda c: [float(c.real), float(c.imag)]
    report = dict(sigma=sigma, centers={k: cplx(v) for k, v in centers.items()}, f_center=cplx(cf), residual_center=cplx(cr), f_clean_fraction=f_fraction,
                  ge_sep_sigma=float(abs(ce - cg) / sigma), ef_sep_sigma=float(sep_ef), residual_to_f=float(to_f), residual_to_e=float(to_e), z_residual_f=float(z_f), z_residual_e=float(z_e),
                  classified_as_g_e_f=conf)
    if abs(ce - cg) / sigma < 1.5:
        report.update(code="STOP_CONTROL", message="g and e are not separated: check the qubit or the program")
    elif f_fraction < 0.3:
        report.update(code="F_NOT_PREPARED", message="too few f_clean shots stayed away from g: the e-f pulse is not working")
    elif sep_ef < 0.5:
        report.update(code="F_NOT_RESOLVED", message="f and e sit too close at this readout to place the residual")
    elif to_f <= 0.25 * sigma or (z_f < 3 and to_f < to_e):
        report.update(code="RESIDUAL_AT_F", message="the residual sits at the f blob")
    elif to_e <= 0.25 * sigma or z_e < 3:
        report.update(code="RESIDUAL_AT_E", message="the residual cannot be told apart from e")
    else:
        report.update(code="RESIDUAL_OFF_ALL", message="the residual is at neither e nor f: a higher level or a change in the readout response")
    return report


def run_all(machine, qubit, runner, out_dir, anharm=None, a_pi=None):
    """Each job runs only if the last one worked. Passing anharm or a_pi skips the job that would find it."""
    report = {}
    if anharm is None:
        data = runner(spec_program(machine, qubit))
        np.savez(out_dir / "job1_spec.npz", **data)
        line = find_line(data["I"], data["Q"])
        report["spec"] = line
        if not line["found"]:
            report.update(code="NO_EF_LINE", message=f"no e-f line between {ANHARM_MHZ[0]:.0f} and {ANHARM_MHZ[-1]:.0f} MHz")
            return report
        anharm = line["anharm_mhz"]
    report["anharm_used_mhz"] = anharm
    if a_pi is None:
        data = runner(rabi_program(machine, qubit, anharm))
        np.savez(out_dir / "job2_rabi.npz", **data)
        fits, curves = fit_rabi(data["I"], data["Q"])
        best = max(fits, key=lambda g: g["contrast"])
        report["rabi"] = dict(fits=fits, best=best)
        anharm += best["offset_mhz"]
        a_pi = best["a_pi"]
        report["anharm_used_mhz"] = anharm
    report["a_pi_used"] = a_pi
    data = runner(blob_program(machine, qubit, anharm, a_pi))
    np.savez(out_dir / "job3_blobs.npz", **data)
    report.update(analyse_blobs(data["I"], data["Q"], out_dir))
    return report


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--execute", action="store_true", help="submit to the machine and spend the shared token")
    ap.add_argument("--anharm-mhz", type=float, default=None, help="skip job 1 with this value")
    ap.add_argument("--a-pi", type=float, default=None, help="skip job 2 with this amplitude scale")
    ap.add_argument("--qubit", default=QUBIT)
    args = ap.parse_args()
    before = common.fingerprint()
    machine, qubit = load(args.qubit)
    from qm import generate_qua_script
    config = machine.generate_config()
    out = common.out_root(qubit.name) / "h_gef_blobs"
    out.mkdir(parents=True, exist_ok=True)
    guess = args.anharm_mhz or 250.0
    for name, prog in (("spec", spec_program(machine, qubit)), ("rabi", rabi_program(machine, qubit, guess)), ("blobs", blob_program(machine, qubit, guess, args.a_pi or 0.7))):
        (out / f"dry_run_{name}.py").write_text(generate_qua_script(prog, config))
    pulses = estimate(qubit)
    n_jobs = 3 - bool(args.anharm_mhz) - bool(args.a_pi)
    used = pulses[3 - n_jobs:]
    low, high = sum(used) + n_jobs * common.OVERHEAD_S[0], sum(used) * common.SLOPE_MAX + n_jobs * common.OVERHEAD_S[1]
    ledger = common.ledger_file(out, machine)
    print(f"\nh_gef_blobs: {qubit.name}, XY LO {XY_LO_HZ / 1e9:.1f} GHz in this job, IF {qubit.xy.intermediate_frequency / 1e6:.1f} MHz, e-f IF {ef_if(qubit, ANHARM_MHZ[0]) / 1e6:.0f} to {ef_if(qubit, ANHARM_MHZ[-1]) / 1e6:.0f} MHz")
    print(f"TOKEN  {n_jobs} jobs, pulses {[round(p, 1) for p in used]} s, total {low:.1f}-{high:.1f} s, cap {TOKEN_CAP_S} s, spent on this test {common.ledger_spent(common.read_ledger(ledger)):.1f} s")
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
        (run_dir / "report.json").write_text(json.dumps(report, indent=1))
        print(json.dumps({k: v for k, v in report.items() if k not in ("centers", "classified_as_g_e_f") and not isinstance(v, list)}, indent=1, default=str)[:3000])
        print(f"\n{report['code']}: {report['message']}")
    assert common.fingerprint() == before, "state or wiring changed"
    print("state.json and wiring.json unchanged")


if __name__ == "__main__":
    main()
