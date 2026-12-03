# Readout Power Limits and the Long-Lived Trace of Strong Readout in a Transmon

Code and data for the PHYS 763 final project (Po-Yang Chen). The paper is in `paper/draft.tex`.

## Layout

| Folder | Contents |
|---|---|
| `node/` | the QUAlibrate node `readout_trace.py` |
| `experiments/` | the QUA programs and analyses of the six experiments, and the shared code (`common.py`, `trace_common.py`) |
| `paper/` | the paper, its figures, and the scripts that compute every number and figure |
| `tests/` | offline checks of the analyses against synthetic data |
| `pretests/` | the feasibility tests run before the main experiments (Appendix C of the paper), with their checks |
| `out/` | raw data, reports, and figures of every run |

## Requirements

The code runs in the environment of `qolab-start` at commit `a0cff53` (quam 0.6.0, quam-builder 0.5.0, qm-qua 1.4.1).
Clone this repository as `final_project_tests` next to `qolab-start`, and run every command from the `qolab-start`
folder, so that its virtual environment and calibration state are used:

```bash
git clone https://github.com/Po-Yang/Qolab_readout_power_project.git final_project_tests
```

```
python_Qolab/
  qolab-start/
  final_project_tests/   (this repository)
```

## The QUAlibrate node

`node/readout_trace.py` runs any of the six experiments of the paper. The parameter `experiment` selects one of
`calib`, `stark`, `thresholds`, `residual`, `rivals`, `fdecay`. The node never changes the calibration state.

```bash
.venv/bin/python ../final_project_tests/node/readout_trace.py --experiment thresholds              # build the QUA program only, no connection
.venv/bin/python ../final_project_tests/node/readout_trace.py --experiment thresholds --execute    # submit after a confirmation
.venv/bin/python ../final_project_tests/node/readout_trace.py --experiment thresholds --reanalyse ../final_project_tests/out/trace2_thresholds/run_20261202_145520
```

Run `calib` before `stark` and `thresholds`, which read the resonance and kappa from the newest calib run.
`node/README.md` shows how to list the node in the QUAlibrate interface.

The node imports the programs and analyses from `experiments/`: `trace1_calib.py`, `trace1b_stark.py`, `trace2_thresholds.py`,
`trace3_residual.py`, `trace4_rivals.py`, and `trace5_fdecay.py`, with the models in `trace_common.py`. Every sequence
parameter is a named constant in these files. Every submission passes a ledger (`out/<job>/token_ledger.json`) that
refuses jobs past a set device time (default 60 s per experiment).

## Data

Each run writes `out/<job>/run_<time>/` with the raw single-shot data (`raw.npz`), `report.json`, figures, and copies of
the calibration state and wiring it used. `paper/runs.json` pins the six runs used in the paper.

## Reproducing the paper

Both scripts run offline, without the device:

```bash
.venv/bin/python ../final_project_tests/paper/reanalysis.py     # every number in the text -> out/analysis/paper_numbers.json
.venv/bin/python ../final_project_tests/paper/make_figures.py   # every figure -> paper/figs/
```

`paper/transmon_levels.py` computes the transmon levels, dispersive shifts, and resonator pull from the full cosine
Hamiltonian (Appendix B of the paper).

## Tests

`test_trace.py` and `test_fdecay.py` check the analyses against synthetic data with known parameters; they run offline.

```bash
.venv/bin/python ../final_project_tests/tests/test_trace.py
.venv/bin/python ../final_project_tests/tests/test_fdecay.py
```
