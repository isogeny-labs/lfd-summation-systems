#!/usr/bin/env python3
"""Audit coverage, source custody and row hashes of the native panel."""

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
record = json.loads((HERE / "full_output_runs.json").read_text())
assert record["schema"] == "hamming-w3-full-output.v1"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


for file, key in (("native_full_output.cpp", "source_sha256"),
                  ("native_direct.cpp", "inherited_source_sha256"),
                  ("native_input.txt", "input_sha256"),
                  ("results.json", "frozen_json_sha256")):
    assert digest(HERE / file) == record[key], file

runs = record["runs"]
assert len(runs) == 6
assert [(r["repetition"], r["n"]) for r in runs] == [
    (0, 17), (0, 19), (1, 19), (1, 17), (2, 17), (2, 19)]
for run in runs:
    n = run["n"]
    metrics = run["metrics"]
    assert run["exit_code"] == 0 and run["stderr"] == ""
    assert metrics["n"] == n and metrics["targets_checked"] == 12
    assert metrics["rows_emitted"] == {17: 6659, 19: 7836}[n]
    assert run["rows_sha256"] == digest(HERE / f"full_rows_n{n}.txt")
    assert len((HERE / f"full_rows_n{n}.txt").read_bytes().splitlines()) == metrics["rows_emitted"]
    assert len(metrics["target_wall"]) == len(metrics["target_cpu"]) == 12
    assert all(t >= 0 for t in metrics["target_wall"] + metrics["target_cpu"])
    assert metrics["pair_wall"] > 0 and metrics["process_wall"] > 0
print("verified six complete-output runs, source hashes and row files")
