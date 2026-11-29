#!/usr/bin/env python3
"""Exact five-sum support on a small Montgomery reduction."""
from __future__ import annotations

import hashlib
import itertools
import json
import random
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
P, A, R, S = 11549, 486662 % 11549, 2851, 15
Point = tuple[int, int] | None


def prime(n: int) -> bool:
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def add(v: Point, w: Point) -> Point:
    if v is None:
        return w
    if w is None:
        return v
    x, y = v
    u, t = w
    if x == u and (y + t) % P == 0:
        return None
    if v == w:
        if y == 0:
            return None
        m = (3*x*x + 2*A*x + 1) * pow(2*y, -1, P) % P
    else:
        m = (t-y) * pow(u-x, -1, P) % P
    x2 = (m*m-A-x-u) % P
    return x2, (m*(x-x2)-y) % P


def scale(v: Point, n: int) -> Point:
    out = None
    while n:
        if n & 1:
            out = add(out, v)
        v = add(v, v)
        n >>= 1
    return out


def mul(v: tuple[int, int], w: tuple[int, int]) -> tuple[int, int]:
    a, b = v
    c, d = w
    return (a*c+2*b*d) % P, (a*d+b*c) % P


def power(v: tuple[int, int], n: int) -> tuple[int, int]:
    out = (1, 0)
    while n:
        if n & 1:
            out = mul(out, v)
        v = mul(v, v)
        n >>= 1
    return out


def rank(rows: set[tuple[int, ...]], width: int) -> int:
    basis: dict[int, list[int]] = {}
    for row in sorted(rows):
        v = list(row[:width])
        for pivot in sorted(basis):
            if v[pivot]:
                factor = v[pivot]
                v = [(x-factor*y) % R for x, y in zip(v, basis[pivot])]
        pivot = next((i for i, x in enumerate(v) if x), None)
        if pivot is not None:
            inv = pow(v[pivot], -1, R)
            basis[pivot] = [(inv*x) % R for x in v]
    return len(basis)


def support(logs: list[int], queries: list[dict]) -> dict:
    signed = logs + [(-v) % R for v in logs]
    multiplicities: dict[int, int] = {}
    by_target: dict[int, list[dict]] = {}
    for q in queries:
        by_target.setdefault(q["target_log"], []).append(q)
    relation_rows: set[tuple[int, ...]] = set()
    for ids in itertools.combinations_with_replacement(range(len(signed)), 5):
        value = sum(signed[i] for i in ids) % R
        multiplicities[value] = multiplicities.get(value, 0) + 1
        if value in by_target:
            coeffs = [0]*len(logs)
            for i in ids:
                coeffs[i % len(logs)] += 1 if i < len(logs) else -1
            for q in by_target[value]:
                row = tuple(coeffs + [-q["b"], q["a"]])
                assert (sum(c*x for c, x in zip(coeffs, logs))
                        - q["b"]*37 - q["a"]) % R == 0
                relation_rows.add(row)
    return {
        "base_logs": logs,
        "multisets": sum(multiplicities.values()),
        "support": len(multiplicities),
        "query_representations": [multiplicities.get(q["target_log"], 0) for q in queries],
        "zero_hit_queries": sum(q["target_log"] not in multiplicities for q in queries),
        "distinct_relation_rows": len(relation_rows),
        "independent_row_rank": rank(relation_rows, len(logs)+1),
        "relation_rows": [list(row) for row in sorted(relation_rows)],
    }


def main() -> None:
    assert prime(P) and P % 8 == 5 and prime(R)
    assert pow(2, (P-1)//2, P) == P-1
    assert (486662*486662-4) % P != 0
    square_roots = {y*y % P: y for y in range(P)}
    curve_order = 1
    for x in range(P):
        rhs = x*(x*x+A*x+1) % P
        curve_order += 1 if rhs == 0 else (2 if rhs in square_roots else 0)
    assert curve_order == 4*R
    generator = None
    for x in range(P):
        rhs = x*(x*x+A*x+1) % P
        if rhs in square_roots:
            candidate = scale((x, square_roots[rhs]), 4)
            if candidate is not None:
                generator = candidate
                break
    assert generator is not None and scale(generator, R) is None
    log_table = {}
    point = None
    for k in range(R):
        assert point not in log_table
        log_table[point] = k
        point = add(point, generator)
    assert point is None and len(log_table) == R

    h, z = (8248, 4949), (10657, 4348)
    assert (h[0]*h[0]-2*h[1]*h[1]) % P == 1
    assert (z[0]*z[0]-2*z[1]*z[1]) % P == 1
    assert power(z, S) == (1, 0)
    assert power(z, S//3) != (1, 0) and power(z, S//5) != (1, 0)
    assert power(h, 2*S) != (1, 0)
    assert z == power(h, (P+1)//S)
    traces = []
    torus = []
    g = h
    for k in range(S):
        u = 2*g[0] % P
        traces.append(u)
        rhs = u*(u*u+A*u+1) % P
        if rhs in square_roots:
            lifted = (u, square_roots[rhs])
            projected = scale(lifted, 4)
            if projected is not None:
                assert scale(projected, R) is None
                torus.append({"exponent": k, "trace": u,
                              "projected_point": projected,
                              "projected_log": log_table[projected]})
        g = mul(g, z)
    assert len(set(traces)) == S and len(torus) == 8
    torus_logs = [row["projected_log"] for row in torus]
    assert len({min(v, R-v) for v in torus_logs}) == 8

    rng = random.Random(20261128)
    q_point = scale(generator, 37)
    queries = []
    for _ in range(16):
        a, b = rng.randrange(R), rng.randrange(R)
        target = add(scale(generator, a), scale(q_point, b))
        assert log_table[target] == (a+37*b) % R
        queries.append({"a": a, "b": b, "target_log": log_table[target]})
    arms = {}
    for size in (5, 8):
        structured = support(torus_logs[:size], queries)
        controls = []
        for _ in range(16):
            classes = rng.sample(range(1, (R+1)//2), size)
            logs = [v if rng.randrange(2) else R-v for v in classes]
            controls.append(support(logs, queries))
        arms[str(size)] = {"torus": structured, "random_controls": controls}
    out = {
        "schema": "curve25519-small-field-torus-yield/v1",
        "protocol_sha256": hashlib.sha256((HERE / "PROTOCOL.md").read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "p": P, "montgomery_a": A, "curve_order": curve_order,
        "prime_subgroup_order": R, "cofactor": 4,
        "generator": generator, "same_target": q_point,
        "torus_order": S, "torus_h": h, "torus_z": z,
        "torus_traces": traces, "torus_columns": torus,
        "seed": 20261128, "queries": queries, "arms": arms,
        "method": "Exact subgroup-log enumeration for diagnostic, not an IC solver",
    }
    (HERE / "yield.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps({size: {"torus_support": arm["torus"]["support"],
                             "control_supports": [c["support"] for c in arm["random_controls"]]}
                      for size, arm in arms.items()}))


if __name__ == "__main__":
    main()
