"""Shared plumbing for the four feasibility tests.

The live state is only read: anything added to the machine stays in memory and nothing is saved back.
Without --execute nothing connects. With --execute the script asks first, and the per-test ledger refuses
any job that could take that test past TOKEN_CAP_S, counting failed attempts too.

    cd qolab-start
    .venv/bin/python ../final_project_tests/pretests/a_tls_map.py                # no token
    .venv/bin/python ../final_project_tests/pretests/a_tls_map.py --execute      # spends token
"""
import argparse, datetime, hashlib, json, pathlib, time
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]            # repository folder
STATE_DIR = ROOT.parent / "qolab-start/qualibration_graphs/superconducting/calibrations/1Q_calibrations/quam_state"
OUT = ROOT / "out"

TOKEN_CAP_S = 60                 # per test, over all attempts
JOB_TIMEOUT_S = 30               # sent with the job; the client raises when the server reports it
OVERHEAD_S = (3.5, 7.8)          # measured on the 2026-11-03 Q6 job; largest wall clock minus pulses in 9 older runs
SLOPE_MAX = 1.16                 # largest measured/computed time ratio in the T1 runs
# Temporary testbed (from 2026-12-15): 10 min of executing time per person. Three review jobs hung there until their
# timeouts because q2's xy and resonator had no common core (profiles.SAME_CORE); with one, a probe of 0.86 s of
# pulses took 1.84 s of QPU time, and 100 readouts took 1.23 s, so the speed matches the estimate plus ~1.2 s.
TESTBED_QUOTA_S = 600
TESTBED_RESERVE_S = 60           # plan nothing past 540 s
TESTBED_TIMEOUT_S = 40           # per job; a job is charged only for the time it executes
TESTBED_CAP_S = 250              # per experiment, over all attempts (review lost 155 s to the hang)
DEPLETION_NS = 3000
BASE_OP = "readout_hi"
BASE_SCALE = 4.5
STRONG_NS = 2000                 # length of every strong resonator pulse; Q6's readout was this long, q2's is 8 us
DEFAULT_QUBIT = "q2"             # on the temporary testbed (q1-q3) from 2026-12-15; the paper's Q6 was on Qolab Start


def backend(machine):
    return machine.network["qmm_settings"]["backend"]


def is_qolab(machine):
    return str(backend(machine)).startswith("qolab")


Q6_STATE_DIR = ROOT.parent / "quam_state_backup_Q6_20261202"   # Qolab Start state, kept outside the repository


def load_machine(qubit_name=DEFAULT_QUBIT, state_dir=None):
    """The live state, or the saved Qolab Start state for Q6 (offline checks and reanalysis only)."""
    from quam_config import Quam
    import profiles
    if state_dir is None:
        state_dir = Q6_STATE_DIR if qubit_name == "Q6" else STATE_DIR
    machine = Quam.load(str(state_dir))
    assert is_qolab(machine), "not a Qolab backend"
    qubit = machine.qubits[qubit_name]
    profiles.apply(qubit_name)
    profiles.prepare(qubit)
    return machine, qubit


def out_root(qubit_name):
    """Q6 (Qolab Start, the paper) keeps out/; every other qubit has its own folder, e.g. out_q2/."""
    return OUT if qubit_name == "Q6" else ROOT / f"out_{qubit_name}"


def is_testbed(machine):
    return backend(machine) != "qolab"


def limits(machine, timeout, cap):
    """(job timeout, cap per experiment): the testbed's own, or the ones given for Qolab Start."""
    return (TESTBED_TIMEOUT_S, TESTBED_CAP_S) if is_testbed(machine) else (timeout, cap)


def ledger_file(out_dir, machine):
    """One token ledger per job and device: Qolab Start keeps the old name, the testbed (new token) has its own."""
    return pathlib.Path(out_dir) / ("token_ledger.json" if backend(machine) == "qolab" else "token_ledger_testbed.json")


def add_readout_hi(qubit):
    from quam.components.pulses import SquareReadoutPulse
    ro = qubit.resonator.operations["readout"]
    qubit.resonator.operations[BASE_OP] = SquareReadoutPulse(
        length=STRONG_NS, amplitude=ro.amplitude * BASE_SCALE, digital_marker=ro.digital_marker,
        integration_weights_angle=ro.integration_weights_angle)


def fingerprint(state_dir=STATE_DIR):
    return {f: hashlib.sha256((pathlib.Path(state_dir) / f).read_bytes()).hexdigest()
            for f in ("state.json", "wiring.json")}


NETWORK_KEEP = ("port", "cloud", "qmm_class", "use_custom_qmm")   # every other network entry is a connection detail


def snapshot_state(run_dir, state_dir=STATE_DIR):
    """Keep the state and wiring each run used, so the analysis can be reproduced after the state changes.
    The wiring is saved without its connection details (host, cluster, IPs, backend names)."""
    import shutil
    shutil.copy2(pathlib.Path(state_dir) / "state.json", pathlib.Path(run_dir) / "used_state.json")
    wiring = json.loads((pathlib.Path(state_dir) / "wiring.json").read_text())
    wiring["network"] = {k: (v if k in NETWORK_KEEP else "<redacted>") for k, v in wiring.get("network", {}).items()}
    (pathlib.Path(run_dir) / "used_wiring.json").write_text(json.dumps(wiring, indent=4))


def read_ledger(path):
    return json.loads(path.read_text()) if path.exists() else []


def ledger_spent(entries):
    """Executing time when the client reported it (+1 s for its 1 s polling); otherwise the wall time, which includes
    the queue; an attempt with neither counts at its full timeout."""
    def one(e):
        if e.get("exec_s") is not None:
            return e["exec_s"] + 1
        return e["wall_s"] if e["wall_s"] is not None else e["timeout_s"]
    return sum(one(e) for e in entries)


def testbed_spent():
    return sum(ledger_spent(read_ledger(p)) for p in ROOT.glob("out*/*/token_ledger_testbed.json"))


def _values(x):
    x = np.asarray(x)
    return x["value"] if x.dtype.names else x


def cloud_runner(machine, config, ledger_path, timeout=JOB_TIMEOUT_S, cap=TOKEN_CAP_S):
    """Submit one job, with the ledger written before the job can spend anything."""
    from qualang_tools.multi_user import qm_session

    def run(prog):
        import rich.console
        entries = read_ledger(ledger_path)
        spent = ledger_spent(entries)
        if spent + timeout > cap:
            raise RuntimeError(f"refused: {spent:.1f} s spent + {timeout} s timeout > {cap} s cap")
        if ledger_path.name == "token_ledger_testbed.json":
            total = testbed_spent()
            if total + timeout > TESTBED_QUOTA_S - TESTBED_RESERVE_S:
                raise RuntimeError(f"refused: {total:.1f} s spent on the testbed + {timeout} s timeout > "
                                   f"{TESTBED_QUOTA_S - TESTBED_RESERVE_S} s")
        entry = dict(start=datetime.datetime.now().isoformat(), timeout_s=timeout, wall_s=None, exec_s=None, ok=False)
        entries.append(entry)
        ledger_path.parent.mkdir(parents=True, exist_ok=True)
        ledger_path.write_text(json.dumps(entries, indent=1))
        t0 = time.time()
        marks, log = {}, rich.console.Console.log

        def marked(console, *objects, **kw):          # the client logs when the task starts and stops executing
            text = " ".join(map(str, objects))
            for key, word in (("start", "Execution started"), ("end", "Execution finished")):
                if word in text:
                    marks[key] = time.time()
            return log(console, *objects, **kw)
        rich.console.Console.log = marked
        try:
            qmm = machine.connect()
            with qm_session(qmm, config, timeout=120) as qm:
                job = qm.execute(prog, options={"timeout": timeout})
            handles = job.result_handles
            handles.wait_for_all_values()
            data = {k: _values(handles.get(k).fetch_all()) for k in handles.keys() if k != "n"}
            entry["ok"] = True
            return data
        finally:
            rich.console.Console.log = log
            entry["wall_s"] = time.time() - t0      # includes connecting and queueing, so it overstates the token
            if "start" in marks and "end" in marks:
                entry["exec_s"] = marks["end"] - marks["start"]
            ledger_path.write_text(json.dumps(entries, indent=1))
    return run


MAX_MXC_K = 0.05                 # mixing chamber above this: the device is not cold and nothing is usable


def fridge_temperatures(data):
    """Temperatures in kelvin from the __fridge_info the backend returns with every job, or None."""
    info = data.get("__fridge_info")
    if info is None:
        return None
    if isinstance(info, np.ndarray):
        info = info.item()
    try:
        return {k: float(v["temperature_kelvin"]) for k, v in info.items()}
    except (AttributeError, KeyError, TypeError):
        return None


def balanced_threshold(x_g, x_e):
    values = np.unique(np.concatenate((x_g, x_e)))
    candidates = np.concatenate(([-np.inf], (values[:-1] + values[1:]) / 2, [np.inf]))
    x_g, x_e = np.sort(x_g), np.sort(x_e)
    error = ((len(x_g) - np.searchsorted(x_g, candidates, side="right")) / len(x_g)
             + np.searchsorted(x_e, candidates, side="right") / len(x_e)) / 2
    return float(np.median(candidates[error == error.min()]))


def figure():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    return plt


def run_cli(name, build, estimate, analyse, description=""):
    """build(machine, qubit) -> program; estimate(qubit) -> (nominal, upper) pulse seconds;
    analyse(data, qubit, out_dir) -> report with 'code' and 'message'."""
    ap = argparse.ArgumentParser(description=description)
    ap.add_argument("--execute", action="store_true", help="submit to the machine and spend the shared token")
    ap.add_argument("--qubit", default=DEFAULT_QUBIT)
    args = ap.parse_args()
    before = fingerprint()
    machine, qubit = load_machine(args.qubit)
    prog = build(machine, qubit)
    config = machine.generate_config()
    out = out_root(args.qubit) / name
    out.mkdir(parents=True, exist_ok=True)
    from qm import generate_qua_script
    (out / "dry_run.py").write_text(generate_qua_script(prog, config))
    nominal, upper = estimate(qubit)
    ledger = ledger_file(out, machine)
    timeout, cap = limits(machine, JOB_TIMEOUT_S, TOKEN_CAP_S)
    low, high = nominal + OVERHEAD_S[0], upper + OVERHEAD_S[1]
    print(f"\n{name}: qubit {args.qubit}, program built and serialized")
    print(f"TOKEN  pulses {nominal:.2f}-{upper:.2f} s, total {low:.1f}-{high:.1f} s, "
          f"cap {cap} s, spent on this test {ledger_spent(read_ledger(ledger)):.1f} s")
    assert high < timeout, (high, timeout)
    if args.execute:
        print(f"\nThis spends the shared token: about {low:.0f}-{high:.0f} s, at most {timeout} s, never past {cap} s on this test.")
        if input("Type RUN to submit: ").strip() != "RUN":
            print("Not submitted.")
            return
        data = cloud_runner(machine, config, ledger, timeout=timeout, cap=cap)(prog)
        run_dir = out / datetime.datetime.now().strftime("run_%Y%m%d_%H%M%S")
        run_dir.mkdir(parents=True)
        snapshot_state(run_dir)
        np.savez(run_dir / "raw.npz", **data)
        fridge = fridge_temperatures(data)
        if fridge:
            print("fridge: " + ", ".join(f"{k} {v:.3g} K" for k, v in fridge.items()))
        mxc = (fridge or {}).get("MCX_flange", (fridge or {}).get("MXC_flange"))
        if mxc is not None and mxc > MAX_MXC_K:
            report = dict(code="FRIDGE_WARM", qubit=qubit.name, fridge=fridge,
                          message=f"mixing chamber at {mxc:.3g} K: the device is not cold, so this run is not analysed")
        else:
            report = analyse(data, qubit, run_dir)
            report["fridge"] = fridge
        (run_dir / "report.json").write_text(json.dumps(report, indent=1))
        print(json.dumps({k: v for k, v in report.items() if not isinstance(v, list)}, indent=1))
        print(f"\n{report['code']}: {report['message']}")
    assert fingerprint() == before, "state or wiring changed"
    print("state.json and wiring.json unchanged")
