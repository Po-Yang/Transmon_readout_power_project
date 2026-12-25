# %% {Imports}
import argparse, datetime, json, pathlib, sys
from typing import List, Literal, Optional

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "experiments"))
import common                      # noqa: E402
import profiles                    # noqa: E402
import h_gef_blobs as hg           # noqa: E402
import trace1_calib                # noqa: E402
import trace1b_stark               # noqa: E402
import trace2_thresholds           # noqa: E402
import trace3_residual             # noqa: E402
import trace4_rivals               # noqa: E402
import trace5_fdecay               # noqa: E402
import trace6_review               # noqa: E402

from qualibrate import NodeParameters, QualibrationNode                                       # noqa: E402
from qualibration_libs.parameters import CommonNodeParameters, QubitsExperimentNodeParameters  # noqa: E402
from quam_config import Quam                                                                   # noqa: E402

# %% {Node initialisation}
description = """
        READOUT TRACE: what strong readout does to a transmon, and what it leaves behind
One node for the seven experiments of the PHYS 763 final project, chosen with the parameter `experiment`:
    calib       resonator spectroscopy of g and e (kappa, 2 chi), T1, ac-Stark Ramsey, SNR and fidelity against power
    stark       ac-Stark Ramsey at small amplitudes, with a 2 us and a 200 ns drive (photon number at the readout amplitude)
    thresholds  prepared g, 2 us resonator pulse at 10 amplitudes x 7 offsets; amplitude where g starts to read as excited
    residual    prepared g, pulse at 4 amplitudes, wait 3-700 us, read with and without pi; populations and their decay
    rivals      low-power resonator spectroscopy 10, 100, 300 us after a pulse at the power limit
    fdecay      e-f spectroscopy and Rabi, then a prepared |f> read three ways (none, pi_ge, pi_ef + pi_ge)
    review      for the peer reviews: |e> lifetime after the pulse (swap difference), residual at the power limit
                fitted with changed |e> and higher-level rates, and a 0.5 dB amplitude sweep at the readout
                frequency; needs no other run
Every resonator pulse stays at or below -20 dBm. The calibration state is only read: all changes (a strong readout pulse,
a 200 ns drive, an e-f pulse, the XY LO at 5.0 GHz for fdecay) exist in memory for this run.

Token safety: each experiment has a ledger in out/<job>/token_ledger.json and refuses to submit a job that could take it
past `token_cap_s`. `simulate=True` only builds the QUA program and writes it to a file; it never connects.
`reanalyse_run` reruns the analysis on a saved run folder without the device.

Prerequisites: resonator spectroscopy (02a), qubit spectroscopy (03a), power Rabi (04b). thresholds and stark read the
resonance and kappa from the newest calib run, so run calib first.

State update: none.
"""


class Parameters(NodeParameters, CommonNodeParameters, QubitsExperimentNodeParameters):
    qubits: Optional[List[str]] = [common.DEFAULT_QUBIT]
    """The qubit to measure (one). Default ["q2"] on the temporary testbed; the paper's data are from Q6 on Qolab Start."""
    multiplexed: bool = False
    experiment: Literal["calib", "stark", "thresholds", "residual", "rivals", "fdecay", "review"] = "calib"
    """Which experiment to run."""
    anharm_mhz: Optional[float] = None
    """fdecay only: e-f line below the g-e line, to skip the e-f spectroscopy."""
    a_pi_ef: Optional[float] = None
    """fdecay only: e-f pi-pulse amplitude scale, to skip the e-f Rabi."""
    token_cap_s: int = 60
    """Most seconds this experiment's ledger may spend, over all its runs."""
    reanalyse_run: Optional[str] = None
    """Path to a saved run folder (out/<job>/run_*): rerun the analysis only."""
    shot_divisor: int = 1
    """review only: divide every row's shots by this (a timing probe, 10 s timeout, not analysed)."""
    same_core: bool = False
    """In memory only: put the qubit's xy and resonator on one core, as Q6's state did (q2's state assigns none)."""
    save_to_storage: bool = False
    """Also save the node to the QUAlibrate storage. The run folder in out/ is always written."""


JOBS = {"calib": trace1_calib, "stark": trace1b_stark, "thresholds": trace2_thresholds, "residual": trace3_residual,
        "rivals": trace4_rivals, "fdecay": trace5_fdecay, "review": trace6_review}
FOLDERS = {"calib": "trace1_calib", "stark": "trace1b_stark", "thresholds": "trace2_thresholds", "residual": "trace3_residual",
           "rivals": "trace4_rivals", "fdecay": "trace5_fdecay", "review": "trace6_review"}
GOOD = {"CALIBRATED", "MEASURED", "PROBE"}

node = QualibrationNode[Parameters, Quam](
    name="readout_trace",
    description=description,
    parameters=Parameters(),
    machine=Quam.load(str(common.STATE_DIR)),
)


# %% {Command line, when run as a script}
@node.run_action(skip_if=node.modes.external)
def custom_param(node: QualibrationNode[Parameters, Quam]):
    """python readout_trace.py --experiment calib [--execute | --reanalyse out/trace1_calib/run_...] [--qubit q2]"""
    ap = argparse.ArgumentParser()
    ap.add_argument("--experiment", choices=list(JOBS))
    ap.add_argument("--qubit")
    ap.add_argument("--execute", action="store_true")
    ap.add_argument("--reanalyse")
    ap.add_argument("--anharm-mhz", type=float)
    ap.add_argument("--a-pi", type=float)
    ap.add_argument("--shot-divisor", type=int, default=1)
    ap.add_argument("--same-core", action="store_true")
    args, _ = ap.parse_known_args()
    node.parameters.shot_divisor = args.shot_divisor
    node.parameters.same_core = node.parameters.same_core or args.same_core
    if args.experiment:
        node.parameters.experiment = args.experiment
    if args.qubit:
        node.parameters.qubits = [args.qubit]
    node.parameters.anharm_mhz, node.parameters.a_pi_ef = args.anharm_mhz, args.a_pi
    node.parameters.reanalyse_run = args.reanalyse
    node.parameters.simulate = not (args.execute or args.reanalyse)
    node.namespace["confirm_on_terminal"] = args.execute


# %% {Create_QUA_program}
@node.run_action(skip_if=node.parameters.reanalyse_run is not None)
def create_qua_program(node: QualibrationNode[Parameters, Quam]):
    """Build the QUA program(s), write them to out/<job>/node_dry_run_*.py, and estimate the token time."""
    from qm import generate_qua_script
    exp = node.parameters.experiment
    assert common.is_qolab(node.machine), "not a Qolab backend"
    qubit = node.machine.qubits[node.parameters.qubits[0]]
    profiles.apply(qubit.name)
    profiles.prepare(qubit)
    if node.parameters.same_core:
        qubit.xy.core = qubit.resonator.core = qubit.name
    trace6_review.SHOT_DIVISOR = node.parameters.shot_divisor
    job = JOBS[exp]
    out = common.out_root(qubit.name) / FOLDERS[exp]
    out.mkdir(parents=True, exist_ok=True)
    if exp == "fdecay":
        hg.prepare(qubit)
        g_anharm, g_api = profiles.ef_guess(qubit.name)
        guess_anharm, guess_api = node.parameters.anharm_mhz or g_anharm, node.parameters.a_pi_ef or g_api
        progs = {"spec": hg.spec_program(node.machine, qubit), "rabi": hg.rabi_program(node.machine, qubit, guess_anharm),
                 "decay": trace5_fdecay.decay_program(node.machine, qubit, guess_anharm, guess_api)}
        pulses = trace5_fdecay.estimate(qubit)
        n_jobs = 3 - bool(node.parameters.anharm_mhz) - bool(node.parameters.a_pi_ef)
        pulses = pulses[3 - n_jobs:]
    else:
        progs = {"main": job.build(node.machine, qubit)}
        pulses = [job.estimate(qubit)[0]]
    config = node.machine.generate_config()
    for name, prog in progs.items():
        (out / f"node_dry_run_{name}.py").write_text(generate_qua_script(prog, config))
    low = sum(pulses) + len(pulses) * common.OVERHEAD_S[0]
    high = sum(pulses) * common.SLOPE_MAX + len(pulses) * common.OVERHEAD_S[1]
    spent = common.ledger_spent(common.read_ledger(common.ledger_file(out, node.machine)))
    cap = common.limits(node.machine, common.JOB_TIMEOUT_S, node.parameters.token_cap_s)[1]
    node.namespace.update(qubit=qubit, progs=progs, out=out, token=(low, high))
    node.log(f"{exp} on {qubit.name}: {len(progs)} program(s) built; token about {low:.0f}-{high:.0f} s; "
             f"this experiment has spent {spent:.1f} of {cap} s")


# %% {Execute}
@node.run_action(skip_if=node.parameters.simulate or node.parameters.reanalyse_run is not None)
def execute_qua_program(node: QualibrationNode[Parameters, Quam]):
    """Submit through the ledger, which refuses any job that could pass the cap, and save the raw data."""
    exp, qubit, out = node.parameters.experiment, node.namespace["qubit"], node.namespace["out"]
    if node.namespace.get("confirm_on_terminal"):
        low, high = node.namespace["token"]
        timeout = common.limits(node.machine, common.JOB_TIMEOUT_S, node.parameters.token_cap_s)[0]
        timeout = 10 if node.parameters.shot_divisor > 1 else timeout
        print(f"\nThis spends the shared token: about {low:.0f}-{high:.0f} s, at most {timeout} s per job.")
        if common.is_testbed(node.machine):
            print(f"Testbed: speed not yet measured; {common.testbed_spent():.0f} of {common.TESTBED_QUOTA_S} s spent so far.")
        if input("Type RUN to submit: ").strip() != "RUN":
            raise SystemExit("Not submitted.")
    config = node.machine.generate_config()
    timeout = trace5_fdecay.JOB_TIMEOUT_S if exp == "fdecay" else common.JOB_TIMEOUT_S
    timeout, cap = common.limits(node.machine, timeout, node.parameters.token_cap_s)
    if node.parameters.shot_divisor > 1:
        timeout = 10
    runner = common.cloud_runner(node.machine, config, common.ledger_file(out, node.machine), timeout=timeout, cap=cap)
    run_dir = out / datetime.datetime.now().strftime("run_%Y%m%d_%H%M%S")
    run_dir.mkdir(parents=True)
    common.snapshot_state(run_dir)
    node.namespace["run_dir"] = run_dir
    if exp == "fdecay":
        node.namespace["report"] = trace5_fdecay.run_all(node.machine, qubit, runner, run_dir,
                                                        node.parameters.anharm_mhz, node.parameters.a_pi_ef)
    else:
        data = runner(node.namespace["progs"]["main"])
        np.savez(run_dir / "raw.npz", **data)
        node.namespace["data"] = data


# %% {Load_saved_run}
@node.run_action(skip_if=node.parameters.reanalyse_run is None)
def load_data(node: QualibrationNode[Parameters, Quam]):
    """Load a saved run folder; the new analysis goes into a subfolder so the original report stays as it was."""
    exp = node.parameters.experiment
    _, qubit = common.load_machine(node.parameters.qubits[0])      # for Q6 the saved Qolab Start state, not the current one
    if exp == "fdecay":
        hg.prepare(qubit)
    else:
        common.add_readout_hi(qubit)
        if exp == "stark":
            trace1b_stark.add_short(qubit)
    src = pathlib.Path(node.parameters.reanalyse_run)
    name = "job3_decay.npz" if exp == "fdecay" else "raw.npz"
    node.namespace.update(qubit=qubit, data=dict(np.load(src / name, allow_pickle=True)),
                          run_dir=src / datetime.datetime.now().strftime("reanalysis_%Y%m%d_%H%M%S"))
    node.namespace["run_dir"].mkdir()


# %% {Analyse_data}
@node.run_action(skip_if=node.parameters.simulate)
def analyse_data(node: QualibrationNode[Parameters, Quam]):
    """The experiment's own analysis; a warm fridge stops it."""
    exp, qubit, run_dir = node.parameters.experiment, node.namespace["qubit"], node.namespace["run_dir"]
    report = node.namespace.get("report")
    if report is None:
        data = node.namespace["data"]
        fridge = common.fridge_temperatures(data)
        mxc = (fridge or {}).get("MCX_flange")
        if mxc is not None and mxc > common.MAX_MXC_K:
            report = dict(code="FRIDGE_WARM", qubit=qubit.name, fridge=fridge, message=f"mixing chamber at {mxc:.3g} K: not analysed")
        elif exp == "fdecay":
            report = trace5_fdecay.analyse_decay(data["I"], data["Q"], run_dir)
        elif node.parameters.shot_divisor > 1:
            qpu = data.get("__qpu_execution_time_seconds")
            qpu = float(np.asarray(qpu).item()) if qpu is not None else None
            est = JOBS[exp].estimate(qubit)[0]
            report = dict(code="PROBE", qubit=qubit.name, shot_divisor=node.parameters.shot_divisor, qpu_s=qpu,
                          same_core=node.parameters.same_core,
                          estimate_s=est, ratio=qpu / est if qpu else None, n_values=int(np.size(data.get("I", []))),
                          message=f"timing probe: QPU {qpu} s against {est:.2f} s computed", fridge=fridge)
        else:
            report = JOBS[exp].analyse(data, qubit, run_dir)
            report["fridge"] = fridge
    (run_dir / "report.json").write_text(json.dumps(report, indent=1, default=float))
    node.results["report"] = json.loads(json.dumps({k: v for k, v in report.items() if not isinstance(v, list)}, default=float))
    node.results["run_folder"] = str(run_dir)
    node.outcomes = {qubit.name: "successful" if report.get("code") in GOOD else "failed"}
    node.log(f"{report.get('code')}: {report.get('message')}  ({run_dir})")


# %% {Update_state}
# This node never changes the calibration state.


# %% {Save_results}
@node.run_action(skip_if=not node.parameters.save_to_storage)
def save_results(node: QualibrationNode[Parameters, Quam]):
    node.save()
