"""Transpilation helpers with reproducible settings."""
from __future__ import annotations
from qiskit import transpile


def transpile_for_backend(qc, backend, optimization_level: int = 3,
                          layout_method: str = "sabre", routing_method: str = "sabre",
                          seed_transpiler: int = 1234):
    """Transpile a circuit with explicit strategies and seeds for reproducibility."""
    tqc = transpile(
        qc,
        backend=backend,
        optimization_level=optimization_level,
        layout_method=layout_method,
        routing_method=routing_method,
        seed_transpiler=seed_transpiler,
    )
    return tqc