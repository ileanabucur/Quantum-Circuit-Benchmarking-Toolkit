"""Experiment runner that sweeps circuit families over parameter grids.

Reads a parsed config dictionary and executes the experiment grid, collecting
metrics and timings. Designed to be deterministic under seeded configs.
"""
from __future__ import annotations
import time, itertools
from typing import Dict, List
from tqdm import tqdm

from . import circuits as C
from .backends import get_backend
from .transpile_utils import transpile_for_backend
from .metrics import count_two_qubit_gates, circuit_depth, fidelity_vs_ideal

from qiskit_aer.primitives import Sampler


FAMILIES = {
    "ghz": C.make_ghz,
    "qft": C.make_qft,
    "random": C.make_random,
    "hardware_efficient": C.make_hardware_efficient,
}


def _timeit(fn, *args, **kwargs):
    t0 = time.perf_counter()
    out = fn(*args, **kwargs)
    return out, time.perf_counter() - t0


def run_experiment(cfg: Dict) -> List[Dict]:
    """Run an experiment as specified by a configuration dictionary."""
    fam = cfg["workload"]["family"]
    if fam not in FAMILIES:
        raise ValueError(f"Unknown circuit family: {fam}")

    make = FAMILIES[fam]
    n_list = cfg["workload"]["n_qubits"]
    d_list = cfg["workload"].get("depth", [None])
    repeats = cfg["workload"].get("repeats", 3)

    backend_kind = cfg["backend"]["type"]
    backend_opts = cfg["backend"].get("options", {})
    backend = get_backend(backend_kind, backend_opts)
    shots = int(backend_opts.get("shots", 4096))

    sampler = Sampler()  # Aer if available

    results: List[Dict] = []

    grid = list(itertools.product(n_list, d_list))
    for n, d in tqdm(grid, desc="grid"):
        for r in range(repeats):
            # Build circuit (original)
            if d is None:
                qc = make(n, measure=True)
            else:
                qc = make(n, d, measure=True)

            # Transpile and time it
            tqc, t_transpile = _timeit(
                transpile_for_backend,
                qc,
                backend,
                cfg["transpile"]["optimization_level"],
                cfg["transpile"]["layout_method"],
                cfg["transpile"]["routing_method"],
                cfg["transpile"]["seed_transpiler"],
            )

            # Structural metrics
            m_2q = count_two_qubit_gates(tqc)
            m_depth = circuit_depth(tqc)

            # Execute and time it
            _job, t_exec = _timeit(sampler.run, [tqc], shots=shots)

            # Fidelity vs ideal (strip final measures); may be None for some circuits
            fid = fidelity_vs_ideal(qc, tqc)

            results.append({
                "experiment": cfg["experiment_name"],
                "family": fam,
                "n_qubits": n,
                "depth_param": d,
                "repeat": r,
                "time_transpile_s": t_transpile,
                "time_execute_s": t_exec,
                "time_total_s": t_transpile + t_exec,
                "two_qubit_count": m_2q,
                "depth_after": m_depth,
                "fidelity_vs_ideal": fid,
            })

    return results