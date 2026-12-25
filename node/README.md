# readout_trace node

One QUAlibrate node (`readout_trace.py`) for the six experiments of the PHYS 763 final project, plus `review`, the checks
asked for in peer review. The parameter `experiment` selects one of `calib`, `stark`, `thresholds`, `residual`, `rivals`,
`fdecay`, `review`; the node imports the
programs and analyses from the `trace*.py` files in `../experiments` and never changes the calibration state.

## From the terminal

Run from the `qolab-start` folder so its environment is used.

```bash
.venv/bin/python ../final_project_tests/node/readout_trace.py --experiment thresholds              # build only, no connection
.venv/bin/python ../final_project_tests/node/readout_trace.py --experiment thresholds --execute    # asks for RUN, spends token
.venv/bin/python ../final_project_tests/node/readout_trace.py --qubit Q6 --experiment thresholds --reanalyse ../final_project_tests/out/trace2_thresholds/run_20261202_145520
```

`--qubit`, and for `fdecay` `--anharm-mhz` and `--a-pi`, are optional. Run `calib` before `stark` and `thresholds`,
which read the resonance and kappa from the newest calib run; `review` needs no other run. A calib run from before
2026-12-25 was reported with a linewidth almost twice too large (see Corrections in the main README), so it is analysed
again from its raw data whenever another analysis needs it. The q2 calib run does not resolve the linewidth, so on q2
`stark` and `thresholds` need a new one.

## In the QUAlibrate interface

QUAlibrate lists the nodes of one folder per project. To show this node without touching `qolab-start`, add a project
that points its calibration library here and keeps the same state, then select it in the interface:

```toml
# ~/.qualibrate/projects/final_project/config.toml
[qualibrate.storage]
location = "/path/to/final_project_tests/out/qualibrate_storage"

[qualibrate.calibration_library]
folder = "/path/to/final_project_tests/node"

[quam]
state_path = "/path/to/qolab-start/qualibration_graphs/superconducting/calibrations/1Q_calibrations/quam_state"
```

In the interface there is no RUN prompt: the ledger in `out/<job>/token_ledger.json` is the guard, refusing any job
that could take that experiment past `token_cap_s` (default 60 s). `simulate=True` only builds the QUA program; it does
not use the cloud simulator.

## Outputs

Each run writes `out/<job>/run_<time>/` with the raw single-shot data (`raw.npz`), `report.json`, figures, and copies of
the state and wiring it used. A reanalysis writes a `reanalysis_<time>/` subfolder and leaves the original report as it
was. The numbers in the main README come from `../paper/reanalysis.py`, which refines these first-pass analyses (one fit of
the spectroscopy and both Stark drives, reference and T1 uncertainties inside the residual fits).
