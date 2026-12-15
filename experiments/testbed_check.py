"""Smallest job on the testbed: does any program of ours return its results there?

On 2026-12-15 three review jobs on q2 (17.6, 17.6 and 0.86 s of pulses computed) all ended with "Execution timed out
... while waiting for result streams". This job has none of the review's features: the calibrated readout 100 times,
100 us apart, after the same initialize_qpu, saved as one buffer. About 0.01 s of pulses, 10 s timeout.

    .venv/bin/python ../final_project_tests/experiments/testbed_check.py              # build only
    .venv/bin/python ../final_project_tests/experiments/testbed_check.py --execute    # one job, at most 10 s
"""
import argparse, datetime, json
import numpy as np
import common

N = 100
TIMEOUT_S = 10


def build(machine, qubit):
    from qm.qua import program, declare, declare_stream, for_, save, fixed, stream_processing
    with program() as prog:
        n = declare(int); I = declare(fixed); Q = declare(fixed)
        I_st = declare_stream(); Q_st = declare_stream()
        machine.initialize_qpu(target=qubit)
        with for_(n, 0, n < N, n + 1):
            qubit.resonator.wait(25_000)                       # 100 us
            qubit.resonator.measure("readout", qua_vars=(I, Q))
            save(I, I_st); save(Q, Q_st)
        with stream_processing():
            I_st.buffer(N).save("I")
            Q_st.buffer(N).save("Q")
    return prog


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--execute", action="store_true")
    ap.add_argument("--qubit", default=common.DEFAULT_QUBIT)
    args = ap.parse_args()
    before = common.fingerprint()
    machine, qubit = common.load_machine(args.qubit)
    prog = build(machine, qubit)
    config = machine.generate_config()
    out = common.out_root(qubit.name) / "testbed_check"
    out.mkdir(parents=True, exist_ok=True)
    from qm import generate_qua_script
    (out / "dry_run.py").write_text(generate_qua_script(prog, config))
    ledger = common.ledger_file(out, machine)
    print(f"testbed_check on {qubit.name}: {N} readouts, at most {TIMEOUT_S} s; "
          f"testbed total so far {common.testbed_spent():.0f} of {common.TESTBED_QUOTA_S} s")
    if args.execute:
        if input("Type RUN to submit: ").strip() != "RUN":
            print("Not submitted.")
            return
        run_dir = out / datetime.datetime.now().strftime("run_%Y%m%d_%H%M%S")
        run_dir.mkdir(parents=True)
        common.snapshot_state(run_dir)
        try:
            data = common.cloud_runner(machine, config, ledger, timeout=TIMEOUT_S, cap=60)(prog)
        except TimeoutError:
            (run_dir / "TIMED_OUT.txt").write_text(f"ran past its {TIMEOUT_S} s timeout; no data\n")
            print("\nTIMED OUT: even the smallest program does not return; this is not the review program.")
            raise
        np.savez(run_dir / "raw.npz", **data)
        I = np.asarray(data["I"]).ravel()
        qpu = data.get("__qpu_execution_time_seconds")
        report = dict(code="RETURNED", qubit=qubit.name, n=int(I.size), I_mean=float(I.mean()), I_std=float(I.std()),
                      qpu_s=float(np.asarray(qpu).item()) if qpu is not None else None,
                      message="the smallest program returns: the hang is in something the review program adds")
        (run_dir / "report.json").write_text(json.dumps(report, indent=1))
        print(json.dumps(report, indent=1))
    assert common.fingerprint() == before, "state or wiring changed"


if __name__ == "__main__":
    main()
