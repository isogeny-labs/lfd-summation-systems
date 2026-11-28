#!/usr/bin/env python3
"""Exact linearized invariant-coordinate query versus a point-complement hash."""
from __future__ import annotations

from collections import defaultdict
import hashlib
import json
import math
from pathlib import Path
import platform
import statistics
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from csd.ic_dreg import _f2_solve  # noqa: E402
sys.path.insert(0, str(ROOT / "experiments/torsion-symm-screen-20261125"))
import binary_edwards_yield  # noqa: E402

HERE = Path(__file__).resolve().parent
SOURCE = ROOT / "experiments/torsion-symm-screen-20261125/binary-edwards-yield.json"
E = binary_edwards_yield.Edwards
O = binary_edwards_yield.O
T4 = binary_edwards_yield.T4


def row(i, si, j, sj, k, r, b):
    v = [0] * (b + 1)
    v[i] = (v[i] + (1 if si == 0 else -1)) % r
    v[j] = (v[j] + (1 if sj == 0 else -1)) % r
    v[-1] = (-k) % r
    return tuple(v)


def roots(F, z, s, n):
    images = [F.sq(1 << i) ^ F.mul(z, 1 << i) for i in range(n)]
    answer = _f2_solve(images, s, n)
    if answer is None:
        return ()
    particular, kernel = answer
    if len(kernel) > 1:
        raise AssertionError("quadratic has too many roots")
    return (particular,) if not kernel else (particular, particular ^ kernel[0])


def cold_bsgs(curve, generator, target, r):
    m = math.isqrt(r) + 1
    babies = {}
    P = O
    for j in range(m):
        babies.setdefault(P, j)
        P = curve.add(P, generator)
    step = curve.neg(curve.scalar(m, generator))
    P = target
    for i in range(m + 1):
        if P in babies:
            return (i * m + babies[P]) % r
        P = curve.add(P, step)
    raise AssertionError("BSGS missed a subgroup target")


def cell(source):
    n, r = source["n"], source["r"]
    curve = E(n)
    F = curve.F
    columns = [tuple(c["point"]) for c in source["columns"]]
    b = len(columns)
    setup0 = time.perf_counter()
    signed = [(P, curve.neg(P)) for P in columns]
    signed_index = defaultdict(list)
    for i in range(b):
        for si in (0, 1):
            signed_index[signed[i][si]].append((i, si))
    torsion = [curve.scalar(j, T4) for j in range(4)]
    complements = [(i, si, z, curve.neg(curve.add(signed[i][si], Z)))
                   for i in range(b) for si in (0, 1)
                   for z, Z in enumerate(torsion)]
    direct_setup_s = time.perf_counter() - setup0

    setup0 = time.perf_counter()
    t_to_columns = defaultdict(set)
    for i, c in enumerate(source["columns"]):
        for t in c["t_pair"]:
            t_to_columns[t].add(i)
    T = sorted(t_to_columns)
    sums = sorted({a ^ b for a in T for b in T})
    psi_inverse = defaultdict(set)
    for t in T:
        psi_inverse[F.sq(t) ^ t].add(t)
    linear_setup_s = time.perf_counter() - setup0
    if len(sums) != len({a ^ b for a in T for b in T}):
        raise AssertionError("invalid sum set")

    results = []
    generator = tuple(source["generator"])
    bsgs_total_s = 0.0
    for k in range(1, r):
        R = curve.scalar(k, generator)
        tr = R[0] ^ R[1]
        started = time.perf_counter()
        found_k = cold_bsgs(curve, generator, R, r)
        bsgs_total_s += time.perf_counter() - started
        if found_k != k:
            raise AssertionError(f"n={n} target={k}: BSGS scalar mismatch")
        started = time.perf_counter()
        direct = set()
        for i, si, z, inverse_offset in complements:
            Q = curve.add(R, inverse_offset)
            for j, sj in signed_index.get(Q, ()):
                if i <= j:
                    direct.add(row(i, si, j, sj, k, r, b))
        direct_s = time.perf_counter() - started

        started = time.perf_counter()
        candidate_pairs = set()
        quadratic_calls = 0
        quadratic_roots = 0
        if tr in (0, 1):
            # Here psi(tr)=0 and f3=e²+tr², so e=tr and s is free.
            admissible = (tr,) if tr in sums else ()
        else:
            admissible = sums
        for e in admissible:
            if tr in (0, 1):
                u_roots = {F.sq(t) ^ t for t in T}
            else:
                a = F.sq(tr) ^ tr
                s = F.mul(F.sq(e) ^ F.sq(tr), F.inv(a))
                zeta = F.sq(e) ^ e
                quadratic_calls += 1
                u_roots = roots(F, zeta, s, n)
            quadratic_roots += len(u_roots)
            for u in u_roots:
                for t1 in psi_inverse.get(u, ()):
                    t2 = e ^ t1
                    for i in t_to_columns[t1]:
                        for j in t_to_columns.get(t2, ()):
                            candidate_pairs.add(tuple(sorted((i, j))))
        linear = set()
        checks = 0
        for i, j in sorted(candidate_pairs):
            for si in (0, 1):
                for sj in (0, 1):
                    S = curve.add(signed[i][si], signed[j][sj])
                    for z, Z in enumerate(torsion):
                        checks += 1
                        if curve.add(S, Z) == R:
                            linear.add(row(i, si, j, sj, k, r, b))
        linear_s = time.perf_counter() - started
        if linear != direct:
            raise AssertionError(f"n={n} target={k}: root/direct rows differ")
        if k <= len(source["per_target"]):
            expected = source["per_target"][k-1]["baseline_rows"]
            if len(direct) != expected:
                raise AssertionError(f"n={n} target={k}: saved row count differs")
        results.append({"target_scalar": k, "target_t": tr,
                        "rows": len(direct), "candidate_pairs": len(candidate_pairs),
                        "quadratic_calls": quadratic_calls,
                        "quadratic_roots": quadratic_roots,
                        "direct_query_adds": len(complements),
                        "point_checks": checks,
                        "direct_s": direct_s, "linear_s": linear_s})
    return {"n": n, "r": r, "columns": b, "t_size": len(T),
            "t_sum_size": len(sums), "direct_setup_s": direct_setup_s,
            "linear_setup_s": linear_setup_s, "bsgs_total_s": bsgs_total_s,
            "targets": results,
            "totals": {key: sum(v[key] for v in results) for key in
                       ("rows", "direct_query_adds", "quadratic_calls", "quadratic_roots",
                        "point_checks", "direct_s", "linear_s")}}


def main():
    raw = SOURCE.read_bytes()
    data = json.loads(raw)
    result = {"schema": "binary-edwards-linearized-query/v1",
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "input_sha256": hashlib.sha256(raw).hexdigest(),
              "python": sys.version, "platform": platform.platform(),
              "benchmark_repeats": 20, "cells": []}
    for source in data["cells"]:
        runs = [cell(source) for _ in range(result["benchmark_repeats"])]
        if any((x["totals"]["rows"], x["totals"]["quadratic_calls"],
                 x["totals"]["point_checks"]) !=
                (runs[0]["totals"]["rows"], runs[0]["totals"]["quadratic_calls"],
                 runs[0]["totals"]["point_checks"]) for x in runs):
            raise AssertionError("replay count drift")
        first = runs[0]
        first["repeat_seconds"] = {
            arm: [x[metric] if metric in x else x["totals"][metric]
                  for x in runs]
            for arm, metric in (("direct_setup", "direct_setup_s"),
                                ("linear_setup", "linear_setup_s"),
                                ("direct_query", "direct_s"),
                                ("linear_query", "linear_s"),
                                ("cold_bsgs", "bsgs_total_s"))}
        first["median_seconds"] = {arm: statistics.median(values)
                                    for arm, values in first["repeat_seconds"].items()}
        first["median_cold_seconds"] = {
            arm: statistics.median(a+b for a, b in zip(
                first["repeat_seconds"][arm+"_setup"],
                first["repeat_seconds"][arm+"_query"]))
            for arm in ("direct", "linear")}
        result["cells"].append(first)
    path = HERE / "results.json"
    path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    for c in result["cells"]:
        print(c["n"], c["columns"], c["t_sum_size"],
              c["totals"]["rows"], {k: round(v, 5)
                                     for k, v in c["median_seconds"].items()})


if __name__ == "__main__":
    main()
