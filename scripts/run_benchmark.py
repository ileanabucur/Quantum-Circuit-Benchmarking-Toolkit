"""CLI to run benchmarks from a YAML configuration file.

Usage:
    python scripts/run_benchmark.py bench/bench_scaling_depth.yaml
"""
from __future__ import annotations
import argparse, yaml
from pathlib import Path
from quantbench.runner import run_experiment
from quantbench.io_utils import ensure_outdir, write_metadata, write_rows_csv, write_rows_jsonl


def main():
    ap = argparse.ArgumentParser(description="Run a quantum benchmark experiment from YAML config.")
    ap.add_argument("config", type=str, help="Path to YAML config.")
    args = ap.parse_args()

    cfg_path = Path(args.config)
    if not cfg_path.exists():
        raise SystemExit(f"Config not found: {cfg_path}")

    cfg = yaml.safe_load(cfg_path.read_text())
    outdir = Path(cfg["output"]["dir"]).resolve()
    ensure_outdir(str(outdir))

    # Save metadata for reproducibility
    write_metadata(str(outdir), cfg)

    # Run the experiment
    rows = run_experiment(cfg)
    if not rows:
        raise SystemExit("No results recorded. Check your configuration.")

    # Persist results
    fmt = cfg["output"].get("fmt", "csv").lower()
    if fmt == "csv":
        path = write_rows_csv(str(outdir), rows)
    elif fmt == "jsonl":
        path = write_rows_jsonl(str(outdir), rows)
    else:
        raise SystemExit(f"Unknown output fmt: {fmt}")

    print(f"Saved results: {path}")


if __name__ == "__main__":
    main()