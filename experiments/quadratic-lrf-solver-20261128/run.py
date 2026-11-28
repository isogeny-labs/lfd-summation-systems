#!/usr/bin/env python3
"""Fresh-process matched panel for the frozen quadratic LRF screen."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import resource
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
RECORDS = HERE / "runs.jsonl"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def cpu_children():
    r = resource.getrusage(resource.RUSAGE_CHILDREN)
    return r.ru_utime + r.ru_stime


def main():
    checks = json.loads((HERE / "checks.json").read_text())
    assert checks["schema"] == "quadratic-lrf-semantic/v1"
    assert checks["lift_source_sha256"] == sha((HERE / "lift.py").read_bytes())
    done = {(x["target"], x["arm"], x["rep"])
            for x in (json.loads(s) for s in RECORDS.read_text().splitlines())} if RECORDS.exists() else set()
    for rep in range(3):
        for target in ("positive", "negative"):
            for arm in (("native", "lift") if rep % 2 == 0 else ("lift", "native")):
                if (target, arm, rep) in done:
                    continue
                t0, c0 = time.perf_counter(), cpu_children()
                p = subprocess.run([sys.executable, str(HERE / "worker.py"), arm, target, str(rep)],
                                   capture_output=True, check=True)
                wall, direct_child_cpu = time.perf_counter()-t0, cpu_children()-c0
                row = json.loads(p.stdout)
                row.update({"cold_wall_s": wall,
                            "cold_cpu_s": direct_child_cpu,
                            "worker_stdout_sha256": sha(p.stdout),
                            "worker_stderr_sha256": sha(p.stderr),
                            "worker_source_sha256": sha((HERE / "worker.py").read_bytes()),
                            "lift_source_sha256": sha((HERE / "lift.py").read_bytes()),
                            "check_source_sha256": sha((HERE / "check.py").read_bytes())})
                with RECORDS.open("a") as f:
                    f.write(json.dumps(row, sort_keys=True)+"\n")
                print(target, arm, rep, row["status"], len(row["rows"]),
                      round(row["cold_wall_s"], 4), flush=True)


if __name__ == "__main__":
    main()
