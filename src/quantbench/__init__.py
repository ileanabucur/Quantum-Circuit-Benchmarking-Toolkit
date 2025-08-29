"""quantbench: research-grade quantum benchmarking utilities.

This package provides circuit generators, backend factories, transpilation helpers,
metrics, and a runner that executes experiments defined in YAML configs.
"""
from importlib.metadata import version, PackageNotFoundError

__all__ = [
    "__version__",
]

try:  # lazy, safe version discovery
    __version__ = version("quantbench")
except PackageNotFoundError:  # running from source without install
    __version__ = "0.1.0"