#!/usr/bin/env python3
"""One cold native or quadratic-lift relation query."""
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

from lift import HERE, TARGETS, affine, circuit, point_pair, setup, value


def sha(data):
    return hashlib.sha256(data).hexdigest()


def child_cpu():
    r = resource.getrusage(resource.RUSAGE_CHILDREN)
    return r.ru_utime + r.ru_stime


def parse(stdout, ids):
    assignment = {}
    for line in stdout.splitlines():
        if line.startswith("v "):
            for token in line.split()[1:]:
                v = int(token)
                if v:
                    assignment[abs(v)] = v > 0
    if not all(v in assignment for v in ids):
        raise AssertionError("partial model")
    return [assignment[v] for v in ids]


def main():
    arm, name, rep = sys.argv[1], sys.argv[2], int(sys.argv[3])
    assert arm in ("native", "lift") and name in TARGETS and rep in range(3)
    R = TARGETS[name]
    t0, c0, ch0 = time.perf_counter(), time.process_time(), child_cpu()
    E, S = setup()
    assert E.on_curve(R) and E.mul(349589, R) is None
    expected_check = next(x for x in json.loads((HERE / "checks.json").read_text())["checks"]
                          if x["target"] == name)
    expected = {tuple(tuple(p) for p in pair) for pair in expected_check["point_pairs"]}
    if arm == "native":
        rows, stats, _ = S.lrf(2, R)
        for pair in rows:
            assert all(E.on_curve(P) and P[0] < (1 << S.k) for P in pair)
            assert E.add(*pair) == R
        assert set(rows) == expected
        result = {"target": name, "arm": arm, "rep": rep, "status": "complete",
                  "rows": rows, "native_stats": stats}
    else:
        part, ker, base, diffs = affine(E, S, R)
        c, g, z = circuit(E, base, diffs)
        initial = c.dimacs().encode()
        assert sha(initial) == expected_check["input_sha256"]
        input_vars, input_clauses = c.nvars, len(c.clauses)
        models, rows, conflicts, solver_cpu = [], set(), 0, 0.0
        status = "censored"
        with tempfile.TemporaryDirectory(prefix="lrf-lift-") as tmp:
            cnf = Path(tmp) / "input.cnf"
            for step in range(256):
                remaining = 30-(time.perf_counter()-t0)
                if remaining <= 0:
                    break
                cnf.write_bytes(c.dimacs().encode())
                before = child_cpu()
                try:
                    p = subprocess.run(["kissat", "-s", "--seed=0", str(cnf)],
                                       capture_output=True, text=True, timeout=remaining)
                    solver_cpu += child_cpu()-before
                    stdout, stderr, code = p.stdout, p.stderr, p.returncode
                except subprocess.TimeoutExpired as ex:
                    solver_cpu += child_cpu()-before
                    stdout = (ex.stdout or b"").decode(errors="replace")
                    stderr = (ex.stderr or b"").decode(errors="replace")
                    code = -1
                raw = HERE / "raw"
                raw.mkdir(exist_ok=True)
                (raw / f"{name}_{rep}_{step}.stdout").write_text(stdout)
                (raw / f"{name}_{rep}_{step}.stderr").write_text(stderr)
                if code == -1:
                    break
                match = re.search(r"^c conflicts:\s+(\d+)", stdout, re.M)
                if match:
                    conflicts += int(match.group(1))
                if code == 20:
                    status = "complete"
                    break
                if code != 10:
                    status = "error"
                    break
                gbits = parse(stdout, g)
                zbits = parse(stdout, z)
                mask = sum(int(bit) << i for i, bit in enumerate(gbits))
                x = sum(int(bit) << i for i, bit in enumerate(zbits))
                assert mask not in models
                e1, e2, lam = base
                for i, bit in enumerate(gbits):
                    if bit:
                        e1 ^= diffs[i][0]
                        e2 ^= diffs[i][1]
                        lam ^= diffs[i][2]
                assert value(E, R, e1, e2, x) == 0
                pair = point_pair(E, R, e1, lam, x)
                assert pair in expected
                models.append(mask)
                rows.add(pair)
                c.clause([-v if bit else v for v, bit in zip(g, gbits)])
        if status == "complete":
            assert rows == expected
        result = {"target": name, "arm": arm, "rep": rep, "status": status,
                  "rows": sorted(rows), "models": models, "solver_calls": len(models)+(status == "complete"),
                  "conflicts": conflicts, "solver_cpu_s": solver_cpu,
                  "initial_vars": input_vars, "initial_clauses": input_clauses,
                  "initial_bytes": len(initial), "initial_sha256": sha(initial)}
    result["worker_wall_s"] = time.perf_counter()-t0
    result["worker_cpu_s"] = time.process_time()-c0+child_cpu()-ch0
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
