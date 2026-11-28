#!/usr/bin/env python3
"""Freeze and independently validate the primitive four-column control."""
from __future__ import annotations

import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import random
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/s5-gate-circuit-20261128"))
sys.path.insert(0, str(ROOT))
from circuit import build  # noqa: E402
from check import predicate, eval_circuit  # noqa: E402

OLD = ROOT / "experiments/s5-n19-cold-gate-20261128/run.py"
assert hashlib.sha256(OLD.read_bytes()).hexdigest() == "3f5a2a8709f9a84fad145f0d9ce56e2c40be0dc0842d21ad698565144454306f"
assert hashlib.sha256((ROOT / "experiments/s5-gate-circuit-20261128/circuit.py").read_bytes()).hexdigest() == "b85441ab0ad9dbc19ec9edd4cd6bbef4e5025154f483ec5a20a63200e455cdd7"
spec = importlib.util.spec_from_file_location("_primitive_old", OLD)
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
TARGET = (409929, 315566)
POINTS = ((3, 170824), (5, 503251), (6, 410866), (8, 441746))


def main():
    C, _ = old.setup()
    F = C.F
    signed = [P for x in old.BASE for P in (C.lift_x(x), C.neg(C.lift_x(x)))]
    short = set()
    for arity in (1, 2, 3):
        for points in itertools.product(signed, repeat=arity):
            total = None
            for P in points:
                total = C.add(total, P)
            short.add(total)
    selected = None
    candidates = 0
    for xs in itertools.combinations((x for x in old.BASE if x != 1), 4):
        choices = [(C.lift_x(x), C.neg(C.lift_x(x))) for x in xs]
        for points in itertools.product(*choices):
            total = None
            for P in points:
                total = C.add(total, P)
            if total is None or C.mul(old.R, total) is not None:
                continue
            if total in short or C.neg(total) in short:
                continue
            candidates += 1
            if selected is None:
                selected = (points, total)
    assert selected == (POINTS, TARGET)
    assert candidates == 120
    assert C.on_curve(TARGET) and C.mul(old.R, TARGET) is None
    projections = [C.mul(4, P) for P in POINTS]
    assert all(Q is not None for Q in projections)
    assert len({min(Q, C.neg(Q)) for Q in projections}) == 4
    direct = old.direct_query(C, TARGET)
    rows = direct["rows"]
    assert len(rows) == 24
    assert {tuple(sorted(r["x"])) for r in rows} == {(3,5,6,8)}
    for r in rows:
        total = None
        for P in map(tuple, r["points"]):
            total = C.add(total, P)
        assert total in (TARGET, C.neg(TARGET))
    c, leaves, witness, flag_id = build(19, 524327, 4, old.BASE, TARGET[0])
    pair = C.add(POINTS[0], POINTS[1])
    assert pair is not None
    xs = tuple(P[0] for P in POINTS)
    assert predicate(F, set(old.BASE), xs, pair[0], 0, TARGET[0])
    assert eval_circuit(c, leaves, witness, flag_id, xs, pair[0], 0)
    rng = random.Random(20261128)
    for _ in range(64):
        trial = tuple(rng.choice(old.BASE) for _ in range(4))
        u, flag = rng.randrange(1<<19), rng.randrange(2)
        assert predicate(F, set(old.BASE), trial, u, flag, TARGET[0]) == \
            eval_circuit(c, leaves, witness, flag_id, trial, u, flag)
    result = {"schema": "s5-primitive4-control/v1", "target": TARGET,
              "points": POINTS, "candidate_count": candidates,
              "shorter_sum_count": len(short), "row_count": len(rows),
              "rows": [r["x"] for r in rows], "row_sha256": direct["row_sha256"],
              "projections": projections, "input_sha256": hashlib.sha256(c.dimacs().encode()).hexdigest(),
              "input_bytes": len(c.dimacs().encode()), "input_vars": c.nvars,
              "input_clauses": len(c.clauses), "semantic_assignments": 65,
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (HERE / "checks.json").write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    print("primitive", TARGET, "rows", len(rows), "candidates", candidates)


if __name__ == "__main__":
    main()
