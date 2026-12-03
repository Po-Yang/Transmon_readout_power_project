"""Offline checks of the two key tests: real QUA programs and analysis, synthetic data, and sockets disabled."""
import pathlib, socket, sys, tempfile
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))


def _no_network(self, *a):
    raise AssertionError("network call during an offline test")


socket.socket.connect = _no_network

import common
import a2_tls_key as a2, d2_power_key as d2


def tmp():
    return pathlib.Path(tempfile.mkdtemp())


def expect(name, report, code):
    assert report["code"] == code, (name, report["code"], code, {k: v for k, v in report.items() if k not in ("p_eg", "p_ge", "z", "settings", "peaks")})
    print(f"  {name}: {code}")


# ---------------- D2 ---------------------------------------------------------------------------
def fake_d2(qubit, seed=0, base=0.05, transition=True, in_e=1.0, dead_pi=False):
    """in_e: the fraction of the strong-pulse population that a pi pulse flips."""
    rng = np.random.default_rng(seed)
    settings = d2.settings_for(qubit)
    n = len(settings)
    I, Q = rng.normal(0, 6e-5, (n, d2.N_SHOTS, 2)), rng.normal(0, 6e-5, (n, d2.N_SHOTS, 2))
    for k, (amp, pi) in enumerate(settings):
        pumped = float(np.clip((amp - 1.2) / 0.8, 0, 0.95)) if transition else 0.0
        for prepared in (0, 1):
            if amp == 0:
                p_e = (base if not prepared else 0.92)
                if pi and not dead_pi:
                    p_e = 1 - p_e
            else:
                start = base if not prepared else 0.92
                p_e = pumped + (1 - pumped) * start
                if pi:
                    # flipped part goes to g, the rest stays e-like
                    p_e = (1 - pumped) * (1 - start) + pumped * (1 - in_e)
            e = rng.random(d2.N_SHOTS) < p_e
            I[k, :, prepared] += 2.84e-4 + e * 3.2e-4
    return dict(I=I, Q=Q)


# ---------------- A2 ---------------------------------------------------------------------------
def fake_a2(qubit, seed=0, scale=1.0, f0_offset=1.5, q3_line=False, crosstalk=0, line_t1=14.0, no_peaks=False, dead=False):
    rng = np.random.default_rng(seed)
    x = a2.AXIS_OFFSETS_MHZ
    axis = np.zeros((len(a2.AXIS), len(x)))
    for i, (nominal, _) in enumerate(a2.AXIS):
        peak = 0.0 if no_peaks else 0.8
        u0 = f0_offset + nominal * (1 - scale)
        axis[i] = 0.05 + peak / (1 + ((x - u0) / 1.2) ** 2)
    axis_counts = rng.binomial(a2.N_AXIS, np.clip(axis, 0, 1))
    t1_true = {d: (line_t1 if d in a2.LINES_MHZ else 90.0) for d in a2.T1_POINTS_MHZ}
    t1_p = np.array([[0.04 + 0.9 * np.exp(-t / t1_true[d]) if not dead else 0.5 for t in a2.DELAYS_US] for d in a2.T1_POINTS_MHZ])
    t1_counts = rng.binomial(a2.N_T1, t1_p)
    tau = a2.wait_cycles(qubit) * 4e-3
    surv = lambda T: 0.04 + 0.9 * np.exp(-tau / T)
    m = np.zeros((a2.N_BLOCKS, a2.N_MAP_SWEEPS, len(a2.MAP_MHZ)))
    for block in range(a2.N_BLOCKS):
        for j, f in enumerate(a2.MAP_MHZ):
            shift = crosstalk if block == 1 else 0
            T = 90.0
            if f - shift == 89:
                T = 19.0
            if f - shift == 34 and not (q3_line and block == 1):
                T = 14.0
            m[block, :, j] = surv(T)
    map_counts = rng.binomial(a2.N_MAP_CYCLES, m)
    return dict(axis=axis_counts, t1=t1_counts, map=map_counts)


def main():
    before = common.fingerprint()
    from qm import generate_qua_script
    print("build, serialize, and budget")
    total = [0.0, 0.0]
    for mod, qname in ((d2, "Q6"), (d2, "Q2"), (a2, "Q6")):
        machine, qubit = common.load_machine(qname)
        prog = mod.build(machine, qubit)
        config = machine.generate_config()
        script = generate_qua_script(prog, config)
        nominal, upper = mod.estimate(qubit)
        low, high = nominal + common.OVERHEAD_S[0], upper + common.OVERHEAD_S[1]
        total[0] += low; total[1] += high
        assert high < common.JOB_TIMEOUT_S, (mod.__name__, high)
        print(f"  {mod.__name__} {qname}: {nominal:.2f}-{upper:.2f} s pulses, total {low:.1f}-{high:.1f} s, {len(script)} chars")
        if mod is a2:
            el = config["elements"][qubit.xy.name]
            assert a2.PROBE_OP in el["operations"]
            assert a2.FLUX_OP in config["elements"][qubit.z.name]["operations"]
            q3 = machine.qubits[a2.Q3_NAME]
            home = float(q3.z.joint_offset)
            assert script.count(f"set_dc_offset('{q3.z.name}', 'single', {home})") >= 3, "Q3 is not restored"
            print(f"    Q3 bias: home {home:.4f} V, away {home + np.sqrt(a2.SHIFT_Q3_MHZ * 1e6 / abs(q3.freq_vs_flux_01_quad_term)):.4f} V")
    print(f"  all three jobs: {total[0]:.1f}-{total[1]:.1f} s")

    machine, q6 = common.load_machine("Q6")
    _, q2 = common.load_machine("Q2")

    print("D2 outcomes")
    r = d2.analyse(fake_d2(q6), q6, tmp())
    expect("in e", r, "TRANSITION_PI_RESOLVED")
    assert r["flips"]["6.8"]["flip"] > 0.8, r["flips"]
    r = d2.analyse(fake_d2(q6, in_e=0.0), q6, tmp())
    expect("above e", r, "TRANSITION_PI_RESOLVED")
    assert r["flips"]["6.8"]["flip"] < 0.2, r["flips"]
    r = d2.analyse(fake_d2(q6, in_e=0.5), q6, tmp())
    expect("half", r, "TRANSITION_PI_RESOLVED")
    assert 0.3 < r["flips"]["6.8"]["flip"] < 0.7, r["flips"]
    print(f"    flip error at this shot count: {r['flips']['6.8']['err']:.3f}, transition at x{r['amp_at_rise']:.2f}")
    expect("no transition", d2.analyse(fake_d2(q6, transition=False), q6, tmp()), "NO_TRANSITION")
    expect("hot control", d2.analyse(fake_d2(q6, base=0.3), q6, tmp()), "STOP_CONTROL")
    expect("dead pi", d2.analyse(fake_d2(q6, dead_pi=True), q6, tmp()), "STOP_CONTROL")
    expect("Q2", d2.analyse(fake_d2(q2), q2, tmp()), "TRANSITION_NO_PI_TEST")
    alarms = sum(d2.analyse(fake_d2(q6, seed=s, transition=False), q6, tmp())["code"] != "NO_TRANSITION" for s in range(100))
    print(f"  false alarms with no transition: {alarms}/100")

    print("A2 outcomes")
    r = a2.analyse(fake_a2(q6), q6, tmp())
    expect("both defects", r, "TLS_CONFIRMED")
    assert r["lines"]["34"]["confirmed"] and r["lines"]["89"]["confirmed"], r["lines"]
    print(f"    axis scale {r['axis_scale']:.3f}, f0 offset {r['f0_offset_mhz']:.2f} MHz, nearest to 34: {r['lines']['34']['nearest_qubit']} at {r['lines']['34']['distance_mhz']:.1f} MHz")
    r = a2.analyse(fake_a2(q6, q3_line=True), q6, tmp())
    expect("34 follows Q3", r, "TLS_CONFIRMED")
    assert r["q3_test"]["near_line_follows_q3"] and not r["lines"]["34"]["confirmed"] and r["lines"]["89"]["confirmed"], r["lines"]
    print("    34 rejected, 89 kept")
    r = a2.analyse(fake_a2(q6, crosstalk=3), q6, tmp())
    assert r["q3_test"]["crosstalk"] and not r["q3_test"]["near_line_follows_q3"], r["q3_test"]
    print("  crosstalk: both lines move together, so not read as Q3")
    r = a2.analyse(fake_a2(q6, scale=1.1), q6, tmp())
    assert abs(r["axis_scale"] - 1.1) < 0.02, r["axis_scale"]
    print(f"  stored curve off by 10%: scale measured {r['axis_scale']:.3f}, nearest to 34 is {r['lines']['34']['nearest_qubit']}")
    expect("no peaks", a2.analyse(fake_a2(q6, no_peaks=True), q6, tmp()), "AXIS_FAILED")
    expect("lines not short", a2.analyse(fake_a2(q6, line_t1=85.0), q6, tmp()), "NOT_CONFIRMED")
    expect("dead", a2.analyse(fake_a2(q6, dead=True), q6, tmp()), "STOP_CONTROL")
    alarms = sum(a2.analyse(fake_a2(q6, seed=s, line_t1=85.0), q6, tmp())["code"] == "TLS_CONFIRMED" for s in range(30))
    print(f"  false confirmations when the lines have normal T1: {alarms}/30")

    assert common.fingerprint() == before, "state or wiring changed"
    print("\nall checks passed; state.json and wiring.json unchanged")


if __name__ == "__main__":
    main()
