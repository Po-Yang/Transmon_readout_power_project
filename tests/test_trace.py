"""Offline checks of the four trace jobs: the real QUA programs and analyses, synthetic data with a known truth, sockets disabled."""
import pathlib, socket, sys, tempfile
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))


def _no_network(self, *a):
    raise AssertionError("network call during an offline test")


socket.socket.connect = _no_network

import common
import driven_resonator as dr
import trace_common as tc
import trace1_calib as j1
import trace2_thresholds as j2
import trace3_residual as j3
import trace4_rivals as j4

B, H = 0.06, 0.90                      # e-like fraction of prepared g and of anything above g
QUBIT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--qubit=")), common.DEFAULT_QUBIT)
TRUTH = dict(center_g=0.08, two_chi=-0.49, kappa=0.31, tau=0.45, T1={"Q6": 80.0, "q2": 51.0}[QUBIT], n1=20.0, sign=1)
PULSE_US = 2.0                         # probe and strong pulses; n1 is the photon number such a pulse reaches at a = 1


def tmp():
    return pathlib.Path(tempfile.mkdtemp())


def shots(rng, p, n):
    excited = rng.random(n) < p
    return 2.84e-4 + excited * 3.2e-4 + rng.normal(0, 6e-5, n), rng.normal(0, 6e-5, n)


def line(f, center, kappa=TRUTH["kappa"], depth=0.7):
    return dr.probe_line(f, 1e-4 * np.exp(0.3j), TRUTH["tau"], depth, 0.1, center, kappa, PULSE_US)


def fake_calib(seed=0):
    rng = np.random.default_rng(seed)
    cg, ce, kap = TRUTH["center_g"], TRUTH["center_g"] + TRUTH["two_chi"], TRUTH["kappa"]
    d = {}
    I, Q = np.zeros((j1.REF_SHOTS, 2)), np.zeros((j1.REF_SHOTS, 2))
    for s, p in enumerate((B, H)):
        I[:, s], Q[:, s] = shots(rng, p, j1.REF_SHOTS)
    d["ref_I"], d["ref_Q"] = I.ravel(), Q.ravel()
    z = np.stack([line(j1.SPEC_OFFSETS_MHZ, c) for c in (cg, ce)], axis=1)
    z += rng.normal(0, 1e-6, z.shape) + 1j * rng.normal(0, 1e-6, z.shape)
    d["spec_I"], d["spec_Q"] = z.real, z.imag
    p = B + (H - B) * np.exp(-np.array(j1.T1_DELAYS_US) / TRUTH["T1"])
    I, Q = zip(*[shots(rng, pk, j1.T1_SHOTS) for pk in p])
    d["t1_I"], d["t1_Q"] = np.array(I).T.ravel(), np.array(Q).T.ravel()
    eps1 = np.sqrt(TRUTH["n1"] / dr.largest_photon_number(1.0, cg, kap, PULSE_US))
    I = np.zeros((j1.STARK_SHOTS, len(j1.STARK_AMPS), len(j1.STARK_PHASES))); Q = np.zeros_like(I)
    for i, a in enumerate(j1.STARK_AMPS):
        th, D = tc.stark_phase_and_dephasing(eps1 * a, cg, ce, kap, 2.0, tc.RING_DOWN_NS * 1e-3)
        r = np.exp(-D + TRUTH["sign"] * 1j * th) * np.exp(0.4j)        # 0.4 rad of ordinary detuning, common to all a
        for k, ph in enumerate(j1.STARK_PHASES):
            pk = B + (H - B) * (1 + 0.9 * (r * np.exp(2j * np.pi * ph)).real) / 2
            I[:, i, k], Q[:, i, k] = shots(rng, pk, j1.STARK_SHOTS)
    d["stark_I"], d["stark_Q"] = I.ravel(), Q.ravel()
    I = np.zeros((j1.SNR_SHOTS, len(j1.SNR_AMPS), 2)); Q = np.zeros_like(I)
    for i, a in enumerate(j1.SNR_AMPS):
        pumped = 1 - np.exp(-(a / 1.6) ** 4)
        for s in (0, 1):
            exc = rng.random(j1.SNR_SHOTS) < (pumped if s == 0 else 0.9)
            I[:, i, s] = a * 1e-4 * exc + rng.normal(0, 4e-5, j1.SNR_SHOTS)
            Q[:, i, s] = rng.normal(0, 4e-5, j1.SNR_SHOTS)
    d["snr_I"], d["snr_Q"] = I.ravel(), Q.ravel()
    return d, eps1


def fake_thresholds(qubit, eps1, n_th=40.0, shift=0.1, seed=0, flat=False):
    rng = np.random.default_rng(seed)
    I, Q = [], []
    for key, x, a, prep, n, wait_us in j2.rows(qubit):
        if isinstance(key, tuple) and key[0] == "t1":
            p = B + (H - B) * np.exp(-wait_us / TRUTH["T1"])
        elif prep:
            p = H
        elif a == 0:
            p = B
        else:
            nn = dr.largest_photon_number(eps1 * a, 0.0 if flat else x - TRUTH["center_g"] - shift, TRUTH["kappa"], PULSE_US)
            p = B + 0.85 * (1 - np.exp(-(nn / n_th) ** 3))
        i, q = shots(rng, p, n)
        I.append(i); Q.append(q)
    return dict(I=np.concatenate(I), Q=np.concatenate(Q))


def residual_truth(kind, a, t, top):
    """(p_g, p_e) at delay t."""
    R0 = {1.5: 0.2, 2.2: 0.55, 3.3: 0.8}.get(a, 0.9)
    if kind == "dark":
        return 1 - R0 * np.exp(-t / 210), 0.0
    p = tc.cascade_populations([t], 6, TRUTH["T1"])[:, 0]
    return 1 - R0 * (1 - p[0]), R0 * p[1]


def fake_residual(qubit, kind, seed=0):
    rng = np.random.default_rng(seed)
    top = tc.amp_top(qubit)
    I, Q = [], []
    for key, a, t, pi, prep, n, _ in j3.rows(qubit):
        if isinstance(key, tuple) and key[0] == "t1":
            p = B + (H - B) * np.exp(-t / TRUTH["T1"])
        elif a == 0:
            p = H if prep else B
        else:
            p_g, p_e = residual_truth(kind, a, t, top)
            p = B * p_g + H * (1 - p_g) if not pi else B * p_e + H * (1 - p_e)
        i, q = shots(rng, p, n)
        I.append(i); Q.append(q)
    return dict(I=np.concatenate(I), Q=np.concatenate(Q))


def fake_rivals(kind, seed=0):
    rng = np.random.default_rng(seed)
    f = j4.PROBE_OFFSETS_MHZ
    cg, ce = TRUTH["center_g"], TRUTH["center_g"] + TRUTH["two_chi"]
    z = []
    for name, prep, strong, t in j4.CONDITIONS:
        if not strong:
            z.append(line(f, ce if prep else cg))
        elif kind == "population":
            px = 0.8 * np.exp(-t / 210)
            z.append((1 - px) * line(f, cg) + px * line(f, -1.0))
        else:
            s = np.exp(-t / 210)
            z.append(line(f, cg + 0.3 * s, kappa=TRUTH["kappa"] * (1 + 0.5 * s)))
    z = np.array(z) + rng.normal(0, 1e-6, (len(j4.CONDITIONS), len(f))) + 1j * rng.normal(0, 1e-6, (len(j4.CONDITIONS), len(f)))
    zg, ze = (2.84e-4 + 1j * 0.1e-4), (6.04e-4 + 1j * 0.3e-4)
    pe = np.concatenate(([0.0], 0.95 * np.exp(-np.array(j4.T1_DELAYS_US) / TRUTH["T1"])))
    zt = zg + pe * (ze - zg) + rng.normal(0, 4e-6, len(pe)) + 1j * rng.normal(0, 4e-6, len(pe))
    return dict(I=z.real, Q=z.imag, t1_I=zt.real, t1_Q=zt.imag)


def main():
    before = common.fingerprint()
    from qm import generate_qua_script
    machine, qubit = common.load_machine(QUBIT)
    print(f"power limit: x{tc.amp_top(qubit)} = {tc.peak_dbm(qubit, tc.amp_top(qubit)):.2f} dBm")

    print("job 1, calibrations")
    d, eps1 = fake_calib()
    r1 = j1.analyse(d, qubit, tmp())
    u, st = r1["used"], r1["stark"]
    print(f"  {r1['code']}: kappa {u['kappa']:.3f} ({TRUTH['kappa']}), 2chi {u['two_chi']:+.3f} ({TRUTH['two_chi']}), centre g {u['center_g']:+.3f} (+0.080), "
          f"T1 {r1['T1']['T']:.0f} us ({TRUTH['T1']:.0f}), n_g(x1) {st.get('n_g_x1', float('nan')):.1f} +- {st.get('n_g_x1_rel_err', 0) * 100:.0f}% (20), "
          f"n_crit {r1.get('n_crit', float('nan')):.0f}, g {r1.get('g_mhz', float('nan')):.1f} MHz")
    assert r1["code"] == "CALIBRATED", r1["message"]
    g_fit = r1["spectroscopy"]["g"]
    assert abs(g_fit["kappa"] - TRUTH["kappa"]) < 4 * g_fit["kappa_err"] < 0.1 and abs(g_fit["center"] - 0.08) < 4 * g_fit["center_err"] < 0.05
    assert abs(u["two_chi"] - TRUTH["two_chi"]) < 4 * u["two_chi_err"] < 0.06
    z_g = (d["spec_I"] + 1j * d["spec_Q"])[:, 0]
    wide = tc.fit_notch(j1.SPEC_OFFSETS_MHZ, z_g, None)["kappa"]
    print(f"  the same |g> line fitted as a steady state gives kappa {wide:.2f}: the error of the first analysis")
    assert wide > 1.4 * TRUTH["kappa"]
    assert abs(r1["T1"]["T"] - TRUTH["T1"]) < 0.25 * TRUTH["T1"]
    assert abs(np.log(st["n_g_x1"] / 20)) < 0.3, st["n_g_x1"]
    print(f"  SNR vs amplitude {np.round(r1['snr_vs_power']['snr'], 1).tolist()}, fidelity {np.round(r1['snr_vs_power']['fidelity'], 2).tolist()}")
    r1["_path"] = "fake"
    real_latest = tc.latest_report
    fakes = {"trace1_calib": r1}
    tc.latest_report = lambda name, q: fakes.get(name)
    j2._CALIB.clear()

    config = machine.generate_config()
    for name, job in (("trace1_calib", j1), ("trace2_thresholds", j2), ("trace3_residual", j3), ("trace4_rivals", j4)):
        prog = job.build(machine, qubit)
        lines = len(generate_qua_script(prog, config).splitlines())
        nominal, upper = job.estimate(qubit)
        high = upper + common.OVERHEAD_S[1]
        assert high < common.JOB_TIMEOUT_S, (name, high)
        print(f"  {name}: built ({lines} lines), pulses {nominal:.1f}-{upper:.1f} s, at most {high:.1f} s with overhead")

    print("job 2, thresholds")
    r2 = j2.analyse(fake_thresholds(qubit, eps1), qubit, tmp())
    fx, fr = r2["fit_kappa_fixed"], r2["fit_kappa_free"]
    print(f"  {r2['code']}: {r2['message']}")
    print(f"  T1 in job 2: {r2['T1']['T']:.0f} +- {r2['T1']['err']:.0f} us ({TRUTH['T1']:.0f})")
    assert abs(r2["T1"]["T"] - TRUTH["T1"]) < 3 * r2["T1"]["err"] + 5
    n_cross = 40 * (-np.log(1 - 0.25 / 0.85)) ** (1 / 3)
    n_fit = float(tc.photons(r1["stark"]["eps1"] * 10 ** (fx["y0_db"] / 20), 0.0, u["kappa"], PULSE_US))
    print(f"  centre shift {r2['center_shift_mhz']:+.3f} MHz (+0.100), free kappa {fr['kappa']:.2f} ({TRUTH['kappa']}), photons at threshold {n_fit:.0f} "
          f"({n_cross:.0f}), margin {r2['margin_db_at_readout']:.1f} dB")
    assert r2["code"] == "MEASURED" and abs(r2["center_shift_mhz"] - 0.1) < 0.05 and abs(fr["kappa"] - TRUTH["kappa"]) < 0.08
    assert abs(np.log(n_fit / n_cross)) < 0.3, n_fit
    assert fx["chi2"] / fx["dof"] < 3 and fx["chi2_flat"] / fx["dof_flat"] > 10 * fx["chi2"] / fx["dof"]
    r2f = j2.analyse(fake_thresholds(qubit, eps1, flat=True), qubit, tmp())
    ff = r2f.get("fit_kappa_fixed")
    print(f"  line-heating truth: {r2f['code']}, photon model chi2/dof {ff['chi2'] / ff['dof']:.1f} vs flat {ff['chi2_flat'] / ff['dof_flat']:.1f}")
    assert ff["chi2"] / ff["dof"] > 3 * max(ff["chi2_flat"] / ff["dof_flat"], 0.3)

    print("job 3, residual")
    top = str(tc.amp_top(qubit))
    rd = j3.analyse(fake_residual(qubit, "dark"), qubit, tmp())
    e = rd["per_amp"][top]
    print(f"  dark-level truth (tau 210): {e['preferred']}; dark tau {e['dark']['tau_us']:.0f} [{e['dark']['tau_lo']:.0f}, {e['dark']['tau_hi']:.0f}] chi2 {e['dark']['chi2']:.0f}, "
          f"cascade j={e['cascade']['j']} chi2 {e['cascade']['chi2']:.0f}; T1 {rd['T1']['T']:.0f}")
    assert e["preferred"] == "dark level" and abs(np.log(e["dark"]["tau_us"] / 210)) < 0.3
    rc = j3.analyse(fake_residual(qubit, "cascade"), qubit, tmp())
    e = rc["per_amp"][top]
    print(f"  cascade truth (j=6): {e['preferred']}; cascade j={e['cascade']['j']} chi2 {e['cascade']['chi2']:.0f}, dark chi2 {e['dark']['chi2']:.0f}")
    assert e["preferred"] == "cascade" and abs(e["cascade"]["j"] - 6) <= 2
    N = 12
    covered, right_d, right_c, chis = 0, 0, 0, []
    for s in range(1, N + 1):
        ed = j3.analyse(fake_residual(qubit, "dark", seed=s), qubit, tmp())["per_amp"][top]
        ec = j3.analyse(fake_residual(qubit, "cascade", seed=s), qubit, tmp())["per_amp"][top]
        covered += ed["dark"]["tau_lo"] <= 210 <= ed["dark"]["tau_hi"]
        right_d += ed["preferred"] == "dark level"
        right_c += ec["preferred"] == "cascade"
        chis.append(ed["dark"]["chi2"] / ed["dark"]["dof"])
    print(f"  over {N} seeds: dark tau 1-sigma range covers 210 in {covered}/{N}; right model {right_d}/{N} (dark), {right_c}/{N} (cascade); "
          f"dark chi2/dof median {np.median(chis):.2f}")
    assert right_d == N and right_c == N and covered >= N // 2
    fakes["trace3_residual"] = rd

    print("job 4, rivals")
    rp = j4.analyse(fake_rivals("population"), qubit, tmp())
    for name, e in rp["after"].items():
        print(f"  population truth, {name}: {e['preferred']}; p_x {e['mixture']['p_x']:.2f} (true {0.8 * np.exp(-e['delay_us'] / 210):.2f}) at {e['mixture']['f_x']:+.2f} (-1.00)")
    assert all(e["preferred"] == "population in another level" for e in rp["after"].values())
    assert abs(rp["after"]["after_100"]["mixture"]["f_x"] + 1.0) < 0.1
    rs = j4.analyse(fake_rivals("shift"), qubit, tmp())
    print(f"  changed-resonator truth: {[e['preferred'] for e in rs['after'].values()]}")
    assert all(e["preferred"] == "changed resonator" for e in list(rs["after"].values())[:2])
    print(f"  expected p above e from job 3: {rp['expected_p_above_e_from_trace3']}; T1 {rp['T1']['T']:.0f} +- {rp['T1']['err']:.0f} us ({TRUTH['T1']:.0f})")
    assert abs(rp["T1"]["T"] - TRUTH["T1"]) < 3 * rp["T1"]["err"] + 5

    tc.latest_report = real_latest
    assert common.fingerprint() == before, "state or wiring changed"
    print("\nall checks passed; state.json and wiring.json unchanged")


if __name__ == "__main__":
    main()
