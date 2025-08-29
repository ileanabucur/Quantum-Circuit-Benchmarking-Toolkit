"""Benchmark metrics: structural counts, timings, and fidelity."""
from __future__ import annotations
from typing import Optional
from qiskit.quantum_info import Statevector, state_fidelity


def count_two_qubit_gates(qc) -> int:
    """Count two-qubit operations in a circuit (post-transpile)."""
    return sum(1 for inst, _q, _c in qc.data if inst.num_qubits == 2)


def circuit_depth(qc) -> int:
    """Depth after transpilation."""
    return qc.depth()


def fidelity_vs_ideal(original_qc, transpiled_qc) -> Optional[float]:
    """Compute fidelity between ideal (untranspiled) and transpiled logical circuits.

    Both circuits are stripped of final measurements. For large circuits this
    may be expensive; consider enabling only at small/medium sizes.
    """
    try:
        ideal = Statevector.from_instruction(original_qc.remove_final_measurements(inplace=False))
        sim = Statevector.from_instruction(transpiled_qc.remove_final_measurements(inplace=False))
        return float(state_fidelity(ideal, sim))
    except Exception:
        return None