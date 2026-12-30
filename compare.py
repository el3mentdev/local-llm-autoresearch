"""Compare completed benchmark runs under matched settings."""
import argparse
import csv
import json
import statistics
from pathlib import Path


def read(folder):
    with (folder / "suite.tsv").open() as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    settings = [(r["temp"], r["top_k"], r["limit"], r["rep"]) for r in rows]
    checks = folder / "checks.json"
    return (settings, statistics.mean(float(r["agg_tps"]) for r in rows),
            json.loads(checks.read_text()) if checks.exists() else None)


def verdict(runs, minimum=3):
    settings, reference, gate = runs[0]
    if any(s != settings for s, _, _ in runs):
        raise ValueError("Match repetition count, sampling and output length")
    if gate is None or any(not g or not g["tool_ok"] or g["retrieved"] != 8 or
                           g["lines"] != gate["lines"] for _, _, g in runs):
        return "HOLD: missing, failed or unmatched checks"
    if len(runs) == 3:
        end = runs[2][1]
        if abs(end / reference - 1) > 0.03:
            return "REPEAT: baseline drift exceeds 3%"
        reference = (reference + end) / 2
    gain = 100 * (runs[1][1] / reference - 1)
    decision = "ADVANCE to coding evaluation" if gain >= minimum else "SKIP"
    return f"{decision} ({gain:+.2f}% decode)"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("repeat", type=Path, nargs="?")
    args = parser.parse_args()
    print(verdict([read(path) for path in vars(args).values() if path]))
