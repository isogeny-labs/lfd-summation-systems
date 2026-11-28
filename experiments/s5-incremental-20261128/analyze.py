#!/usr/bin/env python3
"""Audit frozen incremental S5 cold-query records and raw solver output."""
import hashlib
import json
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
PREV = HERE.parent / "s5-gate-circuit-20261128"


def sha(data):
    return hashlib.sha256(data).hexdigest()


rows = [json.loads(x) for x in (HERE / "runs.jsonl").read_text().splitlines()]
assert len(rows) == 12
assert len({(r["target"], r["arm"], r["rep"]) for r in rows}) == 12
assert sha((PREV / "circuit.py").read_bytes()) == "b85441ab0ad9dbc19ec9edd4cd6bbef4e5025154f483ec5a20a63200e455cdd7"
old = json.loads((PREV / "analysis.json").read_text())
summary = {"schema": "s5-incremental-analysis/v1", "cells": {},
           "source_sha256": sha((HERE / "incremental.cpp").read_bytes()),
           "runner_sha256": sha((HERE / "run.py").read_bytes()),
           "protocol_sha256": sha((HERE / "PROTOCOL.md").read_bytes()),
           "runs_sha256": sha((HERE / "runs.jsonl").read_bytes())}
for target in ("positive", "negative"):
    direct = sorted((r for r in rows if r["target"] == target and r["arm"] == "direct"), key=lambda r:r["rep"])
    inc = sorted((r for r in rows if r["target"] == target and r["arm"] == "incremental"), key=lambda r:r["rep"])
    assert len(direct) == len(inc) == 3
    expected = set(tuple(x) for x in direct[0]["rows"])
    assert len(expected) == old["cells"][target]["rows"]
    for r in direct:
        assert set(tuple(x) for x in r["rows"]) == expected
    for r in inc:
        assert r["source_sha256"] == summary["source_sha256"]
        assert r["input_sha256"] == old["cells"][target]["initial_input_sha256"]
        assert r["input_bytes"] == old["cells"][target]["initial_input_bytes"]
        assert r["initial_vars"] == old["cells"][target]["input_vars"]
        assert r["initial_clauses"] == old["cells"][target]["input_clauses"]
        models = [tuple(x) for x in r["models"]]
        assert len(models) == len(set(models)) and set(models) <= expected
        assert r["solver_calls"] == len(models)+(r["status"] == "complete")
        assert r["status"] in ("complete", "censored")
        if r["status"] == "complete":
            assert set(models) == expected and r["exit_code"] == 0
        name = f"{target}_{r['rep']}"
        stdout = (HERE / "raw" / f"{name}.stdout").read_bytes()
        stderr = (HERE / "raw" / f"{name}.stderr").read_bytes()
        assert sha(stdout) == r["stdout_sha256"] and sha(stderr) == r["stderr_sha256"]
        solver_lines = [x.split() for x in stdout.decode().splitlines()]
        assert sum(x[:2] == ["s", "SAT"] for x in solver_lines) == len(models)
        if r["status"] == "complete":
            assert solver_lines[-1][:2] == ["s", "UNSAT"]
        for x in solver_lines:
            assert x[0] == "s"
        if solver_lines:
            assert r["conflicts"] == int(solver_lines[-1][-1])
    summary["cells"][target] = {
        "direct_rows": len(expected),
        "direct_wall_median_s": median(r["wall_s"] for r in direct),
        "direct_cpu_median_s": median(r["cpu_s"] for r in direct),
        "incremental_wall_repeats_s": [r["wall_s"] for r in inc],
        "incremental_cpu_repeats_s": [r["cpu_s"] for r in inc],
        "incremental_statuses": [r["status"] for r in inc],
        "incremental_model_counts": [len(r["models"]) for r in inc],
        "incremental_conflicts": [r["conflicts"] for r in inc],
        "solver_versions": sorted(set(r["solver_version"] for r in inc)),
        "binary_hashes": sorted(set(r["binary_sha256"] for r in inc)),
    }
    print(target, "direct median", round(summary["cells"][target]["direct_wall_median_s"],4),
          "incremental", summary["cells"][target]["incremental_statuses"],
          summary["cells"][target]["incremental_model_counts"])
(HERE / "analysis.json").write_text(json.dumps(summary, indent=2, sort_keys=True)+"\n")
