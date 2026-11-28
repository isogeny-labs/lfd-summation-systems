#!/usr/bin/env python3
"""Audit the frozen N23 quadratic root-lift comparison."""
import hashlib
import json
from pathlib import Path
import re
from statistics import median

HERE = Path(__file__).resolve().parent
sha = lambda data: hashlib.sha256(data).hexdigest()
checks = json.loads((HERE / "checks.json").read_text())
assert checks["schema"] == "quadratic-lrf-semantic/v1"
for key, file in (("lift_source_sha256", "lift.py"), ("check_source_sha256", "check.py")):
    assert checks[key] == sha((HERE / file).read_bytes())
rows = [json.loads(line) for line in (HERE / "runs.jsonl").read_text().splitlines()]
assert len(rows) == 12 and len({(r["target"],r["arm"],r["rep"]) for r in rows}) == 12
parent_keys = {"cold_wall_s", "cold_cpu_s", "worker_stdout_sha256", "worker_stderr_sha256",
               "worker_source_sha256", "lift_source_sha256", "check_source_sha256"}
summary = {"schema": "quadratic-lrf-analysis/v1", "cells": {}, "raw": {},
           "raw_runs_sha256": sha((HERE / "runs.jsonl").read_bytes()),
           "protocol_sha256": sha((HERE / "PROTOCOL.md").read_bytes()),
           "amendment_sha256": sha((HERE / "AMENDMENT.md").read_bytes()),
           "runner_sha256": sha((HERE / "run.py").read_bytes())}
for target in ("positive", "negative"):
    control = next(c for c in checks["checks"] if c["target"] == target)
    expected = {tuple(tuple(p) for p in pair) for pair in control["point_pairs"]}
    cell = {}
    for arm in ("native", "lift"):
        arm_rows = sorted((r for r in rows if r["target"] == target and r["arm"] == arm),
                          key=lambda r:r["rep"])
        assert len(arm_rows) == 3
        corrected_cpu = []
        for r in arm_rows:
            assert r["status"] == "complete"
            assert {tuple(tuple(p) for p in pair) for pair in r["rows"]} == expected
            assert r["worker_source_sha256"] == sha((HERE / "worker.py").read_bytes())
            assert r["lift_source_sha256"] == checks["lift_source_sha256"]
            assert r["check_source_sha256"] == checks["check_source_sha256"]
            worker_row = {k:v for k,v in r.items() if k not in parent_keys}
            assert sha((json.dumps(worker_row, sort_keys=True)+"\n").encode()) == r["worker_stdout_sha256"]
            assert r["worker_stderr_sha256"] == sha(b"")
            cpu = r["cold_cpu_s"]-(r["solver_cpu_s"] if arm == "lift" else 0)
            assert 0 < cpu < r["cold_cpu_s"]+1e-9
            corrected_cpu.append(cpu)
            if arm == "lift":
                assert r["initial_sha256"] == control["input_sha256"]
                assert r["initial_vars"] == control["vars"]
                assert r["initial_clauses"] == control["clauses"]
                assert r["solver_calls"] == len(r["models"])+1
                assert len(r["models"]) == len(set(r["models"]))
                conflicts = 0
                for step in range(r["solver_calls"]):
                    stdout = (HERE / "raw" / f"{target}_{r['rep']}_{step}.stdout").read_text()
                    stderr = (HERE / "raw" / f"{target}_{r['rep']}_{step}.stderr").read_text()
                    summary["raw"][f"{target}_{r['rep']}_{step}"] = {
                        "stdout_sha256": sha(stdout.encode()),
                        "stderr_sha256": sha(stderr.encode())}
                    assert stderr == ""
                    if step < len(r["models"]):
                        assert "s SATISFIABLE" in stdout
                        assign = {}
                        for line in stdout.splitlines():
                            if line.startswith("v "):
                                for word in line.split()[1:]:
                                    lit = int(word)
                                    if lit:
                                        assign[abs(lit)] = lit > 0
                        mask = sum(int(assign[3+i]) << i for i in range(9))
                        assert mask == r["models"][step]
                    else:
                        assert "s UNSATISFIABLE" in stdout
                    match = re.search(r"^c conflicts:\s+(\d+)", stdout, re.M)
                    assert match
                    conflicts += int(match.group(1))
                assert conflicts == r["conflicts"]
        cell[arm] = {"wall_repeats_s": [r["cold_wall_s"] for r in arm_rows],
                     "wall_median_s": median(r["cold_wall_s"] for r in arm_rows),
                     "corrected_cpu_repeats_s": corrected_cpu,
                     "corrected_cpu_median_s": median(corrected_cpu),
                     "rows": len(expected)}
        if arm == "lift":
            cell[arm]["conflicts_per_run"] = [r["conflicts"] for r in arm_rows]
            cell[arm]["solver_calls_per_run"] = [r["solver_calls"] for r in arm_rows]
            cell[arm]["initial_bytes"] = arm_rows[0]["initial_bytes"]
    cell["lift_over_native_wall"] = cell["lift"]["wall_median_s"]/cell["native"]["wall_median_s"]
    summary["cells"][target] = cell
    print(target, "rows", len(expected), "ratio", round(cell["lift_over_native_wall"],3))
(HERE / "analysis.json").write_text(json.dumps(summary, indent=2, sort_keys=True)+"\n")
