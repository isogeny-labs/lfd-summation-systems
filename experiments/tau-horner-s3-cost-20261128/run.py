#!/usr/bin/env python3
"""Matched ordinary/rotated S3 SAT panel. Run with sage -python."""

import argparse
import hashlib
import json
import random
import re
import resource
import subprocess
import tempfile
from math import isqrt
from pathlib import Path
from time import perf_counter, process_time

from sage.version import version as sage_version

from circuit import Circuit

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
COUNT = ROOT / "experiments/tau-horner-yield-20261128/count.py"
import sys
sys.path.insert(0, str(COUNT.parent))
import count as previous  # noqa: E402

OUT = HERE / "results.json"
CELLS = (previous.CELLS[0], previous.CELLS[2])
RANDOM_TARGETS = 32
PLANTED_TARGETS = 8
TIMEOUT_S = 10.0
MODEL_CAP = 32


def element_int(value):
    return sum(int(bit) << i for i, bit in
               enumerate(value.polynomial().list()))


def tau(curve, point):
    return point if point.is_zero() else curve([point[0] ** 2, point[1] ** 2])


def bsgs(point, generator, order):
    step = isqrt(order) + 1
    baby = {}
    cur = generator.curve()(0)
    for j in range(step):
        baby.setdefault(cur, j)
        cur += generator
    giant = -(step * generator)
    return previous.log_bsgs(point, generator, order, baby, giant, step)


def fixture(n, m, ell, terms, a2, q, h):
    t0 = perf_counter()
    field, curve = previous.make_curve(n, terms, a2)
    order = h * q
    assert curve.cardinality() == order
    generator = curve.gens()[0]
    assert generator.order() == order
    subgroup_generator = h * generator
    multiplier = bsgs(tau(curve, generator), generator, order)
    assert pow(multiplier, n, order) == 1
    powers = [field.gen() ** i for i in range(ell)]
    lifts = {}
    point_info = {}
    for x_int in range(1 << ell):
        x = sum((powers[i] for i in range(ell) if x_int >> i & 1), field(0))
        points = curve.lift_x(x, all=True)
        if not points:
            continue
        lifts[x_int] = points
        canonical = points[0]
        active = not (h * canonical).is_zero()
        for point in points:
            point_info[point] = (x_int, 1 if point == canonical else -1, active)
            assert tau(curve, point) == multiplier * point
    return {"n": n, "ell": ell, "q": q, "h": h, "order": order,
            "terms": terms, "a2": a2, "curve": curve, "generator": generator,
            "subgroup_generator": subgroup_generator, "multiplier": multiplier,
            "lifts": lifts, "point_info": point_info,
            "base_setup_wall_s": perf_counter() - t0}


def row_key(data, points, arm):
    q = data["q"]
    weights = (1, 1) if arm == "ordinary" else (data["multiplier"] % q, 1)
    coefficients = {}
    for point, weight in zip(points, weights):
        x_int, sign, active = data["point_info"][point]
        if active:
            coefficients[x_int] = (coefficients.get(x_int, 0) + sign * weight) % q
    return tuple(sorted((x, value) for x, value in coefficients.items() if value))


def relation_rows(data, target, x1, x2, arm):
    rows = set()
    for p1 in data["lifts"][x1]:
        for p2 in data["lifts"][x2]:
            actual = (tau(data["curve"], p1) if arm == "horner" else p1) + p2
            if actual == target:
                assert actual == target
                rows.add(row_key(data, (p1, p2), arm))
    return rows


def direct_index(data, arm):
    points = list(data["point_info"])
    lookup = {}
    for p1 in points:
        x1 = data["point_info"][p1][0]
        left = tau(data["curve"], p1) if arm == "horner" else p1
        for p2 in points:
            x2 = data["point_info"][p2][0]
            if arm == "ordinary" and x1 > x2:
                continue
            result = left + p2
            if not result.is_zero():
                lookup.setdefault(element_int(result[0]), set()).add((x1, x2))
    return lookup


def direct_pair_query(data, target, arm):
    start_wall, start_cpu = perf_counter(), process_time()
    transformed = {}
    for p1 in data["point_info"]:
        key = tau(data["curve"], p1) if arm == "horner" else p1
        transformed[key] = p1
    rows = set()
    for p2 in data["point_info"]:
        p1 = transformed.get(target - p2)
        if p1 is None:
            continue
        if arm == "ordinary" and data["point_info"][p1][0] > data["point_info"][p2][0]:
            continue
        actual = (tau(data["curve"], p1) if arm == "horner" else p1) + p2
        assert actual == target
        rows.add(row_key(data, (p1, p2), arm))
    return {"arm": arm, "rows": len(rows),
            "row_keys": [list(map(list, row)) for row in sorted(rows)],
            "wall_s": perf_counter() - start_wall,
            "cpu_s": process_time() - start_cpu}


def targets(data):
    rng = random.Random(20261128 + data["n"])
    subgroup_generator = data["subgroup_generator"]
    random_panel = [("random", rng.randrange(1, data["q"]))
                    for _ in range(RANDOM_TARGETS)]
    selected = []
    seen = set()
    for x1 in sorted(data["lifts"]):
        for x2 in sorted(data["lifts"]):
            if x1 > x2:
                continue
            result = data["lifts"][x1][0] + data["lifts"][x2][0]
            if result.is_zero() or not (data["q"] * result).is_zero():
                continue
            if result not in seen:
                seen.add(result)
                selected.append(("planted", result))
                if len(selected) == PLANTED_TARGETS:
                    break
        if len(selected) == PLANTED_TARGETS:
            break
    assert len(selected) == PLANTED_TARGETS
    return [(stratum, scalar * subgroup_generator if stratum == "random" else scalar,
             scalar if stratum == "random" else None)
            for stratum, scalar in random_panel + selected]


def parse_model(stdout, input_ids):
    assignment = {}
    for line in stdout.splitlines():
        if line.startswith("v "):
            for token in line.split()[1:]:
                literal = int(token)
                if literal:
                    assignment[abs(literal)] = literal > 0
    assert all(i in assignment for i in input_ids)
    return tuple(assignment[i] for i in input_ids)


def solve_target(data, target, arm, expected_models):
    start_wall, start_cpu = perf_counter(), process_time()
    before = resource.getrusage(resource.RUSAGE_CHILDREN)
    n, ell = data["n"], data["ell"]
    modulus = sum(1 << i for i in data["terms"])
    circuit = Circuit(n, modulus)
    target_x = element_int(target[0])
    input_ids = circuit.build(ell, set(data["lifts"]), target_x, arm)
    initial_vars, initial_clauses = circuit.nvars, len(circuit.clauses)
    models, rows = [], set()
    conflicts = 0
    status = "complete"
    with tempfile.TemporaryDirectory(prefix="tau-s3-") as temp:
        cnf = Path(temp) / "query.cnf"
        while True:
            if len(models) >= MODEL_CAP:
                status = "capped"
                break
            elapsed = perf_counter() - start_wall
            if elapsed >= TIMEOUT_S:
                status = "censored"
                break
            cnf.write_text(circuit.dimacs())
            try:
                run = subprocess.run(["kissat", "-s", "--seed=0", str(cnf)],
                                     capture_output=True, text=True,
                                     timeout=TIMEOUT_S - elapsed)
            except subprocess.TimeoutExpired:
                status = "censored"
                break
            found = re.search(r"^c conflicts:\s+(\d+)", run.stdout, re.MULTILINE)
            if found:
                conflicts += int(found.group(1))
            if run.returncode == 20:
                break
            assert run.returncode == 10, (run.returncode, run.stderr[-300:])
            model = parse_model(run.stdout, input_ids)
            x1 = sum(int(bit) << i for i, bit in enumerate(model[:ell]))
            x2 = sum(int(bit) << i for i, bit in enumerate(model[ell:]))
            assert (x1, x2) not in models
            models.append((x1, x2))
            rows.update(relation_rows(data, target, x1, x2, arm))
            circuit.clause([-input_id if value else input_id
                            for input_id, value in zip(input_ids, model)])
    assert set(models) <= expected_models
    if status == "complete":
        assert set(models) == expected_models, (data["n"], arm, target_x,
                                               len(models), len(expected_models))
    after = resource.getrusage(resource.RUSAGE_CHILDREN)
    wall = perf_counter() - start_wall
    cpu = process_time() - start_cpu + (after.ru_utime - before.ru_utime)
    cpu += after.ru_stime - before.ru_stime
    return {"arm": arm, "target_x": target_x, "status": status,
            "cnf_vars": initial_vars, "cnf_clauses": initial_clauses,
            "models": len(models), "expected_models": len(expected_models),
            "verified_rows": len(rows), "row_keys": [list(map(list, row)) for row in sorted(rows)],
            "conflicts": conflicts, "wall_s": wall, "cpu_s": cpu}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke", action="store_true")
    args = parser.parse_args()
    output = {"protocol_sha256": hashlib.sha256((HERE / "PROTOCOL.md").read_bytes()).hexdigest(),
              "circuit_sha256": hashlib.sha256((HERE / "circuit.py").read_bytes()).hexdigest(),
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "count_helper_sha256": hashlib.sha256(COUNT.read_bytes()).hexdigest(),
              "sage_version": sage_version, "cells": []}
    for cell in CELLS:
        data = fixture(*cell)
        direct_start = perf_counter()
        indexes = {arm: direct_index(data, arm) for arm in ("ordinary", "horner")}
        direct_setup = perf_counter() - direct_start
        panel = targets(data)
        if args.smoke:
            panel = panel[:2]
        records = []
        controls = []
        for index, (stratum, target, scalar) in enumerate(panel):
            assert not target.is_zero() and (data["q"] * target).is_zero()
            target_x = element_int(target[0])
            direct = {arm: direct_pair_query(data, target, arm)
                      for arm in ("ordinary", "horner")}
            bsgs_start_wall, bsgs_start_cpu = perf_counter(), process_time()
            recovered = bsgs(target, data["subgroup_generator"], data["q"])
            assert recovered * data["subgroup_generator"] == target
            controls.append({"target_index": index, "stratum": stratum,
                             "direct": direct, "bsgs": {
                                 "recovered_scalar": recovered,
                                 "wall_s": perf_counter() - bsgs_start_wall,
                                 "cpu_s": process_time() - bsgs_start_cpu}})
            for arm in ("ordinary", "horner"):
                record = solve_target(data, target, arm, indexes[arm].get(target_x, set()))
                if record["status"] == "complete":
                    assert record["row_keys"] == direct[arm]["row_keys"]
                record.update({"target_index": index, "stratum": stratum,
                               "public_target": [target_x, element_int(target[1])],
                               "validation_scalar": scalar})
                records.append(record)
        output["cells"].append({"n": data["n"], "ell": data["ell"],
                                "base_x_count": len(data["lifts"]),
                                "base_setup_wall_s": data["base_setup_wall_s"],
                                "direct_index_setup_wall_s": direct_setup,
                                "records": records, "controls": controls})
        print(f"completed n={data['n']} records={len(records)}", flush=True)
    if not args.smoke:
        OUT.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")
    else:
        print(json.dumps(output, indent=2, sort_keys=True)[:2000])


if __name__ == "__main__":
    main()
