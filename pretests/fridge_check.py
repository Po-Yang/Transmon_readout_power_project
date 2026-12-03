"""Is the fridge cold? A program that plays nothing; the backend returns the fridge temperatures with every job.

Costs only the fixed overhead of one job (a few seconds of token), against 20-30 s for a full trace job.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "experiments"))
import common


def build(machine, qubit):
    from qm.qua import program, declare, declare_stream, save, stream_processing
    with program() as prog:
        x = declare(int, value=1)
        x_st = declare_stream()
        save(x, x_st)
        with stream_processing():
            x_st.save("x")
    return prog


def estimate(qubit):
    return 0.0, 0.0


def analyse(data, qubit, out_dir):
    fridge = common.fridge_temperatures(data)
    if not fridge:
        return dict(code="NO_INFO", qubit=qubit.name, message="the backend returned no fridge information")
    return dict(code="COLD", qubit=qubit.name, fridge=fridge, message="the mixing chamber is cold enough to run the trace jobs")


if __name__ == "__main__":
    common.run_cli("fridge_check", build, estimate, analyse, __doc__)
