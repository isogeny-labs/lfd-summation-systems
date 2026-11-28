#!/usr/bin/env python3
"""Exact signed S5 relation-class and subgroup-rank audit."""
from __future__ import annotations

from collections import defaultdict
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OLD = ROOT / "experiments/s5-n19-cold-gate-20261128/run.py"
assert hashlib.sha256(OLD.read_bytes()).hexdigest() == "3f5a2a8709f9a84fad145f0d9ce56e2c40be0dc0842d21ad698565144454306f"
assert hashlib.sha256((ROOT / "csd/ic_dreg.py").read_bytes()).hexdigest() == "0e5a650d3717ac029e3cbbc10c8e7f1525c11f46461d651187ce40d89c25afe1"
spec = importlib.util.spec_from_file_location("_s5_frozen_direct", OLD)
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
C, _ = old.setup()
from csd.ic_dreg import s3_binary_value  # noqa: E402
R = old.R
assert all(R % d for d in range(2, int(R**0.5)+1))
BASE = old.BASE
TARGETS = {"prior_positive": old.TARGETS["positive"],
           "prior_negative": old.TARGETS["negative"],
           "base_pair": (304832, 456097), "identity": None}
for name, target in TARGETS.items():
    if target is not None:
        assert C.on_curve(target) and C.mul(R, target) is None


def rank(rows, prime):
    pivots = {}
    for row in rows:
        v = [x % prime for x in row]
        for col, pivot in sorted(pivots.items()):
            if v[col]:
                factor = v[col]
                v = [(a-factor*b) % prime for a, b in zip(v, pivot)]
        for col, x in enumerate(v):
            if x:
                inv = pow(x, -1, prime)
                pivots[col] = [(a*inv) % prime for a in v]
                break
    return len(pivots)


def main():
    signed = [P for x in BASE for P in (C.lift_x(x), C.neg(C.lift_x(x)))]
    first_pair_target = next(
        T for P, Q in itertools.product(signed, repeat=2)
        if (T := C.add(P, Q)) is not None and C.mul(R, T) is None)
    assert first_pair_target == TARGETS["base_pair"]
    assert all(C.mul(4*R, P) is None for P in signed)
    table = defaultdict(list)
    for P, Q in itertools.product(signed, repeat=2):
        table[C.add(P, Q)].append((P, Q))
    projections = {}
    columns = []
    for x in BASE:
        Q = C.mul(4, C.lift_x(x))
        if Q is None:
            projections[x] = None
            continue
        canonical = min(Q, C.neg(Q))
        if canonical not in columns:
            columns.append(canonical)
        projections[x] = {"point": Q, "canonical": canonical,
                          "column": columns.index(canonical)}
    assert len(columns) == 7 and projections[1] is None
    assert all(C.mul(R, Q) is None for Q in columns)

    def row_of(points, sign, target):
        vector = [0]*len(columns)
        for P in points:
            Q = C.mul(4, P)
            if Q is None:
                continue
            canonical = min(Q, C.neg(Q))
            vector[columns.index(canonical)] += 1 if Q == canonical else -1
        if target is not None and sign == -1:
            vector = [-v for v in vector]
        return tuple(v % R for v in vector) + ((-1 if target is not None else 0) % R,)

    output = {"schema": "s5-infinity-rank-audit/v1", "curve": {"n": 19,
              "modulus": 524327, "a": 0, "b": 1, "r": R, "cofactor": 4},
              "base": BASE, "projections": projections,
              "column_points": columns, "strata": {}}
    prior = [json.loads(line) for line in (ROOT / "experiments/s5-n19-cold-gate-20261128/runs.jsonl").read_text().splitlines()]
    for name, target in TARGETS.items():
        direct = old.direct_query(C, target)
        old_xs = {tuple(row["x"]) for row in direct["rows"]}
        if name.startswith("prior_"):
            old_name = name.split("_",1)[1]
            records = [r for r in prior if r["target"] == old_name and r["arm"] == "direct"]
            assert len(records) == 3
            assert all(r["row_sha256"] == direct["row_sha256"] and r["row_count"] == len(old_xs) for r in records)

        target_orientations = [(target, 1)]
        if target is not None:
            target_orientations.append((C.neg(target), -1))
        signed4 = {}
        for Rt, sign in target_orientations:
            for S, left_pairs in table.items():
                T = C.add(Rt, C.neg(S))
                for left, right in itertools.product(left_pairs, table.get(T, ())):
                    points = (*left, *right)
                    assert C.add(C.add(points[0], points[1]), C.add(points[2], points[3])) == Rt
                    if target is not None and C.add(points[0], points[1]) is None:
                        assert points[0][0] == points[1][0]
                        assert s3_binary_value(C.F, 1, points[2][0], points[3][0], target[0]) == 0
                    signed4[points] = sign
        xs = {tuple(P[0] for P in points) for points in signed4}
        assert xs == old_xs
        signed2 = {}
        for Rt, sign in target_orientations:
            for pair in table.get(Rt, ()):
                assert C.add(*pair) == Rt
                signed2[pair] = sign
        raw_classes = {tuple(sorted(points)) for points in signed4}
        normalized_classes = {
            tuple(sorted(points if target is None or sign == 1
                         else tuple(C.neg(P) for P in points)))
            for points, sign in signed4.items()}
        inverse = lambda pts: any(C.add(pts[i], pts[j]) is None
                                  for i, j in itertools.combinations(range(len(pts)), 2))
        m4_rows = {row_of(points, sign, target) for points, sign in signed4.items()}
        m2_rows = {row_of(pair, sign, target) for pair, sign in signed2.items()}
        o_rows = {row_of(points, sign, target) for points, sign in signed4.items()
                  if C.add(points[0], points[1]) is None}
        assert o_rows <= m2_rows
        m2_rank, m4_rank = rank(m2_rows, R), rank(m4_rows, R)
        combined_rank = rank(m2_rows | m4_rows, R)
        assert rank(m2_rows | o_rows, R) == m2_rank
        for vector in m2_rows | m4_rows:
            total = None
            for coeff, Q in zip(vector[:-1], columns):
                total = C.add(total, C.mul(coeff, Q))
            if target is not None:
                total = C.add(total, C.mul(vector[-1], C.mul(4, target)))
            assert total is None
        result = {
            "target": target, "direct_row_sha256": direct["row_sha256"],
            "ordered_abscissa_rows": len(xs), "ordered_signed_rows": len(signed4),
            "abscissa_multisets": len({tuple(sorted(x)) for x in xs}),
            "raw_signed_multisets": len(raw_classes),
            "normalized_signed_multisets": len(normalized_classes),
            "signed_multisets_with_inverse_pair": sum(inverse(pts) for pts in raw_classes),
            "signed_multisets_without_inverse_pair": sum(not inverse(pts) for pts in raw_classes),
            "fixed_pairing_o_ordered_signed_rows": sum(
                C.add(points[0], points[1]) is None for points in signed4),
            "fixed_pairing_o_abscissa_rows": len({tuple(P[0] for P in points)
                for points in signed4 if C.add(points[0], points[1]) is None}),
            "m2_ordered_signed_rows": len(signed2),
            "m2_unique_vectors": len(m2_rows), "m4_unique_vectors": len(m4_rows),
            "o_unique_vectors": len(o_rows),
            "m2_rank": m2_rank, "m4_rank": m4_rank,
            "combined_rank": combined_rank,
            "m4_incremental_rank_over_m2": combined_rank-m2_rank,
            "m2_vectors": sorted(m2_rows), "m4_vectors": sorted(m4_rows),
            "o_vectors": sorted(o_rows),
            "raw_signed_classes": [list(pts) for pts in sorted(raw_classes)],
            "noncancelling_classes": [list(pts) for pts in sorted(raw_classes) if not inverse(pts)],
        }
        output["strata"][name] = result
        print(name, len(xs), len(raw_classes), m2_rank, m4_rank, combined_rank-m2_rank)
    output["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (HERE / "results.json").write_text(json.dumps(output, indent=2, sort_keys=True)+"\n")


if __name__ == "__main__":
    main()
