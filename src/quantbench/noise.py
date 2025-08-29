"""Noise models for Aer simulators.

We keep this module self-contained and avoid external providers.
"""
from __future__ import annotations
from qiskit_aer.noise import NoiseModel, depolarizing_error, thermal_relaxation_error, ReadoutError


def make_depolarizing(noise_1q: float = 0.001, noise_2q: float = 0.01, p_ro: float = 0.02) -> NoiseModel:
    """Simple depolarizing + readout error model."""
    nm = NoiseModel()
    e1 = depolarizing_error(noise_1q, 1)
    e2 = depolarizing_error(noise_2q, 2)
    ro = ReadoutError([[1 - p_ro, p_ro], [p_ro, 1 - p_ro]])
    nm.add_all_qubit_quantum_error(e1, ["u1", "u2", "u3", "rx", "ry", "rz", "x", "h", "s", "sdg"])
    nm.add_all_qubit_quantum_error(e2, ["cx", "cz", "swap"])
    nm.add_all_qubit_readout_error(ro)
    return nm


def make_t1t2(t1: float = 50e3, t2: float = 70e3, gate_time_1q: float = 50, gate_time_2q: float = 300) -> NoiseModel:
    """Thermal relaxation noise model (times in nanoseconds)."""
    nm = NoiseModel()
    e1 = thermal_relaxation_error(t1, t2, gate_time_1q)
    e2 = thermal_relaxation_error(t1, t2, gate_time_2q).expand(thermal_relaxation_error(t1, t2, gate_time_2q))
    nm.add_all_qubit_quantum_error(e1, ["rx", "ry", "rz", "x", "h", "s", "sdg"])
    nm.add_all_qubit_quantum_error(e2, ["cx", "cz", "swap"])
    return nm