# Quantum Benchmark

A reproducible, research-oriented benchmarking suite for quantum circuits using Qiskit 2.x and Aer. It focuses on scale studies (qubits/depth), transpilation effects, execution performance, and fidelity to ideal behavior, with clean configuration via YAML and robust result logging.

## Key Features

- Circuit generators: GHZ, QFT, random, and hardware-efficient ansätze.
- Backends: Aer QASM-like sampling, statevector, density matrix.
- Transpilation controls: optimization level, layout/routing, seeded for reproducibility.
- Metrics: wall-clock timings (transpile/execute/total), depth and 2-qubit gate count after transpile, optional fidelity vs ideal.
- Configuration: YAML-driven experiments; CSV/JSONL output with metadata.
- Plotting utilities for scaling and distribution analysis.
- CI-friendly smoke tests and a minimal benchmark run.
- Advanced analysis notebooks: log-log scaling and regression fits.

## Getting Started

### 1) Create the environment (Conda)
```bash
conda env create -f environment.yml
conda activate qbenchmark
python -m pip install -e .
```

### 2) Run a benchmark
```bash
python scripts/run_benchmark.py bench/bench_scaling_depth.yaml
```
This produces a timestamped CSV in `results/`.

### 3) Plot results (scripted)
```bash
python scripts/plot_results.py results/results_YYYYMMDD_HHMMSS.csv
```

### 4) Explore advanced analysis (notebooks)
Open `notebooks/advanced_scaling_analysis.ipynb` in Jupyter or VS Code after generating results.

## Repository Layout

```
quantum-benchmark/
├─ src/quantbench/
│  ├─ __init__.py
│  ├─ circuits.py
│  ├─ noise.py
│  ├─ backends.py
│  ├─ transpile_utils.py
│  ├─ metrics.py
│  ├─ runner.py
│  └─ io_utils.py
├─ bench/
│  ├─ bench_scaling_depth.yaml
│  └─ bench_noise_synthetic.yaml
├─ scripts/
│  ├─ run_benchmark.py
│  └─ plot_results.py
├─ notebooks/
│  ├─ advanced_scaling_analysis.ipynb
│  └─ bell_entropy_demo.ipynb
├─ tests/
│  ├─ test_circuits.py
│  └─ test_runner_smoke.py
├─ .github/workflows/ci.yml
├─ environment.yml
├─ pyproject.toml
├─ LICENSE
├─ README.md
└─ .gitignore
```

## Reproducibility Notes

- We seed the transpiler and simulators when possible.
- Always record the config and environment metadata (`io_utils.write_metadata`).
- Use pinned versions via `environment.yml` for consistent behavior.

## License

MIT License. See `LICENSE`.