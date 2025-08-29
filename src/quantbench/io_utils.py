"""I/O utilities for experiment metadata and results."""
from __future__ import annotations
import json, csv, os, platform, sys
from datetime import datetime
from typing import Dict, List


def ensure_outdir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def write_metadata(outdir: str, config: Dict) -> str:
    meta = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "platform": platform.platform(),
        "python": sys.version,
        "config": config,
    }
    path = os.path.join(outdir, "metadata.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2)
    return path


def write_rows_csv(outdir: str, rows: List[Dict]) -> str:
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.join(outdir, f"results_{ts}.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    return path


def write_rows_jsonl(outdir: str, rows: List[Dict]) -> str:
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.join(outdir, f"results_{ts}.jsonl")
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    return path