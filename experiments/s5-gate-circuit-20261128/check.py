#!/usr/bin/env python3
"""Independent finite-field and point-law checks of the functional gate CNF."""
from __future__ import annotations

import hashlib
import itertools
import json
from pathlib import Path
import random
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from csd.ic_dreg import BinaryCurve, binary_field, binary_modulus, s3_binary_value  # noqa: E402
from circuit import build  # noqa: E402


def inner(F, x, y, u, t):
    mul, sq = F.mul, F.sq
    xy = mul(x, y)
    g2, g1, g0 = sq(x ^ y), xy, sq(xy) ^ 1
    ut = mul(u, t)
    h2, h1, h0 = sq(u ^ t), ut, sq(ut) ^ 1
    a = mul(g2, h0) ^ mul(g0, h2)
    b = mul(g2, h1) ^ mul(g1, h2)
    d = mul(g1, h0) ^ mul(g0, h1)
    return sq(a) ^ mul(b, d)


def predicate(F, allowed, xs, u, flag, target):
    if not all(x in allowed for x in xs):
        return False
    x1, x2, x3, x4 = xs
    if flag:
        return x1 == x2 and u == 0 and s3_binary_value(F, 1, x3, x4, target) == 0
    return (s3_binary_value(F, 1, x1, x2, u) == 0 and
            inner(F, x3, x4, u, target) == 0)


def eval_circuit(c, leaf_bits, u_bits, flag_id, xs, u, flag):
    values = {}
    for bits, x in zip(leaf_bits, xs):
        values.update({v: bool(x >> i & 1) for i, v in enumerate(bits)})
    values.update({v: bool(u >> i & 1) for i, v in enumerate(u_bits)})
    values[flag_id] = bool(flag)
    return c.evaluate_clauses(values)


def direct(C, xs, target):
    lifts = []
    for x in xs:
        P = C.lift_x(x)
        if P is None:
            return False
        lifts.append((P, C.neg(P)))
    for points in itertools.product(*lifts):
        R = C.add(C.add(points[0], points[1]), C.add(points[2], points[3]))
        if R is not None and R[0] == target:
            return True
    return False


def main():
    rng = random.Random(20261128)
    checks = []
    n, k = 3, 2
    F, C = binary_field(n), BinaryCurve(binary_field(n), 0, 1)
    allowed = {x for x in range(1 << k) if C.lift_x(x) is not None}
    for target in (x for x in range(1 << n) if C.lift_x(x) is not None):
        c, leaves, witness, flag_id = build(n, binary_modulus(n), k, allowed, target)
        assignments = 0
        for xs in itertools.product(range(1 << k), repeat=4):
            for u in range(1 << n):
                for flag in (0, 1):
                    expected = predicate(F, allowed, xs, u, flag, target)
                    actual = eval_circuit(c, leaves, witness, flag_id, xs, u, flag)
                    if actual != expected:
                        raise AssertionError((n, target, xs, u, flag))
                    assignments += 1
            if all(x in allowed for x in xs):
                algebraic = any(predicate(F, allowed, xs, u, flag, target)
                                for u in range(1 << n) for flag in (0, 1))
                if algebraic != direct(C, xs, target):
                    raise AssertionError(("point mismatch", n, target, xs))
        checks.append({"n": n, "target": target, "assignments": assignments,
                       "allowed_tuples": len(allowed)**4,
                       "vars": c.nvars, "clauses": len(c.clauses)})

    n, k = 19, 4
    F, C = binary_field(n), BinaryCurve(binary_field(n), 0, 1)
    allowed = {1, 3, 5, 6, 7, 8, 11, 13}
    for target in (238313, 165165):
        c, leaves, witness, flag_id = build(n, binary_modulus(n), k, allowed, target)
        for _ in range(64):
            xs = tuple(rng.randrange(1 << k) for _ in range(4))
            u = rng.randrange(1 << n)
            flag = rng.randrange(2)
            if eval_circuit(c, leaves, witness, flag_id, xs, u, flag) != predicate(F, allowed, xs, u, flag, target):
                raise AssertionError((n, target, xs, u, flag))
        if target == 238313:
            xs = (1, 3, 6, 8)
            pair = C.add(C.lift_x(xs[0]), C.lift_x(xs[1]))
            assert pair is not None and predicate(F, allowed, xs, pair[0], 0, target)
            assert eval_circuit(c, leaves, witness, flag_id, xs, pair[0], 0)
        checks.append({"n": n, "target": target, "assignments": 64,
                       "vars": c.nvars, "clauses": len(c.clauses)})
    result = {"schema": "s5-gate-semantic-check/v1", "checks": checks,
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (HERE / "checks.json").write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    print([(x["n"], x["target"], x["assignments"]) for x in checks])


if __name__ == "__main__":
    main()
