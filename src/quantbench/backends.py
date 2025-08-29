"""Backend factory wrappers for Aer simulators."""
from __future__ import annotations
from typing import Optional, Dict, Any
from qiskit_aer import Aer
from qiskit_aer.noise import NoiseModel


SUPPORTED = {
    "aer_simulator": "aer_simulator",
    "statevector": "aer_simulator_statevector",
    "density_matrix": "aer_simulator_density_matrix",
}


def get_backend(kind: str, options: Optional[Dict[str, Any]] = None, noise_model: Optional[NoiseModel] = None):
    """Return a configured Aer backend.

    Args:
        kind: One of SUPPORTED keys.
        options: Backend options (e.g., seed_simulator, method, max_parallel_threads).
        noise_model: Optional NoiseModel for sampling backends.
    """
    if kind not in SUPPORTED:
        raise ValueError(f"Unknown backend kind: {kind}")
    be = Aer.get_backend(SUPPORTED[kind])
    options = options or {}
    if noise_model is not None and kind == "aer_simulator":
        be.set_options(noise_model=noise_model)
    # Apply generic options (safe set)
    be.set_options(**options)
    return be