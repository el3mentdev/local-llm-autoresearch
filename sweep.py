"""Run reference, candidates and repeated reference against preconfigured endpoints."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

from compare import read, verdict


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("plan", type=Path)
    p.add_argument("--reps", type=int, default=2)
    a = p.parse_args()
    plan = json.loads(a.plan.read_text())
    labels = [item["arm"] for item in plan]
    if len(plan) < 2 or any(not re.fullmatch("[a-zA-Z0-9_-]+", name) for name in labels):
        p.error("Include a reference and at least one candidate with simple arm labels")
    labels.append(labels[0] + "-repeat")
    if len(labels) != len(set(labels)) or any((Path("runs") / name).exists() for name in labels):
        p.error("Choose distinct, unused arm names")
    runs = []
    for name, item in zip(labels, plan + [plan[0]]):
        print("Running", name, flush=True)
        cmd = [sys.executable, "bench.py", name, "--model", item["model"], "--base", item["base"],
               "--reps", str(a.reps), "--check"]
        result = subprocess.run(cmd)
        folder = Path("runs") / name
        if result.returncode and not (folder / "checks.json").is_file():
            raise SystemExit(f"Benchmark failed for {name}")
        runs.append(read(folder))
    for label, candidate in zip(labels[1:-1], runs[1:-1]):
        print(label, verdict([runs[0], candidate, runs[-1]]))


if __name__ == "__main__":
    main()
