"""Offline checks of trace5_fdecay: real QUA programs and analysis on synthetic data, sockets disabled."""
import pathlib, socket, sys, tempfile
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))
socket.socket.connect = lambda *a: (_ for _ in ()).throw(AssertionError("network call during an offline test"))
import common
import trace5_fdecay as t5
import h_gef_blobs as hg
import profiles

QUBIT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--qubit=")), common.DEFAULT_QUBIT)


def fake(T1=80.0, G_T1=2.0, beta=1.0, hf=0.90, b=0.04, h=0.94, pf0=0.95, pe0=0.03, seed=0):
    rng = np.random.default_rng(seed)
    I, Q = [], []
    for key, prep, t, rd, n in t5.rows():
        if key == "ref_g":
            p = b
        elif key == "ref_e":
            p = h
        elif key[0] == "t1":
            p = b + (h - b) * np.exp(-t / T1)
        else:
            S = t5.model([G_T1 / T1, beta, pe0, pf0, hf, b, h, T1], np.array([t]))[3]
            p = float(S[{0: 0, 1: 1, 3: 2}[rd]][0])
        ex = rng.random(n) < p
        I.append(2.84e-4 + ex * 3.2e-4 + rng.normal(0, 6e-5, n)); Q.append(rng.normal(0, 6e-5, n))
    return np.concatenate(I), np.concatenate(Q)


def main():
    before = common.fingerprint()
    from qm import generate_qua_script
    machine, qubit = hg.load(QUBIT)
    config = machine.generate_config()
    anharm, a_pi = profiles.ef_guess(QUBIT)
    print(f"{QUBIT}: XY LO {hg.XY_LO_HZ / 1e9:.1f} GHz, g-e IF {qubit.xy.intermediate_frequency / 1e6:+.0f} MHz, e-f IF "
          f"{hg.ef_if(qubit, hg.ANHARM_MHZ[0]) / 1e6:+.0f} to {hg.ef_if(qubit, hg.ANHARM_MHZ[-1]) / 1e6:+.0f} MHz over the scan")
    for name, prog in (("spec", hg.spec_program(machine, qubit)), ("rabi", hg.rabi_program(machine, qubit, anharm)),
                       ("decay", t5.decay_program(machine, qubit, anharm, a_pi))):
        print(f"  {name}: built, {len(generate_qua_script(prog, config).splitlines())} lines")
    pulses = t5.estimate(qubit)
    high = sum(pulses) * common.SLOPE_MAX + 3 * common.OVERHEAD_S[1]
    assert all(p * common.SLOPE_MAX + common.OVERHEAD_S[1] < t5.JOB_TIMEOUT_S for p in pulses), pulses
    print(f"pulses {[round(p, 1) for p in pulses]} s, at most {high:.1f} s for all three jobs")
    pulls = {"G_T1": [], "beta": [], "hf": []}
    chis = []
    for seed in range(12):
        truth = dict(G_T1=2.0, beta=0.5, hf=0.80)
        r = t5.analyse_decay(*fake(**truth, seed=seed), pathlib.Path(tempfile.mkdtemp()))
        pulls["G_T1"].append((r["G_f_T1"] - 2.0) / r["G_f_T1_err"]); pulls["beta"].append((r["beta"] - 0.5) / r["beta_err"])
        pulls["hf"].append((r["h_f"] - 0.8) / r["h_f_err"]); chis.append(r["free"]["chi2"] / r["free"]["dof"])
    print("  12 seeds: pull mean/std " + ", ".join(f"{k} {np.mean(v):+.2f}/{np.std(v):.2f}" for k, v in pulls.items())
          + f"; chi2/dof median {np.median(chis):.2f}")
    assert all(abs(np.mean(v)) < 0.8 and 0.5 < np.std(v) < 1.6 for v in pulls.values()) and 0.6 < np.median(chis) < 1.6
    for truth in (dict(G_T1=2.0, beta=1.0, hf=0.90), dict(G_T1=2.0, beta=0.5, hf=0.80), dict(G_T1=1.3, beta=1.0, hf=0.94)):
        I, Q = fake(**truth)
        r = t5.analyse_decay(I, Q, pathlib.Path(tempfile.mkdtemp()))
        print(f"  truth {truth}: G_f T1 {r['G_f_T1']:.2f} +- {r['G_f_T1_err']:.2f}, beta {r['beta']:.2f} +- {r['beta_err']:.2f}, "
              f"h_f {r['h_f']:.3f} +- {r['h_f_err']:.3f}; chi2 free {r['free']['chi2']:.0f}/{r['free']['dof']}, cascade {r['cascade']['chi2']:.0f}/{r['cascade']['dof']}")
        assert r["code"] == "MEASURED"
        assert abs(r["G_f_T1"] - truth["G_T1"]) < 3 * r["G_f_T1_err"] + 0.15 and abs(r["beta"] - truth["beta"]) < 3 * r["beta_err"] + 0.1
        assert abs(r["h_f"] - truth["hf"]) < 3 * r["h_f_err"] + 0.02
    assert common.fingerprint() == before
    print("all checks passed; state.json and wiring.json unchanged")


if __name__ == "__main__":
    main()
