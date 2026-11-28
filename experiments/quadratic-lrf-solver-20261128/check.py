#!/usr/bin/env python3
"""Independent exhaustive root projection and bounded gate semantic checks."""
import hashlib
import json
from pathlib import Path
import random

from lift import HERE, TARGETS, affine, circuit, point_pair, setup, value


def assignment(g_ids, z_ids, mask, x):
    return {**{v: bool(mask >> i & 1) for i, v in enumerate(g_ids)},
            **{v: bool(x >> i & 1) for i, v in enumerate(z_ids)}}


def check_one(E, S, name, R):
    F = E.F
    native, stats, _ = S.lrf(2, R)
    part, ker, base, diffs = affine(E, S, R)
    c, g_ids, z_ids = circuit(E, base, diffs)
    rng = random.Random(280121 + R[0])
    inspected, roots, recovered = 0, 0, set()
    for mask in range(1 << len(ker)):
        e1, e2, lam = base
        s = part
        for i, h in enumerate(ker):
            if mask >> i & 1:
                s ^= h
                e1 ^= diffs[i][0]
                e2 ^= diffs[i][1]
                lam ^= diffs[i][2]
        assert s == part ^ __import__("functools").reduce(
            lambda a,b:a^b, (ker[i] for i in range(len(ker)) if mask >> i & 1), 0)
        found = []
        for x in range(1 << S.k):
            if value(E, R, e1, e2, x) == 0:
                found.append(x)
        assert len(found) <= 2
        for x in found:
            recovered.add(point_pair(E, R, e1, lam, x))
            assert c.evaluate_clauses(assignment(g_ids, z_ids, mask, x))
        roots += len(found)
        for _ in range(2):
            x = rng.randrange(1 << S.k)
            assert c.evaluate_clauses(assignment(g_ids, z_ids, mask, x)) == (x in found)
            inspected += 1
    assert recovered == set(native)
    assert len(recovered) == (2 if name == "positive" else 0)
    return {"target": name, "point": R, "kernel_assignments": 512,
            "root_equations_checked": 512*(1 << S.k),
            "gate_assignments_checked": inspected+roots,
            "raw_roots": roots, "point_pairs": [list(p) for p in sorted(recovered)],
            "native_stats": stats, "input_sha256": hashlib.sha256(c.dimacs().encode()).hexdigest(),
            "vars": c.nvars, "clauses": len(c.clauses)}


def main():
    E, S = setup()
    rows = [check_one(E, S, name, R) for name, R in TARGETS.items()]
    output = {"schema": "quadratic-lrf-semantic/v1", "checks": rows,
              "lift_source_sha256": hashlib.sha256((HERE / "lift.py").read_bytes()).hexdigest(),
              "check_source_sha256": hashlib.sha256((HERE / "check.py").read_bytes()).hexdigest()}
    (HERE / "checks.json").write_text(json.dumps(output, indent=2, sort_keys=True)+"\n")
    for row in rows:
        print(row["target"], row["raw_roots"], len(row["point_pairs"]),
              row["gate_assignments_checked"])


if __name__ == "__main__":
    main()
