#!/usr/bin/env python3
"""Cold SAT enumeration and matched fresh direct queries on frozen N19 targets."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import resource
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from csd.ic_dreg import BinaryCurve, binary_field, binary_modulus  # noqa: E402
from circuit import build  # noqa: E402
from check import direct  # noqa: E402

RAW = HERE / "raw"
RECORDS = HERE / "runs.jsonl"
BASE = (1, 3, 5, 6, 7, 8, 11, 13)
TARGETS = {"positive": (238313, 23725), "negative": (165165, 232688)}
OLD = ROOT / "experiments/s5-n19-cold-gate-20261128/run.py"
OLD_SHA = "3f5a2a8709f9a84fad145f0d9ce56e2c40be0dc0842d21ad698565144454306f"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def cpu_children():
    u = resource.getrusage(resource.RUSAGE_CHILDREN)
    return u.ru_utime + u.ru_stime


def parse_model(stdout, ids):
    assignment = {}
    for line in stdout.splitlines():
        if line.startswith("v "):
            for token in line.split()[1:]:
                literal = int(token)
                if literal:
                    assignment[abs(literal)] = literal > 0
    if not all(i in assignment for i in ids):
        raise AssertionError("incomplete SAT model")
    return tuple(assignment[i] for i in ids)


def direct_run(name, rep):
    assert sha(OLD.read_bytes()) == OLD_SHA
    t0, c0 = time.perf_counter(), cpu_children()
    p = subprocess.run([sys.executable, str(OLD), "--direct-once", name],
                       capture_output=True, check=True)
    wall, cpu = time.perf_counter()-t0, cpu_children()-c0
    output = json.loads(p.stdout)
    rows = sorted(tuple(row["x"]) for row in output["rows"])
    assert len(rows) == (24 if name == "positive" else 0)
    return {"target": name, "arm": "direct", "rep": rep,
            "wall_s": wall, "cpu_s": cpu, "rows": [list(x) for x in rows],
            "stdout_sha256": sha(p.stdout), "stderr_sha256": sha(p.stderr)}


def circuit_run(C, name, rep, expected):
    target = TARGETS[name][0]
    t0, c0 = time.perf_counter(), time.process_time()
    circuit, leaves, _, _ = build(19, binary_modulus(19), 4, BASE, target)
    ids = [v for block in leaves for v in block]
    initial = circuit.dimacs().encode()
    build_wall, build_cpu = time.perf_counter()-t0, time.process_time()-c0
    models, conflicts, solver_cpu, total_bytes = [], 0, 0.0, 0
    status = "censored"
    with tempfile.TemporaryDirectory(prefix="s5-gate-") as temp:
        cnf = Path(temp) / "input.cnf"
        while len(models) < 256:
            remaining = 30 - (time.perf_counter()-t0)
            if remaining <= 0:
                break
            data = circuit.dimacs().encode()
            total_bytes += len(data)
            cnf.write_bytes(data)
            c1 = cpu_children()
            try:
                p = subprocess.run(["kissat", "-s", "--seed=0", str(cnf)],
                                   capture_output=True, text=True,
                                   timeout=remaining)
                solver_cpu += cpu_children()-c1
            except subprocess.TimeoutExpired as err:
                solver_cpu += cpu_children()-c1
                (RAW / f"{name}_{rep}_{len(models)}.timeout").write_text(
                    (err.stdout or b"").decode(errors="replace") if isinstance(err.stdout, bytes)
                    else (err.stdout or ""))
                break
            (RAW / f"{name}_{rep}_{len(models)}.stdout").write_text(p.stdout)
            (RAW / f"{name}_{rep}_{len(models)}.stderr").write_text(p.stderr)
            found = re.search(r"^c conflicts:\s+(\d+)", p.stdout, re.M)
            if found:
                conflicts += int(found.group(1))
            if p.returncode == 20:
                status = "complete"
                break
            if p.returncode != 10:
                status = "error"
                break
            bits = parse_model(p.stdout, ids)
            xs = tuple(sum(int(bits[4*j+i]) << i for i in range(4))
                       for j in range(4))
            if xs in models:
                raise AssertionError("duplicate leaf tuple")
            if not direct(C, xs, target) or xs not in expected:
                raise AssertionError(f"invalid relation model {name}: {xs}")
            models.append(xs)
            circuit.clause([-v if bit else v for v, bit in zip(ids, bits)])
    if status == "complete" and set(models) != expected:
        raise AssertionError(f"incomplete enumerated rows {name}")
    return {"target": name, "arm": "gate", "rep": rep,
            "status": status, "build_wall_s": build_wall,
            "build_cpu_s": build_cpu,
            "total_wall_s": time.perf_counter()-t0,
            "total_cpu_s": time.process_time()-c0+solver_cpu,
            "solver_cpu_s": solver_cpu,
            "initial_vars": circuit.nvars, "initial_clauses": len(circuit.clauses)-len(models),
            "initial_bytes": len(initial), "initial_sha256": sha(initial),
            "total_dimacs_bytes": total_bytes, "conflicts": conflicts,
            "models": [list(x) for x in models], "models_found": len(models)}


def main():
    check = json.loads((HERE / "checks.json").read_text())
    assert len(check["checks"]) == 4
    C = BinaryCurve(binary_field(19), 0, 1)
    for name, point in TARGETS.items():
        assert C.on_curve(point) and C.mul(130873, point) is None
    RAW.mkdir(exist_ok=True)
    done = set()
    if RECORDS.exists():
        for line in RECORDS.read_text().splitlines():
            item = json.loads(line)
            done.add((item["target"], item["arm"], item["rep"]))
    for name in TARGETS:
        for rep in range(3):
            if (name, "direct", rep) not in done:
                result = direct_run(name, rep)
                with RECORDS.open("a") as f:
                    f.write(json.dumps(result, sort_keys=True)+"\n")
                print(name, "direct", rep, round(result["wall_s"], 3), flush=True)
            else:
                result = next(json.loads(line) for line in RECORDS.read_text().splitlines()
                              if (json.loads(line)["target"], json.loads(line)["arm"],
                                  json.loads(line)["rep"]) == (name, "direct", rep))
            if (name, "gate", rep) in done:
                continue
            expected = {tuple(x) for x in result["rows"]}
            output = circuit_run(C, name, rep, expected)
            with RECORDS.open("a") as f:
                f.write(json.dumps(output, sort_keys=True)+"\n")
            print(name, "gate", rep, output["status"], output["models_found"],
                  round(output["total_wall_s"], 3), flush=True)


if __name__ == "__main__":
    main()
