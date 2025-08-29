.PHONY: env bench plot test

env:
	conda env create -f environment.yml || true
	conda activate qbenchmark && python -m pip install -e .

bench:
	conda activate qbenchmark && python scripts/run_benchmark.py bench/bench_scaling_depth.yaml

plot:
	conda activate qbenchmark && python scripts/plot_results.py $(lastword $(wildcard results/*.csv))

test:
	conda activate qbenchmark && pytest -q