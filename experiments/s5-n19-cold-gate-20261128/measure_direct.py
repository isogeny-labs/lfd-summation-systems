#!/usr/bin/env python3
"""Fresh-process direct control, including Python startup and source checks."""
from __future__ import annotations

import json
from pathlib import Path
import resource
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
out = HERE / "fresh-direct-runs.jsonl"
if out.exists():
    raise FileExistsError(out)
with out.open("w") as f:
    for target in ("positive", "negative"):
        for rep in range(3):
            c0 = resource.getrusage(resource.RUSAGE_CHILDREN)
            t0 = time.perf_counter()
            p = subprocess.run([sys.executable, str(HERE / "run.py"),
                                "--direct-once", target],
                               capture_output=True, check=True)
            wall = time.perf_counter()-t0
            c1 = resource.getrusage(resource.RUSAGE_CHILDREN)
            result = json.loads(p.stdout)
            if result["row_count"] != (24 if target == "positive" else 0):
                raise AssertionError("direct oracle drift")
            record = {"target": target, "rep": rep, "fresh_wall_s": wall,
                      "fresh_cpu_s": (c1.ru_utime+c1.ru_stime)-
                                     (c0.ru_utime+c0.ru_stime),
                      "row_count": result["row_count"],
                      "row_sha256": result["row_sha256"]}
            f.write(json.dumps(record, sort_keys=True)+"\n")
            f.flush()
            print(target, rep, round(wall, 4), flush=True)
