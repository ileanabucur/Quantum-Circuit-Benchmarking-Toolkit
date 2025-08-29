"""Plot scaling summaries from a results CSV.

Notes:
- This script intentionally avoids seaborn; it uses matplotlib only.
- Each chart uses a single Axes (no subplots) to keep CI simple and fast.
"""
from __future__ import annotations
import argparse
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv", type=str, help="Path to results CSV")
    args = ap.parse_args()

    df = pd.read_csv(args.csv)

    # Mean total time vs n_qubits for each depth_param (if present)
    if "depth_param" in df.columns and df["depth_param"].notna().any():
        for d, g in df.groupby("depth_param"):
            g.groupby("n_qubits")["time_total_s"].mean().plot(marker="o", label=f"depth={d}")
        plt.xlabel("n_qubits"); plt.ylabel("mean time_total_s")
        plt.title("Scaling: mean total time vs n_qubits")
        plt.legend(); plt.tight_layout()
        out = args.csv.replace(".csv", "_scaling.png")
        plt.savefig(out, dpi=200)
        print(f"Saved {out}")
        plt.clf()

    # Boxplot of total time per n_qubits
    df.boxplot(column="time_total_s", by="n_qubits")
    plt.title("Distribution of total time by n_qubits")
    plt.suptitle("")
    plt.xlabel("n_qubits"); plt.ylabel("time_total_s")
    out2 = args.csv.replace(".csv", "_box_time.png")
    plt.tight_layout(); plt.savefig(out2, dpi=200)
    print(f"Saved {out2}")


if __name__ == "__main__":
    main()