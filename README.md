# Readout Power Limits and the Long-Lived Trace of Strong Readout in a Transmon

Code and data for the project. The paper text is not kept in this repository.

Readout power is usually chosen for signal-to-noise ratio, but above some power the readout drive itself excites the
transmon. Custom QUA sequences on the Qolab platform map where that happens on one transmon (Q6) and what a strong
pulse leaves behind.

**The new QUAlibrate node:** [`node/readout_trace.py`](node/readout_trace.py), which runs all six experiments.

## Results

These are the corrected results of 2026-12-25; [Corrections](#corrections-2026-12-25) lists what changed.

- **Threshold.** The excitation sets in at nearly the same resonator photon number for all seven drive frequencies:
  1000 to 1250 photons in linear-response units, about 3.7 n_crit. This is the largest number the 2 µs pulse builds up.
  At the readout frequency the onset lies 2.5 dB above the calibrated readout. The threshold for 50 % excitation does not
  follow this rule.
- **Return to |g⟩.** After a pulse at the power limit, the excitation takes 168 ± 12 µs on average to return to |g⟩.
  This is 2.3 ± 0.4 T1, the time a plain cascade needs from about the fifth level. The |e⟩ share peaks at 0.20 ± 0.04; a
  cascade predicts 0.35 if it starts from one level and 0.24 if it starts from several. A faster |e⟩ decay, a path around
  |e⟩, or slower upper levels fit better (χ² 20 to 29 for 18 points, against 41), but this rests on a single delay,
  160 µs. Without it, the plain cascade from several levels fits within counting errors (χ² 18 for 16 points), so this run
  does not decide between them.
- **Spectrum.** From 100 µs after the pulse, the resonator spectrum is consistent with a population in higher levels: the
  weight of the second dip matches the independently measured population. At 10 µs, a single shifted dip fits better.

![Thresholds](paper/figs/fig2_thresholds.png)
*(a) Excitation against photon number at seven drive frequencies. (b) Threshold (25 %) against drive frequency; the blue
line is one photon number at every frequency. (c) Shift of the resonance at the 10, 25, and 50 % thresholds.*

![Residual](paper/figs/fig3_residual.png)
*Populations after pulses of increasing amplitude, and a prepared |f⟩ for comparison. Dashed: cascade from one starting
level. Dotted: cascade from several.*

![Resonator after the pulse](paper/figs/fig4_rivals_tall.png)
*Resonator spectroscopy 10, 100, and 300 µs after the pulse.*

## Corrections (2026-12-25)

The first version (commit `c7ee5fe`, which the paper was written with) treated the resonator line as a steady state. The
probe pulse is only 2 µs long, while the field needs 1 µs to build up by 63 %, so the line looks almost twice as wide as it
is and the photon numbers came out too small. A line that follows the field in time fits the spectroscopy and both
ac-Stark measurements with one set of parameters (χ² 176 for 179 degrees of freedom; 219 with the steady-state line).

Two more changes: the T1 fits now end at the measured |g⟩ reading instead of at a free floor, and the cascade may start from
several levels.

| | first version | corrected |
|---|---|---|
| resonator linewidth κ/2π | 0.593 ± 0.034 MHz | 0.314 ± 0.020 MHz |
| photons at the readout amplitude | 357 ± 11 % | 657 ± 8 % |
| onset of the excitation | 650 photons, 2.2 n_crit | 1150 photons, 3.7 n_crit |
| onset above the calibrated readout | 2.5 dB | 2.5 dB |
| mean return time (168 µs) | 1.85 ± 0.25 T1 | 2.3 ± 0.4 T1 |
| peak \|e⟩ share, measured and from a cascade | 0.20 and 0.36 | 0.20 and 0.24–0.35 |

The claim that |e⟩ collects too little of the population is withdrawn: what remains of the evidence rests on one delay. Two
conclusions stand: the onset follows the photon number and lies 2.5 dB above the readout, and from 100 µs on the spectrum is
consistent with a population in higher levels.
In neither version does the 50 % threshold follow the photon number, or a sum of two dips fit the spectrum at 10 µs best.

The raw data and the pulse sequences are unchanged. Each `report.json` in `out/` keeps the values reported at the time of
the run, and `pretests/` keep the old linewidth they were run with.

## Layout

| Folder | Contents |
|---|---|
| `node/` | the QUAlibrate node |
| `experiments/` | QUA programs and analyses of the six experiments |
| `paper/` | the figures and the scripts that compute the numbers and figures |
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
.venv/bin/python ../final_project_tests/paper/reanalysis.py      # every number above, offline
.venv/bin/python ../final_project_tests/paper/make_figures.py    # every figure, offline
.venv/bin/python ../final_project_tests/tests/test_trace.py      # offline checks
```

`--experiment` is one of `calib`, `stark`, `thresholds`, `residual`, `rivals`, `fdecay`, and `review` (the peer-review
checks); run `calib` first.

The paper's data are from Q6 on Qolab Start. From 2026-12-15 the default qubit is `q2` on a temporary testbed
(`--qubit q2`); `experiments/profiles.py` holds its grids (power limit only 9.4 dB above its readout, T1 37–68 µs on
2026-12-15, anharmonicity unknown). With `--qubit Q6` the scripts read the saved Qolab Start state, for offline checks only. Every
strong pulse is 2 µs long on both qubits. Tests take `--qubit=Q6` or `--qubit=q2`.

Runs on q2 (2026-12-15, 233 s of testbed time in all): `review` is valid and finds no faster |e⟩ decay after the pulse
(T1e 37 ± 4 µs against T1 38 ± 4 µs; used in Appendix B of the paper). Its `BYPASS` verdict compares with a cascade from one
level and does not hold for a cascade from several. In `calib`, T1 (45 ± 5 µs) is valid, but the 2 µs
probe is too short to resolve the resonator line of q2, so its linewidth and photon number are not, and `stark` and
`thresholds` would need a new calibration first. The `fdecay` run is not valid either: its e–f pulse acted as a
g–e π pulse (the qubit stays in |g⟩ at every delay, and the fitted e–f π amplitude equals that of x180), probably
because the xy frequency update did not take effect on the testbed. This was not pursued.
[`node/README.md`](node/README.md) covers reanalysis of saved runs and the QUAlibrate interface.
