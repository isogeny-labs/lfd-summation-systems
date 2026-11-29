#!/usr/bin/env python3
"""Batched signed five-sum join and relation-rank control."""
from __future__ import annotations

import hashlib
import json
import random
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
P, A, B, R = 127, 1, 26, 131
O = None
Point = tuple[int, int] | None
ADDS = 0


def on_curve(q: Point) -> bool:
    return q is None or (q[1]**2 - q[0]**3 - A*q[0] - B) % P == 0


def neg(q: Point) -> Point:
    return None if q is None else (q[0], -q[1] % P)


def add(q: Point, s: Point) -> Point:
    global ADDS
    ADDS += 1
    if q is None:
        return s
    if s is None:
        return q
    x, y = q
    u, v = s
    if x == u and (y + v) % P == 0:
        return None
    if q == s:
        slope = (3*x*x + A) * pow(2*y, -1, P) % P
    else:
        slope = (v-y) * pow(u-x, -1, P) % P
    xx = (slope*slope-x-u) % P
    yy = (slope*(x-xx)-y) % P
    out = xx, yy
    assert on_curve(out)
    return out


def mul(n: int, q: Point) -> Point:
    out = O
    while n:
        if n & 1:
            out = add(out, q)
        q = add(q, q)
        n >>= 1
    return out


def solve(rows: list[tuple[list[int], int]], width: int) -> tuple[int, list[int] | None]:
    mat = [[*coeff, rhs % R] for coeff, rhs in rows]
    pivots = []
    rank = 0
    for col in range(width):
        pivot = next((i for i in range(rank, len(mat)) if mat[i][col] % R), None)
        if pivot is None:
            continue
        mat[rank], mat[pivot] = mat[pivot], mat[rank]
        scale = pow(mat[rank][col], -1, R)
        mat[rank] = [v*scale % R for v in mat[rank]]
        for i in range(len(mat)):
            if i == rank or mat[i][col] == 0:
                continue
            c = mat[i][col]
            mat[i] = [(v-c*w) % R for v, w in zip(mat[i], mat[rank])]
        pivots.append(col)
        rank += 1
        if rank == width:
            break
    if rank < width:
        return rank, None
    answer = [0]*width
    for i, col in enumerate(pivots):
        answer[col] = mat[i][-1]
    assert all(sum(c*x for c, x in zip(coeff, answer)) % R == rhs % R
               for coeff, rhs in rows)
    return rank, answer


def main() -> None:
    generator = (0, 36)
    assert on_curve(generator)
    curve_points = 1 + sum(1 for x in range(P) for y in range(P)
                           if (y*y-x*x*x-A*x-B) % P == 0)
    assert curve_points == R and mul(R, generator) is O
    setup_start = ADDS
    base_scalars = (2, 7, 17, 43)
    base = [mul(s, generator) for s in base_scalars]
    target_scalar = 37
    target = mul(target_scalar, generator)
    rng = random.Random(20261128)
    ab = [(rng.randrange(R), rng.randrange(1, R)) for _ in range(len(base))]
    targets = [add(mul(a, generator), mul(b, target)) for a, b in ab]
    setup_adds = ADDS - setup_start
    signed = [(q, i, sign) for i, p in enumerate(base)
              for sign, q in ((1, p), (-1, neg(p)))]

    start = ADDS
    pairs = [(add(x[0], y[0]), x[1:], y[1:]) for x in signed for y in signed]
    pair_adds = ADDS-start
    start = ADDS
    complements: dict[Point, list[tuple[int, tuple[int, int], tuple[int, int]]]] = defaultdict(list)
    for j, r in enumerate(targets):
        for pair_sum, x, y in pairs:
            complements[add(r, neg(pair_sum))].append((j, x, y))
    complement_adds = ADDS-start
    start = ADDS
    raw_hits = 0
    row_map = {}
    for pair_sum, x, y in pairs:
        for z in signed:
            triple_sum = add(pair_sum, z[0])
            for j, aa, bb in complements.get(triple_sum, ()):
                raw_hits += 1
                terms = (aa, bb, x, y, z[1:])
                coeff = [0]*len(base)
                for i, sign in terms:
                    coeff[i] += sign
                a, b = ab[j]
                coeff.append(-b)
                key = (tuple(v % R for v in coeff), a % R)
                row_map.setdefault(key, (j, terms))
    triple_adds = ADDS-start
    assert triple_adds == len(signed)**3
    verify_start = ADDS
    records = []
    rows = []
    for (coeff, rhs), (j, terms) in sorted(row_map.items()):
        check = O
        for i, sign in terms:
            check = add(check, base[i] if sign == 1 else neg(base[i]))
        assert check == targets[j]
        assert sum(v*x for v, x in zip(coeff, [*base_scalars, target_scalar])) % R == rhs
        rows.append((list(coeff), rhs))
        records.append({"target_index": j, "signed_base_terms": terms,
                        "coefficients": coeff, "rhs": rhs})
    verification_adds = ADDS-verify_start
    rank, solution = solve(rows, len(base)+1)
    assert solution is not None and solution[-1] == target_scalar
    assert mul(solution[-1], generator) == target
    out = {
        "schema": "batched-five-sum/v1",
        "protocol_sha256": hashlib.sha256((HERE / "PROTOCOL.md").read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "field_prime": P, "curve_a": A, "curve_b": B,
        "curve_order": curve_points, "generator": generator,
        "factor_base_size": len(base), "factor_base_points": base,
        "target_point": target, "target_coefficients": ab,
        "pair_entries": len(pairs), "complement_entries": sum(map(len, complements.values())),
        "triple_entries": len(signed)**3,
        "raw_join_hits": raw_hits, "unique_rows": len(rows), "rank": rank,
        "recovered_scalar": solution[-1], "verified": True,
        "point_additions": {"setup": setup_adds, "pair_table": pair_adds,
                            "complement_table": complement_adds,
                            "triple_scan": triple_adds,
                            "row_verification": verification_adds},
        "candidate_lookups": {"batched": len(signed)**3,
                              "separate_targets": len(targets)*len(signed)**3},
        "relations": records,
    }
    (HERE / "batched-five-sum.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": "passed", "raw_hits": raw_hits,
                      "unique_rows": len(rows), "rank": rank,
                      "batched_lookups": len(signed)**3,
                      "separate_lookups": len(targets)*len(signed)**3}))


if __name__ == "__main__":
    main()
