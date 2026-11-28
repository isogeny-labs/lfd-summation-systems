#!/usr/bin/env python3
"""Three cold incremental CryptoMiniSat and matched direct repetitions."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import resource
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PREV = ROOT / "experiments/s5-gate-circuit-20261128"
sys.path.insert(0, str(PREV))
sys.path.insert(0, str(ROOT))
from circuit import build  # noqa: E402
from check import direct  # noqa: E402
from csd.ic_dreg import BinaryCurve, binary_field, binary_modulus  # noqa: E402

SOURCE_SHA = "b85441ab0ad9dbc19ec9edd4cd6bbef4e5025154f483ec5a20a63200e455cdd7"
OLD = ROOT / "experiments/s5-n19-cold-gate-20261128/run.py"
OLD_SHA = "3f5a2a8709f9a84fad145f0d9ce56e2c40be0dc0842d21ad698565144454306f"
BASE = (1, 3, 5, 6, 7, 8, 11, 13)
TARGETS = {"positive": (238313, 23725), "negative": (165165, 232688)}
RECORDS = HERE / "runs.jsonl"
RAW = HERE / "raw"
BINARY = HERE / "incremental"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def child_cpu():
    r = resource.getrusage(resource.RUSAGE_CHILDREN)
    return r.ru_utime + r.ru_stime


def record(row):
    with RECORDS.open("a") as out:
        out.write(json.dumps(row, sort_keys=True) + "\n")
    print(row["target"], row["arm"], row["rep"],
          round(row["wall_s"], 4), row.get("status", "complete"), flush=True)


def main():
    assert sha((PREV / "circuit.py").read_bytes()) == SOURCE_SHA
    assert sha(OLD.read_bytes()) == OLD_SHA
    assert json.loads((PREV / "checks.json").read_text())["schema"] == "s5-gate-semantic-check/v1"
    RAW.mkdir(exist_ok=True)
    source = HERE / "incremental.cpp"
    subprocess.run(["clang++", "-std=c++17", "-O2", "-Wno-deprecated-literal-operator",
                    str(source), "-I/opt/homebrew/include", "-L/opt/homebrew/lib",
                    "-lcryptominisat5", "-o", str(BINARY)], check=True)
    solver_version = subprocess.check_output(["cryptominisat5", "--version"], text=True).splitlines()[1]
    C = BinaryCurve(binary_field(19), 0, 1)
    done = {(x["target"], x["arm"], x["rep"])
            for x in (json.loads(line) for line in RECORDS.read_text().splitlines())} if RECORDS.exists() else set()
    for name, target_point in TARGETS.items():
        assert C.on_curve(target_point) and C.mul(130873, target_point) is None
        for rep in range(3):
            if (name, "direct", rep) not in done:
                t0, c0 = time.perf_counter(), child_cpu()
                p = subprocess.run([sys.executable, str(OLD), "--direct-once", name],
                                   capture_output=True, check=True)
                direct_rows = sorted(tuple(x["x"]) for x in json.loads(p.stdout)["rows"])
                assert len(direct_rows) == (24 if name == "positive" else 0)
                record({"target": name, "arm": "direct", "rep": rep,
                        "wall_s": time.perf_counter()-t0, "cpu_s": child_cpu()-c0,
                        "rows": direct_rows, "stdout_sha256": sha(p.stdout),
                        "stderr_sha256": sha(p.stderr)})
            else:
                direct_rows = sorted(tuple(x) for x in next(json.loads(line)["rows"]
                    for line in RECORDS.read_text().splitlines()
                    if (lambda x: (x["target"],x["arm"],x["rep"])) (json.loads(line)) == (name,"direct",rep)))
            if (name, "incremental", rep) in done:
                continue
            t0, self0, child0 = time.perf_counter(), time.process_time(), child_cpu()
            circuit, leaves, _, _ = build(19, binary_modulus(19), 4, BASE, target_point[0])
            cnf_bytes = circuit.dimacs().encode()
            leaf_ids = [str(v) for block in leaves for v in block]
            with tempfile.TemporaryDirectory(prefix="s5-incr-") as tmp:
                cnf = Path(tmp) / "query.cnf"
                cnf.write_bytes(cnf_bytes)
                remaining = max(0.01, 30-(time.perf_counter()-t0))
                try:
                    p = subprocess.run([str(BINARY), str(cnf), *leaf_ids, str(remaining), "256"],
                                       capture_output=True, text=True, timeout=remaining+1)
                    stdout, stderr, exit_code = p.stdout, p.stderr, p.returncode
                except subprocess.TimeoutExpired as ex:
                    stdout = (ex.stdout or b"").decode(errors="replace")
                    stderr = (ex.stderr or b"").decode(errors="replace")
                    exit_code = -1
            (RAW / f"{name}_{rep}.stdout").write_text(stdout)
            (RAW / f"{name}_{rep}.stderr").write_text(stderr)
            models, conflicts, status = [], 0, "censored"
            for line in stdout.splitlines():
                parts = line.split()
                if len(parts) < 3 or parts[0] != "s":
                    raise AssertionError(f"bad solver line: {line}")
                if parts[1] == "SAT":
                    bits = parts[2]
                    assert len(bits) == 16 and set(bits) <= {"0", "1"}
                    row = tuple(sum((bits[4*j+i] == "1") << i for i in range(4)) for j in range(4))
                    assert row not in models and direct(C, row, target_point[0]) and row in direct_rows
                    models.append(row)
                    conflicts = int(parts[3])
                else:
                    assert parts[1] in ("UNSAT", "TIME", "CAP")
                    status, conflicts = ("complete" if parts[1] == "UNSAT" else "censored"), int(parts[2])
            if status == "complete":
                assert exit_code == 0 and sorted(models) == direct_rows
            record({"target": name, "arm": "incremental", "rep": rep,
                    "status": status, "exit_code": exit_code, "wall_s": time.perf_counter()-t0,
                    "cpu_s": time.process_time()-self0+child_cpu()-child0,
                    "models": models, "conflicts": conflicts,
                    "solver_calls": len(models)+(1 if status == "complete" else 0),
                    "initial_vars": circuit.nvars, "initial_clauses": len(circuit.clauses),
                    "input_bytes": len(cnf_bytes), "input_sha256": sha(cnf_bytes),
                    "solver_version": solver_version, "binary_sha256": sha(BINARY.read_bytes()),
                    "source_sha256": sha(source.read_bytes()),
                    "stdout_sha256": sha(stdout.encode()), "stderr_sha256": sha(stderr.encode())})


if __name__ == "__main__":
    main()
