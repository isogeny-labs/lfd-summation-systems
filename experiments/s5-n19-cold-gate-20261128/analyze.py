#!/usr/bin/env python3
"""Independent receipt and cap audit for the frozen N19 S5 screen."""
from __future__ import annotations

from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
import statistics

HERE = Path(__file__).resolve().parent
records = [json.loads(line) for line in (HERE / "runs.jsonl").read_text().splitlines()]
assert len(records) == 18
assert len({(r["target"], r["arm"], r["rep"]) for r in records}) == 18
by_cell = defaultdict(list)
for r in records:
    by_cell[(r["target"], r["arm"])].append(r)
assert set(by_cell) == {(t, a) for t in ("positive", "negative")
                       for a in ("direct", "tree", "onewitness")}
summary = {"schema": "s5-n19-cold-gate-analysis/v1", "cells": {}}
for (target, arm), group in sorted(by_cell.items()):
    assert sorted(r["rep"] for r in group) == [0, 1, 2]
    if arm == "direct":
        counts = {r["row_count"] for r in group}
        assert counts == ({24} if target == "positive" else {0})
        assert len({r["row_sha256"] for r in group}) == 1
        entry = {"row_count": next(iter(counts)),
                 "row_sha256": group[0]["row_sha256"],
                 "median_wall_s": statistics.median(r["wall_s"] for r in group),
                 "median_cpu_s": statistics.median(r["cpu_s"] for r in group),
                 "group_additions": group[0]["group_additions"]}
    else:
        assert len({r["input_sha256"] for r in group}) == 1
        assert len({r["input_bytes"] for r in group}) == 1
        run_details = []
        for r in group:
            stem = f"{target}_{arm}_{r['rep']}"
            data = {}
            for suffix, key in (("stdout", "stdout_sha256"),
                                ("stderr", "stderr_sha256"),
                                ("out", "output_sha256")):
                raw = (HERE / "raw" / f"{stem}.{suffix}").read_bytes()
                assert hashlib.sha256(raw).hexdigest() == r[key]
                data[suffix] = raw
            lines = re.findall(rb"^\s*(\d+)\s+\d+\s+\d+\s+(\d+)\s+x\s+(\d+)\s+", data["stderr"], re.M)
            run_details.append({"rep": r["rep"], "state": r["state"],
                                "logged_f4_steps": len(lines),
                                "max_logged_f4_degree": max((int(x[0]) for x in lines), default=None),
                                "max_logged_matrix_cells": max((int(x[1])*int(x[2]) for x in lines), default=None)})
        assert all(r["state"] == "timeout" for r in group)
        entry = {"states": [r["state"] for r in group],
                 "input_bytes": group[0]["input_bytes"],
                 "input_sha256": group[0]["input_sha256"],
                 "median_build_wall_s": statistics.median(r["build_wall_s"] for r in group),
                 "median_build_cpu_s": statistics.median(r["build_cpu_s"] for r in group),
                 "median_solve_wall_lower_s": statistics.median(r["solve_wall_s"] for r in group),
                 "median_solve_cpu_lower_s": statistics.median(r["solve_cpu_s"] for r in group),
                 "runs": run_details}
    summary["cells"][f"{target}_{arm}"] = entry
fresh = [json.loads(line) for line in (HERE / "fresh-direct-runs.jsonl").read_text().splitlines()]
assert len(fresh) == 6
summary["fresh_direct"] = {}
for target in ("positive", "negative"):
    group = [r for r in fresh if r["target"] == target]
    assert sorted(r["rep"] for r in group) == [0, 1, 2]
    assert {r["row_count"] for r in group} == ({24} if target == "positive" else {0})
    assert {r["row_sha256"] for r in group} == {summary["cells"][f"{target}_direct"]["row_sha256"]}
    summary["fresh_direct"][target] = {
        "median_wall_s": statistics.median(r["fresh_wall_s"] for r in group),
        "median_cpu_s": statistics.median(r["fresh_cpu_s"] for r in group),
        "row_count": group[0]["row_count"]}
summary["source_sha256"] = hashlib.sha256((HERE / "run.py").read_bytes()).hexdigest()
summary["protocol_sha256"] = hashlib.sha256((HERE / "PROTOCOL.md").read_bytes()).hexdigest()
path = HERE / "analysis.json"
path.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
for key, value in summary["cells"].items():
    print(key, value.get("row_count", "censored"),
          value.get("median_wall_s", value.get("median_build_wall_s")))
