"""Offline checks of the T1 check: the real QUA program and analysis, synthetic data, and sockets disabled."""
import pathlib, socket, sys, tempfile
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))


def _no_network(self, *a):
    raise AssertionError("network call during an offline test")


socket.socket.connect = _no_network

import common
import g_t1_check as g


def fake(seed=0, T1=95.0, T1_zero=None, dead=False):
    rng = np.random.default_rng(seed)
    p = np.zeros((g.N_REPEATS, 2, len(g.DELAYS_US)))
    for v, T in enumerate((T1, T1 if T1_zero is None else T1_zero)):
        p[:, v] = 0.06 + 0.8 * np.exp(-np.array(g.DELAYS_US) / T) if not dead else 0.5
    return dict(p_e=rng.binomial(g.N_SHOTS, p) / g.N_SHOTS)


def main():
    before = common.fingerprint()
    from qm import generate_qua_script
    machine, qubit = common.load_machine("Q6")
    prog = g.build(machine, qubit)
    script = generate_qua_script(prog, machine.generate_config())
    assert script.count("amplitude_scale=") >= 1 and "readout_hi" in script
    nominal, upper = g.estimate(qubit)
    high = upper + common.OVERHEAD_S[1]
    assert high < common.JOB_TIMEOUT_S, high
    print(f"program built; pulses {nominal:.1f}-{upper:.1f} s, total {nominal + common.OVERHEAD_S[0]:.1f}-{high:.1f} s")
    tmp = lambda: pathlib.Path(tempfile.mkdtemp())
    for name, kw, code in (("T1 95", dict(T1=95.0), "T1_BACK"), ("T1 35", dict(T1=35.0), "T1_STILL_LOW"), ("dead", dict(dead=True), "STOP_CONTROL")):
        r = g.analyse(fake(**kw), qubit, tmp())
        assert r["code"] == code, (name, r["code"], r["T1_plain_us"])
        print(f"  {name}: {r['code']}, plain {r['T1_plain_us']:.0f} +- {r['T1_plain_err']:.0f} us")
    r = g.analyse(fake(T1=95.0, T1_zero=40.0), qubit, tmp())
    assert r["zero_pulse_shortens"], r
    print(f"  zero pulse shortens: plain {r['T1_plain_us']:.0f}, with zero pulse {r['T1_zero_pulse_us']:.0f} us")
    wrong = sum(g.analyse(fake(seed=s, T1=35.0), qubit, tmp())["code"] == "T1_BACK" for s in range(30))
    right = sum(g.analyse(fake(seed=s, T1=95.0), qubit, tmp())["code"] == "T1_BACK" for s in range(30))
    false_gap = sum(g.analyse(fake(seed=s, T1=95.0), qubit, tmp())["zero_pulse_shortens"] for s in range(30))
    print(f"  T1 95 called back: {right}/30; T1 35 called back: {wrong}/30; zero-pulse false alarm: {false_gap}/30")
    assert common.fingerprint() == before
    print("all checks passed; state.json and wiring.json unchanged")


if __name__ == "__main__":
    main()
