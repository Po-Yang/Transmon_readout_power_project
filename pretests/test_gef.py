"""Offline checks of test H: the real QUA programs and analysis, synthetic data, and sockets disabled."""
import pathlib, re, socket, sys, tempfile
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))


def _no_network(self, *a):
    raise AssertionError("network call during an offline test")


socket.socket.connect = _no_network

import common
import h_gef_blobs as h

G, E = 0.31 + -0.14j, 0.60 + -0.07j
SIGMA = 0.07


def tmp():
    return pathlib.Path(tempfile.mkdtemp())


def fake_runner(anharm=262.0, a_pi=0.72, f_center=0.64 - 0.17j, residual_center=None, line=True, f_ok=True, seed=0):
    rng = np.random.default_rng(seed)
    residual_center = f_center if residual_center is None else residual_center
    calls = []

    def blob(center, n):
        return center + rng.normal(0, SIGMA, n) + 1j * rng.normal(0, SIGMA, n)

    def run(prog):
        calls.append(prog)
        step = len(calls)
        if step == 1:
            p = np.exp(-(((h.ANHARM_MHZ - anharm) / 5.0) ** 2)) * (0.8 if line else 0.0)
            z = G + p * (f_center - G) + (rng.normal(0, 0.008, len(p)) + 1j * rng.normal(0, 0.008, len(p)))
            return dict(I=z.real * 1e-3, Q=z.imag * 1e-3)
        if step == 2:
            z = np.zeros((len(h.RABI_OFFSETS_MHZ), len(h.RABI_SCALES)), complex)
            for j, d in enumerate(h.RABI_OFFSETS_MHZ):
                contrast = 0.85 if d == 0 else 0.45
                z[j] = G + contrast * np.sin(np.pi * h.RABI_SCALES / (2 * a_pi)) ** 2 * (f_center - G)
            z += rng.normal(0, 0.008, z.shape) + 1j * rng.normal(0, 0.008, z.shape)
            return dict(I=z.real * 1e-3, Q=z.imag * 1e-3)
        chunks = []
        for label, shots, _, _ in h.blob_table():
            kind = label if isinstance(label, str) else label[0]
            if kind == "g":
                centers = [(G, 0.95), (E, 0.05)]
            elif kind == "e":
                centers = [(E, 0.9), (G, 0.1)]
            elif kind == "f":
                centers = [(f_center, 0.8 if f_ok else 0.0), (E, 0.15 if f_ok else 0.9), (G, 0.05 if f_ok else 0.1)]
            elif kind == "f_clean":
                centers = [(f_center, 0.8 if f_ok else 0.05), (G, 0.2 if f_ok else 0.95)]
            elif kind == "f_after":
                w = np.exp(-label[1] / 50)
                centers = [(f_center, 0.8 * w), (E, 0.8 * (1 - w) * 0.6), (G, 1 - 0.8 * w - 0.8 * (1 - w) * 0.6)]
            else:
                w = 0.95 * np.exp(-label[1] / 210)
                centers = [(residual_center, w), (G, 1 - w)]
            pick = rng.choice(len(centers), shots, p=[c[1] / sum(c[1] for c in centers) for c in centers])
            z = np.array([c[0] for c in centers])[pick]
            chunks.append(z + rng.normal(0, SIGMA, shots) + 1j * rng.normal(0, SIGMA, shots))
        z = np.concatenate(chunks)
        return dict(I=z.real * 1e-3, Q=z.imag * 1e-3)
    return run, calls


def expect(name, report, code):
    assert report["code"] == code, (name, report["code"], code, {k: v for k, v in report.items() if k in ("message", "residual_to_f", "residual_to_e", "z_residual_f", "z_residual_e", "ef_sep_sigma", "f_clean_fraction", "spec")})
    print(f"  {name}: {code}")


def main():
    before = common.fingerprint()
    from qm import generate_qua_script
    machine, qubit = h.load()
    assert qubit.xy.opx_output.upconverter_frequency == h.XY_LO_HZ
    stored = common.load_machine("Q6")[1]
    assert abs((qubit.f_01 - h.XY_LO_HZ) - qubit.xy.intermediate_frequency) < 1, "IF does not follow the LO"
    assert stored.xy.opx_output.upconverter_frequency == 5.2e9, "the stored LO changed"
    assert qubit.resonator.intermediate_frequency == stored.resonator.intermediate_frequency
    edge = [abs(h.ef_if(qubit, a)) for a in (h.ANHARM_MHZ[0], h.ANHARM_MHZ[-1])]
    assert max(edge) < 350e6, edge
    print(f"XY IF {qubit.xy.intermediate_frequency / 1e6:.1f} MHz; e-f IF stays within {max(edge) / 1e6:.0f} MHz (it would reach {abs(stored.xy.intermediate_frequency - 350e6) / 1e6:.0f} MHz at the stored LO)")

    config = machine.generate_config()
    el = config["elements"][qubit.xy.name]
    assert h.EF_OP in el["operations"] and h.PROBE_OP in el["operations"]
    port = config["controllers"]["con1"]["fems"][qubit.xy.opx_output.fem_id]["analog_outputs"][qubit.xy.opx_output.port_id]
    assert port["upconverter_frequency"] == h.XY_LO_HZ, port
    assert el["intermediate_frequency"] == int(qubit.xy.intermediate_frequency) or abs(el["intermediate_frequency"] - qubit.xy.intermediate_frequency) < 1, el["intermediate_frequency"]
    for name, prog in (("spec", h.spec_program(machine, qubit)), ("rabi", h.rabi_program(machine, qubit, 262.0)), ("blobs", h.blob_program(machine, qubit, 262.0, 0.72))):
        script = generate_qua_script(prog, config)
        body = script[:script.index("config = {")]
        # the e-f drive must be followed by a return to the g-e frequency before any x180
        if0 = int(qubit.xy.intermediate_frequency)
        assert f"update_frequency('{qubit.xy.name}', {if0}" in body, name
        assert "align(" in body
        print(f"  {name}: built, {len(body.splitlines())} lines of QUA")
    # every readout comes after an align, the fix against Qfort's node
    body = generate_qua_script(h.blob_program(machine, qubit, 262.0, 0.72), config)
    body = body[:body.index("config = {")].splitlines()
    for i, line in enumerate(body):
        if "measure('readout'" in line:
            before_lines = "".join(body[max(i - 3, 0):i])
            assert "align(" in before_lines, ("readout with no align before it", i)
    print("  every readout follows an align")

    pulses = h.estimate(qubit)
    low, high = sum(pulses) + 3 * common.OVERHEAD_S[0], sum(pulses) * common.SLOPE_MAX + 3 * common.OVERHEAD_S[1]
    assert all(p * common.SLOPE_MAX + common.OVERHEAD_S[1] < h.JOB_TIMEOUT_S for p in pulses), pulses
    assert 3 * h.JOB_TIMEOUT_S <= h.TOKEN_CAP_S
    print(f"token: pulses {[round(p, 1) for p in pulses]} s, total {low:.1f}-{high:.1f} s")

    print("outcomes")
    run, calls = fake_runner()
    r = h.run_all(machine, qubit, run, tmp())
    expect("residual at f", r, "RESIDUAL_AT_F")
    assert len(calls) == 3 and abs(r["anharm_used_mhz"] - 262) < 4 and abs(r["a_pi_used"] - 0.72) < 0.08, (r["anharm_used_mhz"], r["a_pi_used"])
    print(f"    anharmonicity {r['anharm_used_mhz']:.1f} MHz (true 262), a_pi {r['a_pi_used']:.2f} (true 0.72), e-f separation {r['ef_sep_sigma']:.1f} sigma")
    run, _ = fake_runner(f_center=0.72 + 0.05j, residual_center=E)
    expect("residual at e", h.run_all(machine, qubit, run, tmp()), "RESIDUAL_AT_E")
    run, _ = fake_runner(f_center=0.72 + 0.05j, residual_center=0.45 - 0.35j)
    expect("residual at neither", h.run_all(machine, qubit, run, tmp()), "RESIDUAL_OFF_ALL")
    run, _ = fake_runner(f_center=E + 0.01)
    expect("f on top of e", h.run_all(machine, qubit, run, tmp()), "F_NOT_RESOLVED")
    run, calls = fake_runner(line=False)
    expect("no line", h.run_all(machine, qubit, run, tmp()), "NO_EF_LINE")
    assert len(calls) == 1, "kept going after no line"
    print("    stopped after job 1")
    run, _ = fake_runner(f_ok=False)
    run(None); run(None)
    expect("e-f pulse does nothing", h.run_all(machine, qubit, run, tmp(), anharm=262.0, a_pi=0.72), "F_NOT_PREPARED")
    run, calls = fake_runner()
    run(None); run(None)
    r = h.run_all(machine, qubit, run, tmp(), anharm=262.0, a_pi=0.72)
    assert "spec" not in r and "rabi" not in r
    print("  given values skip jobs 1 and 2")

    print("repeatability")
    N = 20
    right_f = sum(h.run_all(machine, qubit, fake_runner(seed=s)[0], tmp())["code"] == "RESIDUAL_AT_F" for s in range(N))
    right_off = sum(h.run_all(machine, qubit, fake_runner(f_center=0.72 + 0.05j, residual_center=0.45 - 0.35j, seed=s)[0], tmp())["code"] == "RESIDUAL_OFF_ALL" for s in range(N))
    near = sum(h.run_all(machine, qubit, fake_runner(f_center=0.72 + 0.05j, residual_center=E, seed=s)[0], tmp())["code"] == "RESIDUAL_AT_F" for s in range(N))
    print(f"  at f called at f {right_f}/{N}; at neither called at neither {right_off}/{N}; at e wrongly called f {near}/{N}")
    assert common.fingerprint() == before, "state or wiring changed"
    print("\nall checks passed; state.json and wiring.json unchanged")


if __name__ == "__main__":
    main()
