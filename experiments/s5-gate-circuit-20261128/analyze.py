#!/usr/bin/env python3
"""Audit complete SAT enumeration, raw files, point rows, and cold timings."""
from __future__ import annotations

from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
import statistics

HERE = Path(__file__).resolve().parent
raw = HERE / "raw"
records = [json.loads(line) for line in (HERE / "runs.jsonl").read_text().splitlines()]
assert len(records) == 12
assert len({(r["target"], r["arm"], r["rep"]) for r in records}) == 12
checks = json.loads((HERE / "checks.json").read_text())
assert [(x["n"], x["target"]) for x in checks["checks"]] == [
    (3, 0), (3, 1), (19, 238313), (19, 165165)]
cells = defaultdict(list)
for record in records:
    cells[(record["target"], record["arm"])].append(record)
summary = {"schema": "s5-gate-circuit-analysis/v1", "cells": {},
           "raw": [],
           "protocol_sha256": hashlib.sha256((HERE / "PROTOCOL.md").read_bytes()).hexdigest(),
           "circuit_sha256": hashlib.sha256((HERE / "circuit.py").read_bytes()).hexdigest(),
           "run_sha256": hashlib.sha256((HERE / "run.py").read_bytes()).hexdigest(),
           "check_sha256": hashlib.sha256((HERE / "check.py").read_bytes()).hexdigest()}
for target in ("positive", "negative"):
    direct = sorted(cells[target, "direct"], key=lambda x: x["rep"])
    gate = sorted(cells[target, "gate"], key=lambda x: x["rep"])
    assert [r["rep"] for r in direct] == [0, 1, 2]
    assert [r["rep"] for r in gate] == [0, 1, 2]
    expected = {tuple(x) for x in direct[0]["rows"]}
    assert len(expected) == (24 if target == "positive" else 0)
    assert all({tuple(x) for x in r["rows"]} == expected for r in direct)
    assert all(r["status"] == "complete" and
               {tuple(x) for x in r["models"]} == expected and
               r["models_found"] == len(expected) for r in gate)
    assert len({r["initial_sha256"] for r in gate}) == 1
    assert len({r["conflicts"] for r in gate}) == 1
    for r in gate:
        seen_conflicts = 0
        for index in range(r["models_found"]+1):
            stem = f"{target}_{r['rep']}_{index}"
            stdout = (raw / f"{stem}.stdout").read_bytes()
            stderr = (raw / f"{stem}.stderr").read_bytes()
            kind = b"SATISFIABLE" if index < r["models_found"] else b"UNSATISFIABLE"
            assert kind in stdout
            match = re.search(rb"^c conflicts:\s+(\d+)", stdout, re.M)
            assert match
            seen_conflicts += int(match.group(1))
            summary["raw"].append({"stem": stem,
                                   "stdout_sha256": hashlib.sha256(stdout).hexdigest(),
                                   "stderr_sha256": hashlib.sha256(stderr).hexdigest()})
        assert seen_conflicts == r["conflicts"]
    d_wall = statistics.median(r["wall_s"] for r in direct)
    g_wall = statistics.median(r["total_wall_s"] for r in gate)
    summary["cells"][target] = {
        "rows": len(expected), "direct_wall_median_s": d_wall,
        "direct_cpu_median_s": statistics.median(r["cpu_s"] for r in direct),
        "gate_wall_median_s": g_wall,
        "gate_cpu_median_s": statistics.median(r["total_cpu_s"] for r in gate),
        "gate_build_wall_median_s": statistics.median(r["build_wall_s"] for r in gate),
        "gate_build_cpu_median_s": statistics.median(r["build_cpu_s"] for r in gate),
        "gate_solver_cpu_median_s": statistics.median(r["solver_cpu_s"] for r in gate),
        "gate_over_direct_wall": g_wall / d_wall,
        "input_vars": gate[0]["initial_vars"],
        "input_clauses": gate[0]["initial_clauses"],
        "initial_input_bytes": gate[0]["initial_bytes"],
        "initial_input_sha256": gate[0]["initial_sha256"],
        "solver_calls": gate[0]["models_found"]+1,
        "solver_conflicts": gate[0]["conflicts"],
        "direct_wall_repeats_s": [r["wall_s"] for r in direct],
        "gate_wall_repeats_s": [r["total_wall_s"] for r in gate]}
path = HERE / "analysis.json"
path.write_text(json.dumps(summary, indent=2, sort_keys=True)+"\n")
for target, cell in summary["cells"].items():
    print(target, cell["rows"], round(cell["direct_wall_median_s"], 4),
          round(cell["gate_wall_median_s"], 4),
          round(cell["gate_over_direct_wall"], 2))
