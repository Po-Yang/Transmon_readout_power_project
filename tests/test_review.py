"""Offline checks of job 6 (trace6_review): the real QUA program and analysis, synthetic data with a known truth, sockets
disabled. The truths are the best fits of each model to the 2026-12-02 residual at a = 6.8 as first analysed, with T1 = 91 us
held fixed (the read-level fit of trace6; the corrected T1 of that run is 72 +- 12 us), plus the plain ladder:
    fast    |e> decays at r / T1 after the pulse, r = 2.10, from level 4          chi2 53 / 16 on 12-02
    bypass  each level >= 2 goes straight to |g> 15% of the time, from level 4    chi2 53
    upper   levels >= 2 decay at 0.42 k / T1, |e> at 1 / T1, from level 2        chi2 78
    upper3  levels >= 3 decay at 0.57 k / T1, |e> and |f> unchanged, from level 3 chi2 97 (barely a deficit)
    ladder  none of these, from level 4                                         chi2 108
"""
import pathlib, socket, sys, tempfile
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.linalg import expm

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))


def _no_network(self, *a):
    raise AssertionError("network call during an offline test")


socket.socket.connect = _no_network

import common
import driven_resonator as dr
import trace_common as tc
import trace6_review as j6

B, H = 0.04, 0.95                       # e-like fraction of prepared g and of anything above g (12-02: 0.043, 0.953)
QUBIT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--qubit=")), common.DEFAULT_QUBIT)
T1 = {"Q6": 91.0, "q2": 51.0}[QUBIT]    # Q6: 12-02 residual job, first analysis; q2: state value on 2026-12-15 (same x, j, fraction)
TRUTH = {"fast": (4, 2.10, 0.90), "bypass": (4, 0.85, 0.97), "upper": (2, 0.42, 0.84), "upper3": (3, 0.57, 0.83),
         "ladder": (4, 1.0, 0.86)}          # starting level, x, excited fraction
EXPECT = {"fast": "FAST_E", "bypass": "BYPASS", "upper": "SLOW_UPPER", "upper3": "SLOW_UPPER3"}
ONSET_DB = 2.5                          # truth for the sweep: rise 0.1 at 2.5 dB


def shots(rng, p, n):
    excited = rng.random(n) < p
    return 2.84e-4 + excited * 3.2e-4 + rng.normal(0, 6e-5, n), rng.normal(0, 6e-5, n)


def after_pulse(kind):
    J, x, R0 = TRUTH[kind]
    G = j6.generator(J, T1, x, kind)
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


SPEC_TRUTH = dict(C=2.0e-4 - 1.5e-4j, tau=0.4, d=0.8, phi=0.0, f0=0.08, kappa=0.31)   # |g> dip 0.08 MHz above readout


def fake(qubit, kind, seed=0, T1_end=T1):
    rng = np.random.default_rng(seed)
    G, p0 = after_pulse(kind)
    line = dict(zip(j6.SPEC_OFFSETS_MHZ, dr.probe_line(j6.SPEC_OFFSETS_MHZ, **SPEC_TRUTH, pulse_us=qubit.resonator.operations["readout"].length * 1e-3)))
    I, Q = [], []
    for key, a, tau, pm, d, pe, prep, n, *_ in j6.rows(qubit):
        tag = key[0] if isinstance(key, tuple) else key
        if tag == "spec":
            zz = line[key[1]]
            I.append(zz.real + rng.normal(0, 6e-5, n)); Q.append(zz.imag + rng.normal(0, 6e-5, n))
            continue
        if tag in ("ref_g", "ref_g_end"):
            p = B
        elif tag in ("ref_e", "ref_e_end"):
            p = H
        elif tag in ("t1", "t1_end"):
            p = B + (H - B) * np.exp(-tau / (T1 if tag == "t1" else T1_end))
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


def _start_worker():
    global WORKER_QUBIT
    WORKER_QUBIT = common.load_machine(QUBIT)[1]


def _one_seed(task):
    kind, seed = task
    r = j6.analyse(fake(WORKER_QUBIT, kind, seed=seed), WORKER_QUBIT, pathlib.Path(tempfile.mkdtemp()), n_boot=30)
    return r["swap"]["verdict"], r["residual"]["verdict"], r["swap"]["r"], r["pathway"]["verdict"]


def main():
    before = common.fingerprint()
    from qm import generate_qua_script
    machine, qubit = common.load_machine(QUBIT)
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
    print(f"  sweep: onset {m['value']:.2f} +- {m['err']:.2f} dB (truth {ONSET_DB}), {r['sweep']['onset_dbm']['0.1']:.1f} dBm")
    assert abs(m["value"] - ONSET_DB) < 3 * m["err"] + 0.25
    sp = r["spectroscopy"]
    print(f"  spectroscopy: resonance {sp['center_mhz']:+.3f} +- {sp['center_err']:.3f} MHz (truth {SPEC_TRUTH['f0']:+.2f}), "
          f"kappa {sp['kappa_mhz']:.2f} ({SPEC_TRUTH['kappa']})")
    assert abs(sp["center_mhz"] - SPEC_TRUTH["f0"]) < 0.03 and abs(sp["kappa_mhz"] - SPEC_TRUTH["kappa"]) < 0.08
    print(f"  T1: {r['T1']['verdict']} ({r['T1']['used']}), {r['T1']['T']:.0f} +- {r['T1']['err']:.0f} us")
    assert r["T1"]["verdict"] == "T1_STABLE"
    rd = j6.analyse(fake(qubit, "bypass", seed=5, T1_end=0.6 * T1), qubit, tmp(), n_boot=20)
    print(f"  drift truth (T1 {T1:.0f} before, {0.6 * T1:.0f} after the pulses; bypass): {rd['T1']['verdict']}, used {rd['T1']['used']} "
          f"{rd['T1']['T']:.0f} us; r {rd['swap']['r']:.2f}, {rd['swap']['verdict']}")
    assert rd["T1"]["verdict"] == "T1_DRIFT" and rd["T1"]["used"] == "end"

    N = next((int(a) for a in sys.argv[1:] if a.isdigit()), 20)
    tasks = [(kind, s) for kind in TRUTH for s in range(1, N + 1)]
    with ProcessPoolExecutor(max_workers=4, initializer=_start_worker) as pool:
        results = dict(zip(tasks, pool.map(_one_seed, tasks, chunksize=5)))
    tally = {}
    for kind in TRUTH:
        verdicts, deficits, rs, paths = zip(*[results[(kind, s)] for s in range(1, N + 1)])
        tally[kind] = (verdicts, deficits, paths)
        named = sum(kind in EXPECT and EXPECT[kind] in p.split("+") for p in paths)
        alone = sum(kind in EXPECT and p == EXPECT[kind] for p in paths)
        common_paths = sorted(set(paths), key=paths.count, reverse=True)[:3]
        print(f"  {kind:6s} truth over {N} seeds: r median {np.median(rs):.2f} (spread {np.std(rs):.2f}); "
              f"E_FAST {verdicts.count('E_FAST')}, E_NORMAL {verdicts.count('E_NORMAL')}, UNCLEAR {verdicts.count('UNCLEAR')}; "
              f"DEFICIT {deficits.count('DEFICIT')}; pathway named {named}, alone {alone}; "
              f"most common {[(p, paths.count(p)) for p in common_paths]}")
    names = lambda p: set(p.split("+")) & set(EXPECT.values())
    wrong = lambda kind: sum(bool(names(p)) and EXPECT.get(kind) not in names(p) for p in tally[kind][2])
    assert tally["fast"][0].count("E_FAST") >= 0.9 * N and tally["fast"][2].count("FAST_E") >= 0.9 * N
    for kind in ("bypass", "upper", "upper3", "ladder"):
        assert tally[kind][0].count("E_FAST") <= 0.05 * N, kind    # 1 in 160 seeds for the bypass truth on Q6
    for kind in ("bypass", "upper"):
        assert tally[kind][0].count("E_NORMAL") >= 0.9 * N, kind
    assert sum("BYPASS" in names(p) for p in tally["bypass"][2]) >= 0.9 * N
    assert sum("SLOW_UPPER" in names(p) for p in tally["upper"][2]) >= 0.6 * N     # otherwise no deficit is seen
    for kind in TRUTH:                                                             # never the wrong mechanism
        assert wrong(kind) <= 0.1 * N, (kind, wrong(kind))
    assert tally["ladder"][1].count("DEFICIT") <= 0.1 * N
    assert common.fingerprint() == before, "state or wiring changed"
    print("\nall checks passed; state.json and wiring.json unchanged")


if __name__ == "__main__":
    main()
