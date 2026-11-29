#!/usr/bin/env python3
"""Prime-subgroup relation matrices with signed and Frobenius folding."""

from collections import Counter
import hashlib
import json
from pathlib import Path
import sys

import flint
import sympy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from csd.ic_dreg import BinaryCurve  # noqa: E402
from screen import base_points, field_and_basis  # noqa: E402


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def frobenius(field, point):
    return None if point is None else (field.sq(point[0]), field.sq(point[1]))


def projected_labels(curve, points, cofactor, r, tau, fold):
    representatives = []
    raw = []
    for point in points:
        projected = curve.mul(cofactor, point)
        assert curve.mul(r, projected) is None
        if projected is None:
            raw.append((None, 0))
            continue
        candidates = []
        image = projected
        for j in range(curve.F.N if fold else 1):
            candidates.append((image, 1, j))
            candidates.append((curve.neg(image), -1, j))
            image = frobenius(curve.F, image)
        rep, sign, exponent = min(candidates, key=lambda z: (z[0], z[2], z[1]))
        coefficient = sign * pow(tau, -exponent, r) % r
        assert curve.mul(coefficient, rep) == projected
        representatives.append(rep)
        raw.append((rep, coefficient))
    columns = sorted(set(representatives))
    index = {point: i for i, point in enumerate(columns)}
    labels = [(None, 0) if point is None else (index[point], coefficient)
              for point, coefficient in raw]
    return columns, labels


def relation_row(indices, labels, r):
    row = {}
    for i in indices:
        column, coefficient = labels[i]
        if column is None:
            continue
        value = (row.get(column, 0) + coefficient) % r
        if value:
            row[column] = value
        else:
            row.pop(column, None)
    return sorted([column, coefficient] for column, coefficient in row.items())


def matrix_rank(rows, columns, r):
    if not rows or columns == 0:
        return 0
    matrix = flint.nmod_mat(len(rows), columns, r)
    for i, row in enumerate(rows):
        for j, coefficient in row:
            matrix[i, j] = coefficient
    return matrix.rank()


def summarize(rows, targets, columns, r):
    by_target = [[] for _ in targets]
    for target_index, row in rows:
        by_target[target_index].append(row)
    target_results = []
    for index, group in enumerate(by_target):
        target_results.append({
            "target_index": index, "kind": targets[index]["kind"],
            "rows": len(group), "zero_rows": sum(not row for row in group),
            "distinct_coefficient_rows": len({tuple(map(tuple, row)) for row in group}),
            "rank": matrix_rank(group, columns, r),
        })
    strata = {}
    for kind in ("planted", "subgroup"):
        selected = [row for index, row in rows if targets[index]["kind"] == kind]
        strata[kind] = {"rows": len(selected), "rank": matrix_rank(selected, columns, r),
                        "zero_rows": sum(not row for row in selected)}
    return {"columns": columns, "rows": len(rows),
            "zero_rows": sum(not row for _, row in rows),
            "distinct_coefficient_rows": len({tuple(map(tuple, row)) for _, row in rows}),
            "pooled_rank": matrix_rank([row for _, row in rows], columns, r),
            "strata": strata, "targets": target_results}


def one_cell(cell):
    n, r = cell["n"], cell["subgroup_order"]
    cofactor = cell["subgroup_cofactor"]
    field, modulus, alpha, conjugates = field_and_basis(n)
    assert (modulus, alpha) == (cell["modulus"], cell["normal_alpha"])
    curve = BinaryCurve(field, 0, 1)
    points, _ = base_points(n, curve, conjugates)
    assert len(points) == cell["signed_base_points"]
    q = tuple(cell["subgroup_generator"])
    assert curve.mul(r, q) is None
    roots = sympy.sqrt_mod(-7, r, all_roots=True)
    possible = [((int(root)-1) * pow(2, -1, r)) % r for root in roots]
    tau = next(value for value in possible if curve.mul(value, q) == frobenius(field, q))
    assert (tau*tau+tau+2) % r == 0 and pow(tau, n, r) == 1

    signed_cols, signed_labels = projected_labels(curve, points, cofactor, r, tau, False)
    frob_cols, frob_labels = projected_labels(curve, points, cofactor, r, tau, True)
    input_path = HERE / f"full_rows_n{n}.txt"
    rows = []
    target_projection = [curve.mul(cofactor, None if t["target"] is None
                                   else tuple(t["target"])) for t in cell["targets"]]
    counts = Counter()
    for line in input_path.read_text().splitlines():
        target_index, i, j, k = map(int, line.split())
        assert 0 <= i <= j <= k < len(points)
        assert curve.add(curve.add(curve.mul(cofactor, points[i]),
                                   curve.mul(cofactor, points[j])),
                         curve.mul(cofactor, points[k])) == target_projection[target_index]
        counts[target_index] += 1
        indices = (i, j, k)
        rows.append({"target_index": target_index,
                     "signed": relation_row(indices, signed_labels, r),
                     "frobenius": relation_row(indices, frob_labels, r)})
    assert all(counts[t] == row["unordered_point_triples"]
               for t, row in enumerate(cell["targets"]))
    serialized = {"schema": "hamming-w3-projected-rows.v1", "n": n, "r": r,
                  "cofactor": cofactor, "tau": tau,
                  "source_rows_sha256": digest(input_path),
                  "signed_columns": [list(point) for point in signed_cols],
                  "frobenius_columns": [list(point) for point in frob_cols],
                  "rows": rows}
    sparse_path = HERE / f"rank_rows_n{n}.json"
    sparse_path.write_text(json.dumps(serialized, separators=(",", ":")) + "\n")
    summary = {"n": n, "r": r, "cofactor": cofactor, "tau": tau,
               "nonidentity_base_points": sum(column is not None for column, _ in signed_labels),
               "source_rows_sha256": digest(input_path),
               "sparse_rows_sha256": digest(sparse_path)}
    for arm in ("signed", "frobenius"):
        columns = len(signed_cols if arm == "signed" else frob_cols)
        selected = [(row["target_index"], row[arm]) for row in rows]
        summary[arm] = summarize(selected, cell["targets"], columns, r)
    return summary


def main():
    data = json.loads((HERE / "results.json").read_text())
    result = {"schema": "hamming-w3-rank.v1",
              "frozen_json_sha256": digest(HERE / "results.json"),
              "cells": [one_cell(cell) for cell in data["cells"]]}
    (HERE / "rank_results.json").write_text(json.dumps(result, indent=2) + "\n")
    for cell in result["cells"]:
        print(cell["n"], cell["signed"]["columns"], cell["signed"]["pooled_rank"],
              cell["frobenius"]["columns"], cell["frobenius"]["pooled_rank"])


if __name__ == "__main__":
    main()
