#!/usr/bin/env python3
"""Exact all-subgroup row counts on the four frozen Koblitz bases.

Run with ``sage -python experiments/tau-horner-yield-20261128/count.py --write``.
"""

import argparse
import hashlib
import itertools
import json
from math import isqrt
from pathlib import Path

from sage.all import EllipticCurve, GF, PolynomialRing
from sage.version import version as sage_version


HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "results.json"
CELLS = (
    (17, 2, 8, (17, 3, 0), 1, 65587, 2),
    (17, 3, 6, (17, 3, 0), 1, 65587, 2),
    (19, 2, 9, (19, 5, 2, 1, 0), 0, 130873, 4),
    (19, 3, 6, (19, 5, 2, 1, 0), 0, 130873, 4),
)


def log_bsgs(point, generator, order, baby, giant, step):
    candidate = point
    for i in range((order + step - 1) // step + 1):
        j = baby.get(candidate)
        if j is not None:
            answer = (i * step + j) % order
            assert answer * generator == point
            return answer
        candidate += giant
    raise AssertionError("point log not found")


def make_curve(n, terms, a2):
    ring = PolynomialRing(GF(2), "t")
    t = ring.gen()
    field = GF(2**n, name="a", modulus=sum(t**i for i in terms))
    curve = EllipticCurve(field, [field(1), field(a2), field(0), field(0), field(1)])
    return field, curve


def vector(items, tuple_ids, weights, q):
    coefficients = {}
    for j, item_id in enumerate(tuple_ids):
        item = items[item_id]
        if not item["active"]:
            continue
        column = item["column"]
        coefficients[column] = (coefficients.get(column, 0)
                                + item["sign"] * weights[j]) % q
    return tuple(sorted((column, coefficient) for column, coefficient
                        in coefficients.items() if coefficient))


def count_cell(n, m, ell, terms, a2, q, h):
    field, curve = make_curve(n, terms, a2)
    order = h * q
    assert curve.cardinality() == order and q in (65587, 130873)
    generator = curve.gens()[0]
    assert generator.order() == order
    step = isqrt(order) + 1
    baby = {}
    point = curve(0)
    for j in range(step):
        baby.setdefault(point, j)
        point += generator
    giant = -(step * generator)

    def tau(point):
        if point.is_zero():
            return point
        return curve([point[0] ** 2, point[1] ** 2])

    multiplier = log_bsgs(tau(generator), generator, order,
                          baby, giant, step)
    assert pow(multiplier, n, order) == 1
    assert (multiplier % q) != 1
    quotient_generator = q * generator
    quotient = {j * quotient_generator: j for j in range(h)}
    assert len(quotient) == h

    powers = [field.gen() ** i for i in range(ell)]
    items = []
    base_x_count = 0
    for x_int in range(1 << ell):
        x = sum((powers[i] for i in range(ell) if x_int & (1 << i)), field(0))
        lifts = curve.lift_x(x, all=True)
        if not lifts:
            continue
        base_x_count += 1
        canonical = lifts[0]
        log_canonical = log_bsgs(canonical, generator, order,
                                 baby, giant, step)
        active = not (h * canonical).is_zero()
        for lift in lifts:
            sign = 1 if lift == canonical else -1
            log_value = (sign * log_canonical) % order
            assert log_value * generator == lift
            assert tau(lift) == (multiplier * log_value % order) * generator
            items.append({"column": x_int, "sign": sign,
                          "log": log_value, "coset": quotient[q * lift],
                          "active": active})

    plain_weights = (1,) * m
    horner_weights = tuple(pow(multiplier % q, m - 1 - j, q)
                           for j in range(m))
    horner_group_weights = tuple(pow(multiplier, m - 1 - j, order)
                                 for j in range(m))
    plain_rows = {}
    horner_rows = {}
    plain_subgroup_tuples = 0
    horner_subgroup_tuples = 0
    for tuple_ids in itertools.product(range(len(items)), repeat=m):
        plain_log = sum(items[j]["log"] for j in tuple_ids) % order
        horner_log = sum(w * items[j]["log"] for w, j in
                         zip(horner_group_weights, tuple_ids)) % order
        plain_coset = sum(items[j]["coset"] for j in tuple_ids) % h
        horner_coset = sum(w * items[j]["coset"] for w, j in
                            zip(horner_group_weights, tuple_ids)) % h
        assert plain_log % h == plain_coset
        assert horner_log % h == horner_coset
        if plain_coset == 0:
            plain_subgroup_tuples += 1
            key = vector(items, tuple_ids, plain_weights, q)
            old = plain_rows.setdefault(key, plain_log)
            assert old == plain_log
        if horner_coset == 0:
            horner_subgroup_tuples += 1
            key = vector(items, tuple_ids, horner_weights, q)
            old = horner_rows.setdefault(key, horner_log)
            assert old == horner_log

    unordered_plain_rows = set()
    for tuple_ids in itertools.combinations_with_replacement(range(len(items)), m):
        target_log = sum(items[j]["log"] for j in tuple_ids) % order
        if target_log % h == 0:
            unordered_plain_rows.add(vector(items, tuple_ids, plain_weights, q))
    assert unordered_plain_rows == set(plain_rows)
    assert plain_subgroup_tuples == horner_subgroup_tuples

    return {
        "n": n, "m": m, "ell": ell, "q": q, "cofactor": h,
        "modulus_exponents": terms, "a2": a2, "b6": 1,
        "frobenius_multiplier_mod_full_order": multiplier,
        "base_x_count": base_x_count, "signed_base_points": len(items),
        "ordered_tuples": len(items) ** m,
        "subgroup_tuples_each_arm": plain_subgroup_tuples,
        "plain_distinct_rows": len(plain_rows),
        "horner_distinct_rows": len(horner_rows),
        "plain_nonzero_rows": len(plain_rows) - int(() in plain_rows),
        "horner_nonzero_rows": len(horner_rows) - int(() in horner_rows),
        "ratio_horner_over_plain": len(horner_rows) / len(plain_rows),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    assert args.write != args.check
    results = [count_cell(*cell) for cell in CELLS]
    document = {
        "scope": "all order-q subgroup targets, not the frozen 200-target sample",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "sage_version": sage_version,
        "cells": results,
    }
    encoded = (json.dumps(document, indent=2, sort_keys=True) + "\n").encode()
    if args.write:
        OUTPUT.write_bytes(encoded)
    else:
        assert OUTPUT.read_bytes() == encoded
    for cell in results:
        print(f"n={cell['n']} m={cell['m']} ell={cell['ell']} "
              f"plain={cell['plain_distinct_rows']} "
              f"horner={cell['horner_distinct_rows']} "
              f"ratio={cell['ratio_horner_over_plain']:.6f}")


if __name__ == "__main__":
    main()
