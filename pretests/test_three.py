"""Offline checks of test F: the real QUA program and analysis, synthetic data, and sockets disabled."""
import pathlib, socket, sys, tempfile
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))


def _no_network(self, *a):
    raise AssertionError("network call during an offline test")


socket.socket.connect = _no_network

import common
import f_three_questions as f


def tmp():
    return pathlib.Path(tempfile.mkdtemp())


def fake(qubit, seed=0, n_g=1.9, n_fall=0.6, n_leave=4.0, center_g=-0.14, kappa=0.59, in_e=0.0, tau=220.0, t1=95.0,
         t1_after=95.0, dead=False):
    rng = np.random.default_rng(seed)
    two_chi = 2 * qubit.chi * 1e-6
    center_e = center_g + two_chi
    step = lambda n, nc: 1 - np.exp(-(n / nc) ** 3) if nc else 0.0
    rows = f.settings()
    I, Q = [], []
    for key, offset, amp, wait_ns, prep, pi, tau_ns, shots, _ in rows:
        n_g_now = f.photons(amp, offset, center_g, kappa)
        n_e_now = f.photons(amp, offset, center_e, kappa)
        wait_us = wait_ns * 1e-3
        if prep == 0:
            pumped = 0.97 * step(n_g_now, n_g) * np.exp(-wait_us / tau) if amp else 0.0
            pop = dict(g=1 - pumped, e=pumped * in_e, h=pumped * (1 - in_e))
        else:
            fall = 0.5 * step(n_e_now, n_fall) if amp else 0.0
            leave = 0.9 * step(n_e_now, n_leave) * np.exp(-wait_us / tau) if amp else 0.0
            stay = max(1 - fall - leave, 0)
            decay = 1 - np.exp(-wait_us / t1)
            pop = dict(g=fall + stay * decay, e=stay * (1 - decay), h=leave)
        if pi:
            pop = dict(g=pop["e"], e=pop["g"], h=pop["h"])
        if tau_ns > 100:                                    # the T1 after a fresh pi
            T = t1 if amp == 0 else t1_after
            decay = 1 - np.exp(-tau_ns * 1e-3 / T)
            pop = dict(g=pop["g"] + pop["e"] * decay, e=pop["e"] * (1 - decay), h=pop["h"])
        p_e = 0.05 * pop["g"] + 0.92 * pop["e"] + 0.92 * pop["h"]
        if dead:
            p_e = 0.5
        excited = rng.random(shots) < p_e
        I.append(2.84e-4 + excited * 3.2e-4 + rng.normal(0, 6e-5, shots))
        Q.append(rng.normal(0, 6e-5, shots))
    spec_z = np.zeros((len(f.SPEC_OFFSETS_MHZ), 2), complex)
    for s, c in enumerate((center_g, center_e)):
        spec_z[:, s] = 1e-4 * (1 - 0.7 / (1 + 2j * (f.SPEC_OFFSETS_MHZ - c) / kappa))
    spec_z += (rng.normal(0, 1e-6, spec_z.shape) + 1j * rng.normal(0, 1e-6, spec_z.shape))
    return dict(I=np.concatenate(I), Q=np.concatenate(Q), spec_I=spec_z.real, spec_Q=spec_z.imag)


def main():
    before = common.fingerprint()
    from qm import generate_qua_script
    machine, qubit = common.load_machine("Q6")
    prog = f.build(machine, qubit)
    config = machine.generate_config()
    script = generate_qua_script(prog, config)
    nominal, upper = f.estimate(qubit)
    low, high = nominal + common.OVERHEAD_S[0], upper + common.OVERHEAD_S[1]
    assert high < common.JOB_TIMEOUT_S <= common.TOKEN_CAP_S, high
    amp = qubit.resonator.operations["readout"].amplitude
    full = qubit.resonator.opx_output.full_scale_power_dbm
    peak = full + 20 * np.log10(amp * max(r[2] for r in f.settings()))
    assert peak <= -19.9, peak
    total = sum(r[7] for r in f.settings())
    print(f"program built; {len(f.settings())} blocks, {total} shots, pulses {nominal:.1f}-{upper:.1f} s, total {low:.1f}-{high:.1f} s, peak {peak:.1f} dBm")

    print("default truth: e falls at lower photons than g, leaves at higher, residual pi-immune and slow, environment unchanged")
    r = f.analyse(fake(qubit), qubit, tmp())
    print(f"  {r['message']}")
    q1, q2, sp = r["q1"], r["q2"], r["spectroscopy"]
    print(f"  spectroscopy: g {sp['g']['center']:+.3f}, e {sp['e']['center']:+.3f}, kappa {sp['g']['kappa']:.3f} MHz")
    print(f"  photons where each rises by {f.MIN_RISE}: g {q1['n_threshold_g']:.2f} (true 1.16), fall {q1['n_threshold_fall']:.2f} (true 0.48), leave {q1['n_threshold_leave']:.2f} (true 2.6)")
    print(f"  residual tau {q2['residual_tau_us']:.0f} us (true 220), T1 {q2['T1_us']:.0f} us (true 95)")
    assert r["q1_answer"] == "E_LOWER" and q1["fall_vs_g"]["verdict"] == "E_LOWER" and q1["leave_vs_g"]["verdict"] == "E_HIGHER", q1["leave_vs_g"]
    assert q2["pi_immune"] and q2["outlasts_T1"], q2
    assert r["q3_answer"] == "NO_ENV_CHANGE_SEEN", r["q3"]["verdicts"]

    print("each question can answer the other way")
    r = f.analyse(fake(qubit, n_fall=None, n_leave=1.9), qubit, tmp())
    assert r["q1_answer"] == "NOT_LOWER", (r["q1_answer"], r["q1"]["leave_vs_g"])
    print(f"  e like g: {r['q1_answer']}, leave/g ratio {r['q1']['leave_vs_g']['ratio']:.2f}, no fall channel: {r['q1']['fall_vs_g']['verdict']}")
    r = f.analyse(fake(qubit, in_e=1.0), qubit, tmp())
    assert not r["q2"]["pi_immune"], r["q2"]["combined_fraction_in_e"]
    print(f"  residual really in |e>: {r['q2_answer']}, fraction in |e> {r['q2']['combined_fraction_in_e']:.2f} +- {r['q2']['combined_fraction_err']:.2f}")
    r = f.analyse(fake(qubit, tau=95.0), qubit, tmp())
    assert not r["q2"]["outlasts_T1"], r["q2"]["ratio"]
    print(f"  residual decays with T1: {r['q2_answer']}, ratio {r['q2']['ratio']:.2f}")
    r = f.analyse(fake(qubit, t1_after=35.0), qubit, tmp())
    assert r["q3_answer"] == "ENV_CHANGED", r["q3"]["verdicts"]
    print(f"  T1 short after the pulse: {r['q3_answer']}")
    r = f.analyse(fake(qubit, dead=True), qubit, tmp())
    assert r["code"] == "STOP_CONTROL", r["code"]
    print("  dead qubit: STOP_CONTROL")

    print("repeatability over seeds")
    good = {"q1": 0, "q2": 0, "q3": 0}
    wrong = {"q2": 0, "q3": 0}
    N = 15
    for s in range(N):
        r = f.analyse(fake(qubit, seed=s + 1), qubit, tmp())
        good["q1"] += r["q1_answer"] == "E_LOWER"
        good["q2"] += r["q2"]["pi_immune"] and r["q2"]["outlasts_T1"]
        good["q3"] += r["q3_answer"] == "NO_ENV_CHANGE_SEEN"
        wrong["q2"] += f.analyse(fake(qubit, seed=s + 1, tau=95.0), qubit, tmp())["q2"]["outlasts_T1"]
        wrong["q3"] += f.analyse(fake(qubit, seed=s + 1, t1_after=35.0), qubit, tmp())["q3_answer"] == "NO_ENV_CHANGE_SEEN"
    print(f"  correct answers: Q1 {good['q1']}/{N}, Q2 {good['q2']}/{N}, Q3 {good['q3']}/{N}")
    print(f"  wrong claims: outlasts T1 when it does not {wrong['q2']}/{N}, no change when T1 dropped {wrong['q3']}/{N}")
    assert common.fingerprint() == before, "state or wiring changed"
    print("\nall checks passed; state.json and wiring.json unchanged")


if __name__ == "__main__":
    main()
