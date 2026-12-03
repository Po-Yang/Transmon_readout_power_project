# Readout Power Limits and the Long-Lived Trace of Strong Readout in a Transmon

Code and data for the project.  The paper is in `paper/draft.tex`.

Readout power is usually chosen for signal-to-noise ratio, but above some power the readout drive itself excites the
transmon. Custom QUA sequences on the Qolab platform map where that happens on one transmon (Q6) and what a strong
pulse leaves behind.

**The new QUAlibrate node:** [`node/readout_trace.py`](node/readout_trace.py), which runs all six experiments (see
[The QUAlibrate node](#the-qualibrate-node)).

## Results

- **Threshold.** Across seven drive frequencies, the photon number at which |g⟩ starts to read as excited follows a
  Lorentzian of the resonator linewidth, which excludes a frequency-independent threshold. The onset lies at
  n̄ ≈ 650 (2.2 n_crit) in linear-response units, 2.5–3.6 dB above the calibrated readout.
- **What remains.** After a pulse at the power limit (6.8 times the readout amplitude), the excitation takes
  1.85 ± 0.25 T1 to return to |g⟩, as a cascade from the third or fourth level would, but |e⟩ peaks at 0.20 instead of
  0.36. A prepared |f⟩ does follow the cascade, so the missing population lies in higher levels.
- **Resonator.** 100 µs after the pulse, resonator spectroscopy shows a second dip whose weight matches the population
  above |e⟩. As that population empties without filling |e⟩, the dip more likely comes from highly excited states than
  from levels 2 and 3.

![Thresholds](paper/figs/fig2_thresholds.png)

*(a) Excited fraction of prepared |g⟩ above the no-pulse baseline versus photon number, for seven drive offsets.
(b) Threshold versus drive offset: a Lorentzian of the resonator linewidth (κ fixed), not a constant. (c) Resonance pull
at the threshold, between the low-photon Kerr estimate K n̄ and the full-transmon calculation.*

![Residual](paper/figs/fig3_residual.png)

*Population above |e⟩ (blue) and in |e⟩ (orange) after pulses of amplitude a = 1.5 to 6.8, with the cascade fit
(dashed) and a π-immune level (green); titles give the χ² of each. Right: a prepared |f⟩, which follows the cascade.*

![Resonator after the pulse](paper/figs/fig4_rivals.png)

*Resonator spectroscopy 10, 100, and 300 µs after a pulse at a = 6.8 (black), with the |g⟩ reference (gray). Blue: the
|g⟩ dip plus a second dip (dotted line); dashed: one shifted, broadened dip. Ticks: computed dips for levels k = 2 and 3
and the bare resonator. At 100 µs the second dip lies near the bare resonator, and its weight matches the population
above |e⟩.*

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
The code reads the calibration state from `../qolab-start`, so clone this repository as `final_project_tests` in the
folder that holds `qolab-start`, and run every command from the `qolab-start` folder so that its virtual environment is
used:

```bash
git clone https://github.com/Po-Yang/Transmon_readout_power_project.git final_project_tests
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
