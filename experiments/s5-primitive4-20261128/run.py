#!/usr/bin/env python3
"""Three fresh-process matched repetitions on the primitive S5 target."""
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


def children_cpu():
    r = resource.getrusage(resource.RUSAGE_CHILDREN)
    return r.ru_utime+r.ru_stime


def main():
    checks = json.loads((HERE / "checks.json").read_text())
    assert checks["schema"] == "s5-primitive4-control/v1"
    assert checks["source_sha256"] == sha((HERE / "check.py").read_bytes())
    done = {(row["arm"],row["rep"]) for row in
            (json.loads(x) for x in RECORDS.read_text().splitlines())} if RECORDS.exists() else set()
    for rep in range(3):
        for arm in (("direct","gate") if rep % 2 == 0 else ("gate","direct")):
            if (arm,rep) in done:
                continue
            t0,c0 = time.perf_counter(),children_cpu()
            p = subprocess.run([sys.executable,str(HERE / "worker.py"),arm,str(rep)],
                               capture_output=True,check=True,timeout=35)
            row = json.loads(p.stdout)
            row.update({"cold_wall_s":time.perf_counter()-t0,
                        "cold_cpu_s":children_cpu()-c0,
                        "worker_stdout_sha256":sha(p.stdout),
                        "worker_stderr_sha256":sha(p.stderr),
                        "worker_source_sha256":sha((HERE / "worker.py").read_bytes()),
                        "control_source_sha256":checks["source_sha256"]})
            with RECORDS.open("a") as f:
                f.write(json.dumps(row,sort_keys=True)+"\n")
            print(arm,rep,row["status"],row.get("models_found",row.get("row_count")),
                  round(row["cold_wall_s"],3),flush=True)


if __name__ == "__main__":
    main()
