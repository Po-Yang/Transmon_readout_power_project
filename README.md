# Readout Power Limits and the Long-Lived Trace of Strong Readout in a Transmon

Code and data for the project. The paper text is not kept in this repository.

Readout power is usually chosen for signal-to-noise ratio, but above some power the readout drive itself excites the
transmon. Custom QUA sequences on the Qolab platform map where that happens on one transmon (Q6) and what a strong
pulse leaves behind.

**The new QUAlibrate node:** [`node/readout_trace.py`](node/readout_trace.py), which runs all six experiments.

## Results

- The threshold follows a Lorentzian of the resonator linewidth; its onset (n̄ ≈ 650 in linear-response units, 2.2 n_crit)
  lies 2.5 dB above the calibrated readout.
- After a pulse at the power limit, the excitation returns to |g⟩ in about 1.85 T1, but |e⟩ collects 0.20 of it instead
  of the 0.36 a cascade predicts. Either |e⟩ decays about twice as fast after the pulse or part of the population
  bypasses |e⟩; these data cannot tell which (the `review` job measures the |e⟩ lifetime after the pulse to decide).
- After the pulse, the resonator spectrum is consistent with a population rather than a changed resonator: from
  100 µs on, the weight of the second dip matches the independently measured population.

![Thresholds](paper/figs/fig2_thresholds.png)
*Thresholds versus photon number and drive frequency.*

![Residual](paper/figs/fig3_residual.png)
*Populations after pulses of increasing amplitude, and a prepared |f⟩ for comparison.*

![Resonator after the pulse](paper/figs/fig4_rivals_tall.png)
*Resonator spectroscopy 10, 100, and 300 µs after the pulse.*

## Layout

| Folder | Contents |
|---|---|
| `node/` | the QUAlibrate node |
| `experiments/` | QUA programs and analyses of the six experiments |
| `paper/` | the paper's figures and the scripts that compute its numbers and figures |
| `tests/` | offline checks of the analyses |
| `pretests/` | feasibility tests run before the main experiments |
| `out/` | raw data of every Q6 run on Qolab Start (`paper/runs.json` lists the six used in the paper) |
| `out_q2/` | q2 on the temporary testbed (2026-12-15), same layout; one result in Appendix B of the paper, none in the figures |

## Usage

The code needs `qolab-start` at commit `a0cff53` (quam 0.6.0, quam-builder 0.5.0, qm-qua 1.4.1) and reads its calibration state. Clone this
repository next to `qolab-start` and run every command from the `qolab-start` folder:

```bash
git clone https://github.com/Po-Yang/Transmon_readout_power_project.git final_project_tests
```

```bash
.venv/bin/python ../final_project_tests/node/readout_trace.py --experiment thresholds              # build the QUA program only
.venv/bin/python ../final_project_tests/node/readout_trace.py --experiment thresholds --execute    # run on the device
.venv/bin/python ../final_project_tests/paper/reanalysis.py      # every number in the paper, offline
.venv/bin/python ../final_project_tests/paper/make_figures.py    # every figure, offline
.venv/bin/python ../final_project_tests/tests/test_trace.py      # offline checks
```

`--experiment` is one of `calib`, `stark`, `thresholds`, `residual`, `rivals`, `fdecay`, and `review` (the peer-review
checks); run `calib` first.

The paper's data are from Q6 on Qolab Start. From 2026-12-15 the default qubit is `q2` on a temporary testbed
(`--qubit q2`); `experiments/profiles.py` holds its grids (power limit only 9.4 dB above its readout, T1 37–68 µs on
2026-12-15, anharmonicity unknown). With `--qubit Q6` the scripts read the saved Qolab Start state, for offline checks only. Every
strong pulse is 2 µs long on both qubits. Tests take `--qubit=Q6` or `--qubit=q2`.

Runs on q2 (2026-12-15, 233 s of testbed time in all): `review` is valid (T1e 37 ± 4 µs after the pulse against
T1 37 ± 3 µs; used in Appendix B of the paper), and so is `calib`. The `fdecay` run is not: its e–f pulse acted as a
g–e π pulse (the qubit stays in |g⟩ at every delay, and the fitted e–f π amplitude equals that of x180), probably
because the xy frequency update did not take effect on the testbed. This was not pursued.
[`node/README.md`](node/README.md) covers reanalysis of saved runs and the QUAlibrate interface.
