"""Per-qubit settings. The module constants of each job are the values used on Q6 (Qolab Start, 2026-11/12) and stay
as they were, so the saved Q6 runs are read with the settings they were taken with. For another qubit, apply(qubit) overrides some of
them in memory, before any program is built or any data analysed. One qubit per process.

q2 on the temporary testbed (state of 2026-12-15): f01 4532 MHz, resonator 5656.8 MHz, chi -0.39 MHz, T1 ~51 us,
8 us readout at -29.4 dBm, anharmonicity 182 MHz (state value, not yet measured here). The power limit of -20 dBm is
only 9.4 dB (x2.96) above its readout, against 16.6 dB on Q6, so every amplitude grid is rebuilt below x2.96.
The grids marked provisional should be revisited once calib and thresholds have run on q2.
"""
import importlib
import numpy as np

# T1 grids stay as on Q6. They were planned for fits with a free floor, which the long tail pins: for T1 = 51 us, 300
# simulated fits give a spread of 5.9 us on the Q6 grid against 8.6 us on one ending at 130 us; neither is biased.
# Residual delays: the Q6 ones x 51/91, so the cascade is sampled at the same multiples of T1; they still span the
# 10, 100 and 300 us of rivals. 170 stands where 300 stood in the review job. In tests/test_review.py on q2 (30 seeds
# each) they name the right pathway in 30/30 "fast" and 23/30 "upper" truths, against 28/30 and 20/30 with the Q6 delays.
RES_9 = (2, 6, 17, 34, 56, 90, 140, 225, 390)
PROFILES = {
    "q2": {
        "trace_common": {"ANHARM_MHZ": {"q2": -182.0}},                       # state value; merged into the dict
        # Q6's state stored 215.5 MHz but the line was at 298, so the e-f search is wide again (as in the first Q6 scan).
        # XY LO at 4.5 GHz in those jobs only: g-e IF +32 MHz, e-f IF -88 to -288 MHz over the scan.
        # q2's x180 amplitude is 0.80: the e-f Rabi stops at x1.2 (0.96); the e-f pi is expected near x0.7
        "h_gef_blobs": {"XY_LO_HZ": 4.5e9, "ANHARM_MHZ": np.arange(120, 321, 4.0), "RESIDUAL_AMP": 2.95,
                        "RABI_SCALES": np.linspace(0, 1.2, 15)},
        # the review job (12-15) found the |g> dip 0.23 MHz above the readout and only ~0.2 MHz wide: 0.05 MHz steps
        "trace1_calib": {"SPEC_OFFSETS_MHZ": np.round(np.arange(-1.5, 1.001, 0.05), 3),
                         "SNR_AMPS": (0.3, 0.5, 0.7, 1, 1.3, 1.6, 2, 2.4, 2.9)},
        "trace2_thresholds": {"AMPS": (1, 1.1, 1.2, 1.32, 1.45, 1.6, 1.8, 2.05, 2.4)},      # the limit is appended
        "trace3_residual": {"AMPS": (1.5, 1.9, 2.4), "DELAYS_US": RES_9},    # amplitudes provisional; limit appended
        # bare resonator 1.2-2.5 MHz below |g> for g = 37-53 MHz (chi read as half or full separation)
        "trace4_rivals": {"PROBE_OFFSETS_MHZ": np.round(np.arange(-4.5, 1.501, 0.15), 3)},
        "trace6_review": {"TAUS_US": (90, 140), "DELTAS_US": (0, 35, 70),    # Q6 values x T1 ratio (51 / 91)
                          "SWEEP_DB": tuple(np.round(np.arange(0.0, 9.01, 0.5), 2)),
                          "SPEC_OFFSETS_MHZ": tuple(np.round(np.arange(-3.0, 3.001, 0.15), 3)),
                          "RES_DELAYS_US": tuple(sorted(RES_9 + (170,)))},
    },
}
# Elements put on one core in memory. q2's state assigns none; without it every review job on the testbed hung until
# its timeout (3 attempts, 2026-12-15), while with it the probe returned in 1.8 s of QPU time. Q6's state had one.
SAME_CORE = {"q2"}
EF_GUESS = {"q2": (182.0, 0.87)}              # e-f line below g-e (MHz) and e-f pi scale, before they are measured


def apply(qubit_name):
    """Override the job constants for this qubit; nothing happens for Q6 or an unknown qubit."""
    prof = PROFILES.get(qubit_name)
    if prof is None:
        return []
    mods = {name: importlib.import_module(name) for name in prof}
    # trace5 sets h_gef_blobs.ANHARM_MHZ when it is imported: import it first so the override below wins
    importlib.import_module("trace5_fdecay")
    for name, values in prof.items():
        missing = [k for k in values if not hasattr(mods[name], k)]
        assert not missing, (name, missing)
    changed = []
    for name, values in prof.items():
        for key, value in values.items():
            if isinstance(value, dict) and isinstance(getattr(mods[name], key), dict):
                getattr(mods[name], key).update(value)
            else:
                setattr(mods[name], key, value)
            changed.append(f"{name}.{key}")
    return changed


def prepare(qubit):
    """In memory only: per-qubit fixes to the channels (the state on disk is never changed)."""
    if qubit.name in SAME_CORE:
        qubit.xy.core = qubit.resonator.core = qubit.name


def ef_guess(qubit_name):
    return EF_GUESS.get(qubit_name, (298.0, 0.87))
