#!/usr/bin/env python3
"""Audit primitive four-column S5 parity, solver output and cold costs."""
import hashlib
import json
from pathlib import Path
import re
from statistics import median

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sha = lambda data: hashlib.sha256(data).hexdigest()
checks = json.loads((HERE / "checks.json").read_text())
assert checks["source_sha256"] == sha((HERE / "check.py").read_bytes())
assert sha((ROOT / "experiments/s5-gate-circuit-20261128/run.py").read_bytes()) == "443223a9cc375c37ef21e22637bc8446eab2115b9df932ff150205dba18c5248"
records = [json.loads(x) for x in (HERE / "runs.jsonl").read_text().splitlines()]
assert len(records) == 6 and len({(r["arm"],r["rep"]) for r in records}) == 6
expected = {tuple(x) for x in checks["rows"]}
assert len(expected) == 24 and {tuple(sorted(x)) for x in expected} == {(3,5,6,8)}
parent_keys = {"cold_wall_s","cold_cpu_s","worker_stdout_sha256","worker_stderr_sha256",
               "worker_source_sha256","control_source_sha256"}
summary = {"schema":"s5-primitive4-analysis/v1","arms":{},"raw":{},
           "checks_sha256":sha((HERE / "checks.json").read_bytes()),
           "runs_sha256":sha((HERE / "runs.jsonl").read_bytes()),
           "protocol_sha256":sha((HERE / "PROTOCOL.md").read_bytes()),
           "worker_sha256":sha((HERE / "worker.py").read_bytes()),
           "runner_sha256":sha((HERE / "run.py").read_bytes())}
for arm in ("direct","gate"):
    rs = sorted((r for r in records if r["arm"] == arm),key=lambda r:r["rep"])
    assert len(rs)==3
    for r in rs:
        assert r["target_point"] == checks["target"] and r["status"] == "complete"
        assert r["worker_source_sha256"] == summary["worker_sha256"]
        assert r["control_source_sha256"] == checks["source_sha256"]
        worker_row = {k:v for k,v in r.items() if k not in parent_keys}
        assert sha((json.dumps(worker_row,sort_keys=True)+"\n").encode()) == r["worker_stdout_sha256"]
        assert r["worker_stderr_sha256"] == sha(b"")
        if arm == "direct":
            assert r["row_count"] == 24 and r["row_sha256"] == checks["row_sha256"]
            assert {tuple(x["x"]) for x in r["rows"]} == expected
            canonical = set()
            for row in r["rows"]:
                pts = tuple(tuple(P) for P in row["points"])
                assert len({P[0] for P in pts}) == 4
                canonical.add(tuple(sorted(pts)))
            selected = tuple(sorted(tuple(P) for P in checks["points"]))
            assert canonical == {selected}
        else:
            assert r["models_found"] == 24 and r["initial_sha256"] == checks["input_sha256"]
            assert r["initial_bytes"] == checks["input_bytes"]
            assert r["initial_vars"] == checks["input_vars"]
            assert r["initial_clauses"] == checks["input_clauses"]
            assert {tuple(x) for x in r["models"]} == expected
            conflicts = 0
            for i in range(25):
                stem = f"primitive_{r['rep']}_{i}"
                stdout = (HERE / "raw" / f"{stem}.stdout").read_bytes()
                stderr = (HERE / "raw" / f"{stem}.stderr").read_bytes()
                summary["raw"][stem] = {"stdout_sha256":sha(stdout),"stderr_sha256":sha(stderr)}
                assert (b"s SATISFIABLE" in stdout) if i<24 else (b"s UNSATISFIABLE" in stdout)
                match = re.search(rb"^c conflicts:\s+(\d+)",stdout,re.M)
                assert match
                conflicts += int(match.group(1))
            assert conflicts == r["conflicts"]
    summary["arms"][arm] = {"wall_repeats_s":[r["cold_wall_s"] for r in rs],
        "cpu_repeats_s":[r["cold_cpu_s"] for r in rs],
        "wall_median_s":median(r["cold_wall_s"] for r in rs),
        "cpu_median_s":median(r["cold_cpu_s"] for r in rs)}
    if arm == "gate":
        summary["arms"][arm]["conflicts_per_run"]=[r["conflicts"] for r in rs]
        summary["arms"][arm]["solver_calls_per_run"]=[25]*3
summary["gate_over_direct_wall"] = summary["arms"]["gate"]["wall_median_s"]/summary["arms"]["direct"]["wall_median_s"]
(HERE / "analysis.json").write_text(json.dumps(summary,indent=2,sort_keys=True)+"\n")
print("complete primitive target",round(summary["gate_over_direct_wall"],2),"wall ratio")
