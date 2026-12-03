"""Offline checks of the four tests: real QUA programs, real analysis, and synthetic data in place of the machine.

Sockets are disabled for the whole run, so an accidental network call fails instead of spending token.
This checks the logic and the plumbing. It says nothing about the physics, and it cannot compile QUA on the server.
"""
import pathlib, socket, sys, tempfile
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))


def _no_network(self, *a):
    raise AssertionError("network call during an offline test")


socket.socket.connect = _no_network

import common
import a_tls_map as a, b_t1_tracking as b, c_virtual_z as c, d_after_power as d

T1_US = 57.8
ALPHA, BETA = 0.06, 0.05


def tmp():
    return pathlib.Path(tempfile.mkdtemp())


# ---------------- A ----------------------------------------------------------------------------
def fake_a(qubit, seed=0, dips=(), telegraph=None, flux_bad=False, dead=False):
    rng = np.random.default_rng(seed)
    tau = a.wait_cycles(qubit) * 4e-3
    n_col = len(a.DETUNINGS_MHZ)
    t1 = np.full(n_col, T1_US)
    for f in dips:
        t1 *= 1 - 0.6 * np.exp(-((a.DETUNINGS_MHZ - f) / 1.5) ** 2)
    P = np.zeros((a.N_SWEEPS, n_col + 2))
    surv = lambda T: BETA + (1 - ALPHA - BETA) * np.exp(-tau / T)
    P[:, 0] = 1 - ALPHA if not dead else 0.5
    P[:, 1] = surv(T1_US) if not dead else 0.5
    for s in range(a.N_SWEEPS):
        T = t1.copy()
        if telegraph is not None and (s // 8) % 2:
            T[telegraph - 1] *= 0.2
        P[s, 2:] = surv(T) if not dead else 0.5
        if flux_bad:
            P[s, 2:] = 0.15
    return dict(count=rng.binomial(a.N_CYCLES, P))


# ---------------- B: the same arithmetic as the QUA loop, in Python ------------------------------
def fake_b(qubit, seed=0, switching=False, dead=False):
    rng = np.random.default_rng(seed)
    T1_prior = qubit.T1 * 1e6
    count = rng.binomial(b.N_FIXED, (BETA + (1 - ALPHA - BETA) * np.exp(-b.DELAYS_US / T1_US)) if not dead else 0.5)
    theta, k, codes = [], [], []
    for est in range(b.N_EST):
        T_now = T1_US if not switching or (est // 100) % 2 == 0 else T1_US * 0.45
        th, kk, row = b.K0 * T1_prior * 1e-3 / b.UNIT_MS, b.K0 / b.UNIT_MS, []
        for _ in range(b.N_CYCLES):
            tau = int(np.clip(int(b.C * 1e-3 / 4e-9) * th / kk, b.TAU_MIN, b.TAU_MAX))
            p = BETA + (1 - ALPHA - BETA) * np.exp(-tau * 4e-3 / T_now)
            m = int(rng.random() < p)
            row.append(tau * 2 + m)
            if m:
                th += b.CYCLE_IN_UNIT * tau
            else:
                kk += 1 / b.UNIT_MS
                th += b.CYCLE_IN_UNIT / 2 * tau
        theta.append(th); k.append(kk)
        if est < b.N_RECORD:
            codes.append(row)
    return dict(fixed_count=count, theta=np.array(theta), k=np.array(k), code=np.array(codes))


# ---------------- C ----------------------------------------------------------------------------
def fake_c(seed=0, asym=0.0, start=0.92):
    rng = np.random.default_rng(seed)
    t = np.array(c.N_PAIRS) * c.PAIR_NS[0] * 1e-3
    F = np.zeros((3, 2, len(t)))
    for j in range(3):
        decay = 0.5 + (start - 0.5) * np.exp(-t / 60)
        F[j, 0] = decay - (asym if j == 0 else 0) * t / t[-1]
        F[j, 1] = decay + (asym if j == 0 else 0) * t / t[-1]
    return dict(p_e=1 - rng.binomial(c.N_SHOTS, np.clip(F, 0, 1)) / c.N_SHOTS)


# ---------------- D ----------------------------------------------------------------------------
def fake_d(seed=0, base=0.05, residual=None):
    """residual(setting index) is the extra e-like fraction for prepared g."""
    rng = np.random.default_rng(seed)
    n, shots = len(d.SETTINGS), d.N_SHOTS
    I, Q = rng.normal(0, 6e-5, (n, shots, 2)), rng.normal(0, 6e-5, (n, shots, 2))
    for i in range(n):
        extra = residual(i) if residual else 0.0
        e_g = rng.random(shots) < base + extra
        e_e = rng.random(shots) < 0.92
        I[i, :, 0] += 2.84e-4 + e_g * 3.2e-4
        I[i, :, 1] += 2.84e-4 + e_e * 3.2e-4
    return dict(I=I, Q=Q)


def expect(name, report, code):
    assert report["code"] == code, (name, report["code"], code, {k: v for k, v in report.items() if not isinstance(v, list)})
    print(f"  {name}: {code}")


def main():
    before = common.fingerprint()
    print("build, serialize, and budget")
    from qm import generate_qua_script
    for mod in (a, b, c, d):
        machine, qubit = common.load_machine("Q6")
        prog = mod.build(machine, qubit)
        script = generate_qua_script(prog, machine.generate_config())
        nominal, upper = mod.estimate(qubit)
        high = upper + common.OVERHEAD_S[1]
        assert high < common.JOB_TIMEOUT_S <= common.TOKEN_CAP_S, (mod.__name__, high)
        print(f"  {mod.__name__}: {nominal:.2f}-{upper:.2f} s pulses, total {nominal + common.OVERHEAD_S[0]:.1f}-{high:.1f} s, script {len(script)} chars")

    machine, qubit = common.load_machine("Q6")
    print("A outcomes")
    expect("clean dips", a.analyse(fake_a(qubit, dips=(30, 70)), qubit, tmp()), "TLS_SEEN")
    expect("telegraph", a.analyse(fake_a(qubit, telegraph=50), qubit, tmp()), "TLS_SEEN")
    expect("flat", a.analyse(fake_a(qubit), qubit, tmp()), "FLAT")
    expect("bad flux", a.analyse(fake_a(qubit, flux_bad=True), qubit, tmp()), "FLUX_PROBLEM")
    expect("dead", a.analyse(fake_a(qubit, dead=True), qubit, tmp()), "STOP_CONTROL")
    false_alarms = sum(a.analyse(fake_a(qubit, seed=s), qubit, tmp())["code"] != "FLAT" for s in range(30))
    print(f"  false alarms on a flat chip: {false_alarms}/30")

    print("B outcomes")
    r = b.analyse(fake_b(qubit), qubit, tmp())
    expect("static", r, "STATIC")
    print(f"  reference T1 {r['reference']['T1_us']:.1f} us, real-time median {r['median_rt_us']:.1f} us, offline posterior {r['median_exact_us']:.1f} us (true {T1_US}), {r['ms_per_estimate']:.2f} ms per estimate")
    expect("switching", b.analyse(fake_b(qubit, seed=1, switching=True), qubit, tmp()), "FLUCTUATION_SEEN")
    expect("dead", b.analyse(fake_b(qubit, dead=True), qubit, tmp()), "STOP_CONTROL")
    false_alarms = sum(b.analyse(fake_b(qubit, seed=s + 10), qubit, tmp())["code"] != "STATIC" for s in range(20))
    print(f"  false alarms on a static qubit: {false_alarms}/20")

    print("C outcomes")
    expect("asymmetric", c.analyse(fake_c(asym=0.08), qubit, tmp()), "ASYM_SEEN")
    expect("no effect", c.analyse(fake_c(), qubit, tmp()), "NO_DIFFERENCE")
    expect("dead", c.analyse(fake_c(start=0.5), qubit, tmp()), "STOP_CONTROL")
    false_alarms = sum(c.analyse(fake_c(seed=s), qubit, tmp())["code"] != "NO_DIFFERENCE" for s in range(100))
    print(f"  false alarms with no effect: {false_alarms}/100")

    print("D outcomes")
    expect("nothing", d.analyse(fake_d(), qubit, tmp()), "NO_RESIDUAL")
    expect("qubit changed", d.analyse(fake_d(base=0.22), qubit, tmp()), "QUBIT_CHANGED")
    expect("short", d.analyse(fake_d(residual=lambda i: 0.2 if 4 <= i <= 6 else 0.0), qubit, tmp()), "SHORT_RESIDUAL")
    expect("lingering", d.analyse(fake_d(residual=lambda i: 0.17 if 4 <= i <= 9 else 0.0), qubit, tmp()), "LINGERING_RESIDUAL")
    false_alarms = sum(d.analyse(fake_d(seed=s), qubit, tmp())["code"] != "NO_RESIDUAL" for s in range(100))
    print(f"  false alarms with no residual: {false_alarms}/100")

    print("the real cloud path, with only IQCC_Cloud replaced")
    import iqcc_cloud_client.qmm_cloud as qc
    sent = []

    class FakeCloud:
        def __init__(self, quantum_computer_backend, **kw):
            assert quantum_computer_backend == "qolab"

        def execute(self, program, config, terminal_output=False, options={}):
            assert options["timeout"] == common.JOB_TIMEOUT_S, options
            sent.append(program)
            v = np.asarray(fake_a(qubit)["count"], float)
            w = np.empty(v.shape, dtype=[("value", float)]); w["value"] = v     # structured, as some fetches return
            return dict(result={"n": np.array(0), "count": w}, stdout="", stderr="")

    real = qc.IQCC_Cloud
    qc.IQCC_Cloud = FakeCloud
    try:
        ledger = tmp() / "ledger.json"
        machine, qubit = common.load_machine("Q6")
        prog = a.build(machine, qubit)
        data = common.cloud_runner(machine, machine.generate_config(), ledger)(prog)
        entries = common.read_ledger(ledger)
        assert len(sent) == 1 and entries[0]["ok"] and entries[0]["wall_s"] is not None, entries
        expect("through cloud path", a.analyse(data, qubit, tmp()), "FLAT")
    finally:
        qc.IQCC_Cloud = real

    print("the cap")
    ledger = tmp() / "ledger.json"
    ledger.write_text('[{"timeout_s": 30, "wall_s": 35.0, "ok": true}]')

    class Machine:
        def connect(self):
            raise AssertionError("reached the machine")
    try:
        common.cloud_runner(Machine(), {}, ledger)(None)
        raise AssertionError("job was not refused")
    except RuntimeError as e:
        assert "refused" in str(e)
        print("  refused at 35 s spent + 30 s timeout")
    ledger.write_text('[{"timeout_s": 30, "wall_s": null, "ok": false}, {"timeout_s": 30, "wall_s": null, "ok": false}]')
    assert common.ledger_spent(common.read_ledger(ledger)) == 60
    print("  an attempt that never reported counts at its full timeout")

    assert common.fingerprint() == before, "state or wiring changed"
    print("\nall checks passed; state.json and wiring.json unchanged")


if __name__ == "__main__":
    main()
