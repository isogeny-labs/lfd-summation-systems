#!/usr/bin/env python3
"""Exact signed-point Hamming-base pair and triple census on Koblitz curves."""

import argparse
from collections import Counter
from itertools import combinations
import json
import math
from pathlib import Path
import random
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from csd.gf2_ghs import GF2n  # noqa: E402
from csd.ic_dreg import BinaryCurve, f2_irreducible  # noqa: E402

HERE = Path(__file__).resolve().parent


def rank_f2(vectors):
    pivots = {}
    for value in vectors:
        x = value
        while x:
            bit = x.bit_length() - 1
            if bit not in pivots:
                pivots[bit] = x
                break
            x ^= pivots[bit]
    return len(pivots)


def field_and_basis(n):
    for extra in range(1, 1 << (n-1)):
        modulus = (1 << n) | (extra << 1) | 1
        if f2_irreducible(modulus):
            break
    else:
        raise AssertionError("irreducible modulus not found")
    field = GF2n(n, modulus)
    for alpha in range(2, 1 << n):
        conjugates = [alpha]
        for _ in range(n-1):
            conjugates.append(field.sq(conjugates[-1]))
        if rank_f2(conjugates) == n:
            break
    else:
        raise AssertionError("normal element not found")
    assert field.sq(conjugates[-1]) == alpha
    return field, modulus, alpha, conjugates


def base_points(n, curve, conjugates):
    xs = {0}
    for weight in range(1, 4):
        for indices in combinations(range(n), weight):
            x = 0
            for i in indices:
                x ^= conjugates[i]
            xs.add(x)
    assert len(xs) == sum(math.comb(n, j) for j in range(4))
    points = []
    for x in sorted(xs):
        p = curve.lift_x(x)
        if p is None:
            continue
        assert curve.on_curve(p)
        points.append(p)
        if x:
            q = curve.neg(p)
            assert q != p and curve.on_curve(q)
            points.append(q)
    return sorted(points), len(xs)


def subgroup_order(n):
    previous, current = 2, -1  # Frobenius traces t_0,t_1 for K_0/F_2.
    for _ in range(2, n+1):
        previous, current = current, -current - 2*previous
    order = (1 << n) + 1 - current
    assert order % 4 == 0
    r = {17: 239, 19: 130873}[n]
    assert order % r == 0
    assert all(r % d for d in range(2, math.isqrt(r)+1))
    return order, r, order // r


def point_json(point):
    return None if point is None else list(point)


def census(n):
    t0 = time.perf_counter()
    c0 = time.process_time()
    field, modulus, alpha, conjugates = field_and_basis(n)
    curve = BinaryCurve(field, 0, 1)
    points, abscissas = base_points(n, curve, conjugates)
    order, r, cofactor = subgroup_order(n)
    q = next(curve.mul(cofactor, p) for p in points
             if curve.mul(cofactor, p) is not None)
    assert curve.mul(r, q) is None
    rng = random.Random(20261128+n)
    planted_indices = [[rng.randrange(len(points)) for _ in range(3)]
                       for _ in range(6)]
    targets = []
    for indices in planted_indices:
        target = None
        for i in indices:
            target = curve.add(target, points[i])
        targets.append(("planted", None, indices, target))
    for _ in range(6):
        scalar = rng.randrange(1, r)
        targets.append(("subgroup", scalar, None, curve.mul(scalar, q)))
    setup_wall = time.perf_counter()-t0
    setup_cpu = time.process_time()-c0

    p0, pc0 = time.perf_counter(), time.process_time()
    pair_counts = Counter()
    first_pairs = {}
    for i, p in enumerate(points):
        for j, other in enumerate(points):
            total = curve.add(p, other)
            pair_counts[total] += 1
            first_pairs.setdefault(total, (i, j))
    pair_wall, pair_cpu = time.perf_counter()-p0, time.process_time()-pc0
    assert sum(pair_counts.values()) == len(points)**2
    point_set = set(points)

    records = []
    for kind, scalar, planted, target in targets:
        start, cpu_start = time.perf_counter(), time.process_time()
        pairs = pair_counts[target]
        triples = 0
        witness = None
        for i, p in enumerate(points):
            complement = curve.add(target, curve.neg(p))
            count = pair_counts.get(complement, 0)
            triples += count
            if witness is None and count:
                j, k = first_pairs[complement]
                witness = [i, j, k]
        scan_wall = time.perf_counter()-start
        scan_cpu = time.process_time()-cpu_start
        pair_diagonal = sum(curve.add(p, p) == target for p in points)
        repeated_first_two = 0
        all_equal = 0
        for p in points:
            doubled = curve.add(p, p)
            if curve.add(target, curve.neg(doubled)) in point_set:
                repeated_first_two += 1
            if curve.add(doubled, p) == target:
                all_equal += 1
        assert (pairs+pair_diagonal) % 2 == 0
        assert (triples+3*repeated_first_two+2*all_equal) % 6 == 0
        unique_pairs = (pairs+pair_diagonal)//2
        unique_triples = (triples+3*repeated_first_two+2*all_equal)//6
        if witness is not None:
            total = None
            for i in witness:
                total = curve.add(total, points[i])
            assert total == target
        assert (triples > 0) == (witness is not None)
        records.append({"kind": kind, "target": point_json(target),
                        "scalar": scalar, "planted_indices": planted,
                        "ordered_pairs": pairs, "ordered_triples": triples,
                        "unordered_point_pairs": unique_pairs,
                        "unordered_point_triples": unique_triples,
                        "witness_indices": witness, "scan_wall_seconds": scan_wall,
                        "scan_cpu_seconds": scan_cpu,
                        "cold_wall_seconds": setup_wall+pair_wall+scan_wall,
                        "cold_cpu_seconds": setup_cpu+pair_cpu+scan_cpu})
    return {"n": n, "modulus": modulus, "normal_alpha": alpha,
            "abscissas_before_lift": abscissas, "signed_base_points": len(points),
            "group_order": order, "subgroup_order": r,
            "subgroup_cofactor": cofactor,
            "subgroup_generator": point_json(q),
            "setup_wall_seconds": setup_wall, "setup_cpu_seconds": setup_cpu,
            "pair_table_wall_seconds": pair_wall,
            "pair_table_cpu_seconds": pair_cpu,
            "distinct_pair_sums": len(pair_counts),
            "ordered_pair_attempts": len(points)**2,
            "targets": records}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=HERE / "results.json")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    result = {"schema": "hamming-w3-m3.v1", "cells": [census(17), census(19)]}
    if args.verify:
        previous = json.loads(args.output.read_text())
        for old, new in zip(previous["cells"], result["cells"]):
            for key in ("modulus", "normal_alpha", "abscissas_before_lift",
                        "signed_base_points", "group_order", "subgroup_order",
                        "subgroup_cofactor",
                        "subgroup_generator", "distinct_pair_sums",
                        "ordered_pair_attempts"):
                assert old[key] == new[key], (new["n"], key)
            for before, after in zip(old["targets"], new["targets"]):
                for key in ("kind", "target", "scalar", "planted_indices",
                            "ordered_pairs", "ordered_triples",
                            "unordered_point_pairs", "unordered_point_triples",
                            "witness_indices"):
                    assert before[key] == after[key], (new["n"], key)
        print("verified both cells and all 24 target counts")
    else:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(args.output)


if __name__ == "__main__":
    main()
