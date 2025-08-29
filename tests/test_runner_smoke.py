import yaml
from quantbench.runner import run_experiment

SMALL = {
    "experiment_name": "smoke",
    "backend": {"type": "aer_simulator", "options": {"shots": 256, "seed_simulator": 7}},
    "transpile": {
        "optimization_level": 1,
        "layout_method": "sabre",
        "routing_method": "sabre",
        "seed_transpiler": 7,
    },
    "workload": {"family": "ghz", "n_qubits": [3], "repeats": 1},
    "output": {"dir": "results", "fmt": "csv"},
}


def test_smoke_runs():
    rows = run_experiment(SMALL)
    assert len(rows) >= 1
    r0 = rows[0]
    assert "time_total_s" in r0 and "two_qubit_count" in r0