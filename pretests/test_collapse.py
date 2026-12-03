"""Offline checks of test E: the real QUA program and analysis, synthetic data, and sockets disabled."""
import pathlib, socket, sys, tempfile
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))


def _no_network(self, *a):
    raise AssertionError("network call during an offline test")


socket.socket.connect = _no_network

import common
import e_collapse as e


def tmp():
    return pathlib.Path(tempfile.mkdtemp())


def fake(qubit, seed=0, mode="collapse", n_c=3.0, center=0.0, base_g=0.06, base_e=0.13, dead=False):
    """mode: collapse (photon number sets it), flat (frequency does not matter), g_only (e ignores its own resonance)."""
    rng = np.random.default_rng(seed)
    table = e.settings()
    two_chi = 2 * qubit.chi * 1e-6
    I = rng.normal(0, 6e-5, (len(table), e.N_SHOTS, 2))
    Q = rng.normal(0, 6e-5, (len(table), e.N_SHOTS, 2))
    for k, (offset, amp, pi) in enumerate(table):
        for s in (0, 1):
            c = center + (two_chi if s else 0.0)
            if mode == "flat":
                n = amp ** 2
            elif mode == "g_only" and s:
                n = amp ** 2 / (1 + (2 * (offset - center) / e.KAPPA_MHZ) ** 2)
            else:
                n = amp ** 2 / (1 + (2 * (offset - c) / e.KAPPA_MHZ) ** 2)
            pumped = 0.9 * (1 - np.exp(-(n / n_c) ** 1.5)) if amp else 0.0
            if s == 0:
                p = base_g + (1 - base_g) * pumped
            elif pi == 0:
                p = 0.9                                  # first reference: prepared e, no pi
            else:
                p = base_e + (1 - base_e) * pumped
            if dead:
                p = 0.5
            excited = rng.random(e.N_SHOTS) < p
            I[k, :, s] += 2.84e-4 + excited * 3.2e-4
    return dict(I=I, Q=Q)


def expect(name, report, code):
    fit = report.get("fit_no_free_center", {})
    assert report["code"] == code, (name, report["code"], code, fit.get("rms_db"), fit.get("rms_flat_db"), len(report.get("points", [])))
    print(f"  {name}: {code}, rms {fit.get('rms_db', float('nan')):.2f} dB, no frequency dependence {fit.get('rms_flat_db', float('nan')):.2f} dB, {len(report['points'])} thresholds")


def main():
    before = common.fingerprint()
    from qm import generate_qua_script
    machine, qubit = common.load_machine("Q6")
    prog = e.build(machine, qubit)
    config = machine.generate_config()
    script = generate_qua_script(prog, config)
    nominal, upper = e.estimate(qubit)
    low, high = nominal + common.OVERHEAD_S[0], upper + common.OVERHEAD_S[1]
    assert high < common.JOB_TIMEOUT_S <= common.TOKEN_CAP_S, high
    amp = qubit.resonator.operations["readout"].amplitude
    full_scale = qubit.resonator.opx_output.full_scale_power_dbm
    print(f"program built; pulses {nominal:.1f}-{upper:.1f} s, total {low:.1f}-{high:.1f} s, peak {full_scale + 20 * np.log10(amp * max(e.AMPS)):.1f} dBm, {len(script)} chars")
    assert full_scale + 20 * np.log10(amp * max(e.AMPS)) <= -19.9
    print(f"predicted e/g threshold ratio at the g resonance: {np.sqrt(1 + (2 * 2 * qubit.chi * 1e-6 / e.KAPPA_MHZ) ** 2):.2f}")

    print("outcomes")
    r = e.analyse(fake(qubit), qubit, tmp())
    expect("photon number sets it", r, "COLLAPSE")
    print(f"    e/g at 0: {r['measured_e_over_g_at_0']:.2f}, g/e at -0.55: {r['measured_g_over_e_at_-0.55']:.2f}")
    r = e.analyse(fake(qubit, center=0.2), qubit, tmp())
    print(f"  resonance 0.2 MHz off: {r['code']}, fitted centre {r['fit_free_center']['delta0_mhz']:+.3f} MHz")
    assert r["code"] in ("COLLAPSE_WITH_OFFSET", "COLLAPSE"), r["code"]
    expect("frequency does not matter", e.analyse(fake(qubit, mode="flat"), qubit, tmp()), "NO_COLLAPSE")
    r = e.analyse(fake(qubit, mode="g_only"), qubit, tmp())
    print(f"  e ignores its own resonance: {r['code']}, rms {r['fit_no_free_center']['rms_db']:.2f} dB")
    assert r["code"] not in ("COLLAPSE",), r["code"]
    expect("dead", e.analyse(fake(qubit, dead=True), qubit, tmp()), "STOP_CONTROL")
    r = e.analyse(fake(qubit, n_c=2000.0), qubit, tmp())
    expect("nothing crosses", r, "TOO_FEW_THRESHOLDS")

    print("false readings")
    wrong = sum(e.analyse(fake(qubit, seed=s, mode="flat"), qubit, tmp())["code"] in ("COLLAPSE", "COLLAPSE_WITH_OFFSET") for s in range(30))
    print(f"  collapse claimed when frequency does not matter: {wrong}/30")
    right = sum(e.analyse(fake(qubit, seed=s), qubit, tmp())["code"] == "COLLAPSE" for s in range(30))
    print(f"  collapse found when it is true: {right}/30")
    assert common.fingerprint() == before, "state or wiring changed"
    print("\nall checks passed; state.json and wiring.json unchanged")


if __name__ == "__main__":
    main()
