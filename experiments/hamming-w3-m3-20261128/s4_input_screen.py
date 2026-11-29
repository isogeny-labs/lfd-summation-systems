#!/usr/bin/env python3
"""Exact split-S3 Boolean input size for the frozen weight-three targets."""

import hashlib
import json
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from csd.ic_dreg import BinaryCurve, _bp_add, _bp_block, _bp_const, _bp_mul, _bp_sq, s3_binary_value  # noqa: E402
from screen import base_points, field_and_basis  # noqa: E402

HERE = Path(__file__).resolve().parent


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def split_system(field, normal_basis, target_x):
    """Two exact S3 links with a finite intermediate abscissa u."""
    n = field.N
    xs = [_bp_block(normal_basis, j*n) for j in range(3)]
    u = _bp_block([1 << j for j in range(n)], 3*n)
    r = _bp_const(target_x)

    def s3(a, b, c):
        ab = _bp_mul(field, a, b)
        ac = _bp_mul(field, a, c)
        bc = _bp_mul(field, b, c)
        pair = _bp_add(_bp_add(ab, ac), bc)
        return _bp_add(_bp_add(_bp_sq(field, pair), _bp_mul(field, ab, c)), _bp_const(1))

    equations = []
    for polynomial in (s3(xs[0], xs[1], u), s3(u, xs[2], r)):
        for bit in range(n):
            eq = [mask for mask, value in polynomial.items() if value >> bit & 1]
            equations.append(eq)
    return equations


def evaluate(poly, assignment):
    return sum((assignment & monomial) == monomial for monomial in poly) & 1


def normal_mask(x, normal_basis):
    pivots = {}
    for j, vector in enumerate(normal_basis):
        value, mask = vector, 1 << j
        while value:
            bit = value.bit_length()-1
            if bit not in pivots:
                pivots[bit] = (value, mask)
                break
            value ^= pivots[bit][0]
            mask ^= pivots[bit][1]
    value, mask = x, 0
    while value:
        bit = value.bit_length()-1
        vector, vmask = pivots[bit]
        value ^= vector
        mask ^= vmask
    return mask


def measure(cell):
    n = cell["n"]
    field, modulus, alpha, normal_basis = field_and_basis(n)
    assert (modulus, alpha) == (cell["modulus"], cell["normal_alpha"])
    curve = BinaryCurve(field, 0, 1)
    points, _ = base_points(n, curve, normal_basis)
    assert len(points) == cell["signed_base_points"]
    records = []
    for target_index, target in enumerate(cell["targets"]):
        R = None if target["target"] is None else tuple(target["target"])
        t0, c0 = time.perf_counter(), time.process_time()
        equations = split_system(field, normal_basis, 0 if R is None else R[0])
        wall, cpu = time.perf_counter()-t0, time.process_time()-c0
        witness = target["witness_indices"]
        finite_witness_checked = False
        infinity_witness = False
        if witness is not None and R is not None:
            p, q, z = (points[i] for i in witness)
            intermediate = curve.add(p, q)
            if intermediate is None:
                infinity_witness = True
            else:
                u = intermediate[0]
                assert s3_binary_value(field, 1, p[0], q[0], u) == 0
                assert s3_binary_value(field, 1, u, z[0], R[0]) == 0
                values = [normal_mask(P[0], normal_basis) for P in (p, q, z)]
                assert all(v.bit_count() <= 3 for v in values)
                assignment = values[0] | (values[1] << n) | (values[2] << (2*n)) | (u << (3*n))
                assert all(evaluate(eq, assignment) == 0 for eq in equations)
                finite_witness_checked = True
        records.append({"target_index": target_index, "kind": target["kind"],
                        "equations": len(equations),
                        "terms": sum(map(len, equations)),
                        "max_input_degree": max((m.bit_count() for eq in equations for m in eq), default=0),
                        "coordinate_variables": 3*n, "intermediate_variables": n,
                        "construction_wall_seconds": wall, "construction_cpu_seconds": cpu,
                        "finite_witness_checked": finite_witness_checked,
                        "infinity_witness": infinity_witness})
    return {"n": n, "targets": records}


def main():
    data = json.loads((HERE / "results.json").read_text())
    output = {"schema": "hamming-w3-s4-split-input.v1",
              "frozen_json_sha256": sha256(HERE / "results.json"),
              "cells": [measure(cell) for cell in data["cells"]]}
    (HERE / "s4_split_input_results.json").write_text(json.dumps(output, indent=2)+"\n")
    for cell in output["cells"]:
        print(cell["n"], len(cell["targets"]),
              max(t["max_input_degree"] for t in cell["targets"]),
              max(t["construction_wall_seconds"] for t in cell["targets"]))


if __name__ == "__main__":
    main()
