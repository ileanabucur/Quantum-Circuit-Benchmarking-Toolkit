"""Circuit generators used in benchmarks.

All functions return Qiskit QuantumCircuit objects. Where applicable, we attach
measurements to all qubits so that sampling backends can execute without changes.
"""
from __future__ import annotations
from typing import Optional
from qiskit import QuantumCircuit
from qiskit.circuit.random import random_circuit


def make_ghz(n_qubits: int, measure: bool = True) -> QuantumCircuit:
    """Build an n-qubit GHZ circuit (H on qubit 0, then CX chain).

    Args:
        n_qubits: Number of qubits.
        measure: If True, append measure-all to classical bits.
    """
    if n_qubits < 2:
        raise ValueError("GHZ requires at least 2 qubits")
    qc = QuantumCircuit(n_qubits, n_qubits if measure else 0)
    qc.h(0)
    for i in range(n_qubits - 1):
        qc.cx(i, i + 1)
    if measure:
        qc.measure(range(n_qubits), range(n_qubits))
    return qc


def make_qft(n_qubits: int, measure: bool = True, do_swaps: bool = True) -> QuantumCircuit:
    """Construct a standard QFT circuit.

    This is a straightforward textbook implementation for benchmarking.
    """
    if n_qubits < 1:
        raise ValueError("QFT requires >= 1 qubits")
    qc = QuantumCircuit(n_qubits, n_qubits if measure else 0)
    # QFT core
    for j in range(n_qubits):
        qc.h(j)
        for k in range(j + 1, n_qubits):
            qc.cp(3.141592653589793 / (2 ** (k - j)), k, j)
    # Optional final swaps to reverse the order
    if do_swaps:
        for i in range(n_qubits // 2):
            qc.swap(i, n_qubits - i - 1)
    if measure:
        qc.measure(range(n_qubits), range(n_qubits))
    return qc


def make_hardware_efficient(n_qubits: int, depth: int, measure: bool = True) -> QuantumCircuit:
    """Hardware-efficient ansatz: layers of Ry + CX ladder.

    Args:
        n_qubits: Number of qubits.
        depth: Repetition count of (Ry layer + CX ladder).
        measure: Append measure-all when True.
    """
    if depth < 1:
        raise ValueError("depth must be >= 1")
    qc = QuantumCircuit(n_qubits, n_qubits if measure else 0)
    for _ in range(depth):
        for q in range(n_qubits):
            qc.ry(0.3, q)
        # CX ladder (linear entanglement)
        for q in range(n_qubits - 1):
            qc.cx(q, q + 1)
    if measure:
        qc.measure(range(n_qubits), range(n_qubits))
    return qc


def make_random(n_qubits: int, depth: int, measure: bool = True, seed: Optional[int] = 42) -> QuantumCircuit:
    """Generate a random circuit using Qiskit's random_circuit.

    Args:
        n_qubits: Number of qubits.
        depth: Circuit depth parameter to pass to generator.
        measure: If True, add measure-all.
        seed: Random seed for reproducibility.
    """
    qc = random_circuit(n_qubits, depth, max_operands=2, seed=seed)
    if measure:
        qc = qc.measure_all(inplace=False)
    return qc