"""Offline checks of job 6 (trace6_review): the real QUA program and analysis, synthetic data with a known truth, sockets
disabled. The truths are the two models that fit the 2026-12-02 residual equally well, plus the plain ladder:
    fast    |e> decays at r / T1 after the pulse, r = 2.1
    bypass  each level >= 2 goes straight to |g> 15% of the time, |e> decays at 1 / T1
    ladder  neither (no |e> deficit)
"""
import pathlib, socket, sys, tempfile
import numpy as np
from scipy.linalg import expm

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))


def _no_network(self, *a):
    raise AssertionError("network call during an offline test")


socket.socket.connect = _no_network

import common
import trace_common as tc
import trace6_review as j6

B, H = 0.04, 0.95                       # e-like fraction of prepared g and of anything above g (12-02: 0.043, 0.953)
T1, J, R0 = 91.0, 4, 0.86               # 12-02 residual job
X = {"fast": 2.1, "bypass": 0.85, "ladder": 1.0}
ONSET_DB = 2.5                          # truth for the sweep: rise 0.1 at 2.5 dB


def shots(rng, p, n):
    excited = rng.random(n) < p
    return 2.84e-4 + excited * 3.2e-4 + rng.normal(0, 6e-5, n), rng.normal(0, 6e-5, n)


def after_pulse(kind):
    G = j6.generator(J, T1, X[kind], kind)
    p0 = np.zeros(J + 1); p0[0], p0[J] = 1 - R0, R0
    return G, p0


def swap(p):
    p = p.copy(); p[[0, 1]] = p[[1, 0]]
    return p


def e_like(p):
    return B * p[0] + H * (1 - p[0])


def rise_truth(db):
    """Logistic in dB, 0.1 at ONSET_DB, saturating at 0.9."""
    return 0.9 / (1 + 8 * np.exp(-(db - ONSET_DB) / 0.6))


def fake(qubit, kind, seed=0):
    rng = np.random.default_rng(seed)
    G, p0 = after_pulse(kind)
    I, Q = [], []
    for key, a, tau, pm, d, pe, prep, n, _ in j6.rows(qubit):
        tag = key[0] if isinstance(key, tuple) else key
        if tag in ("ref_g", "ref_g_end"):
            p = B
        elif tag in ("ref_e", "ref_e_end"):
            p = H
        elif tag == "t1":
            p = B + (H - B) * np.exp(-tau / T1)
        elif tag == "sweep":
            p = B + rise_truth(20 * np.log10(a))
        else:
            q = expm(G * tau) @ p0
            if pm:
                q = swap(q)
            q = expm(G * d) @ q
            if pe:
                q = swap(q)
            p = e_like(q)
        i, qq = shots(rng, p, n)
        I.append(i); Q.append(qq)
    return dict(I=np.concatenate(I), Q=np.concatenate(Q))


def main():
    before = common.fingerprint()
    from qm import generate_qua_script
    machine, qubit = common.load_machine("Q6")
    top = tc.amp_top(qubit)
    prog = j6.build(machine, qubit)
    lines = len(generate_qua_script(prog, machine.generate_config()).splitlines())
    nominal, upper = j6.estimate(qubit)
    high = upper + common.OVERHEAD_S[1]
    print(f"job 6: power limit x{top} = {tc.peak_dbm(qubit, top):.2f} dBm; built ({lines} lines); "
          f"pulses {nominal:.1f}-{upper:.1f} s, at most {high:.1f} s with overhead")
    assert high < common.JOB_TIMEOUT_S, high

    tmp = lambda: pathlib.Path(tempfile.mkdtemp())
    r = j6.analyse(fake(qubit, "fast"), qubit, tmp())
    print(f"  fast truth (r 2.1, T1e {T1 / 2.1:.0f} us): {r['code']}: {r['message']}")
    assert r["code"] == "MEASURED"
    m = r["sweep"]["margin_db"]["0.1"]
    print(f"  sweep: onset {m['value']:.2f} +- {m['err']:.2f} dB (truth {ONSET_DB})")
    assert abs(m["value"] - ONSET_DB) < 3 * m["err"] + 0.25

    N = 20
    tally = {}
    for kind in ("fast", "bypass", "ladder"):
        verdicts, deficits, rs = [], [], []
        for s in range(1, N + 1):
            rep = j6.analyse(fake(qubit, kind, seed=s), qubit, tmp(), n_boot=30)
            verdicts.append(rep["swap"]["verdict"]); deficits.append(rep["residual"]["verdict"]); rs.append(rep["swap"]["r"])
        tally[kind] = (verdicts, deficits)
        print(f"  {kind:6s} truth over {N} seeds: r median {np.median(rs):.2f} (spread {np.std(rs):.2f}); "
              f"E_FAST {verdicts.count('E_FAST')}, E_NORMAL {verdicts.count('E_NORMAL')}, UNCLEAR {verdicts.count('UNCLEAR')}; "
              f"DEFICIT {deficits.count('DEFICIT')}")
    assert tally["fast"][0].count("E_FAST") >= 0.9 * N
    assert tally["bypass"][0].count("E_NORMAL") >= 0.9 * N
    assert tally["ladder"][0].count("E_FAST") == 0
    assert tally["fast"][1].count("DEFICIT") >= 0.9 * N and tally["bypass"][1].count("DEFICIT") >= 0.9 * N
    assert tally["ladder"][1].count("DEFICIT") <= 0.1 * N
    assert common.fingerprint() == before, "state or wiring changed"
    print("\nall checks passed; state.json and wiring.json unchanged")


if __name__ == "__main__":
    main()
