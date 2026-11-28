#!/usr/bin/env python3
"""Exhaustive finite-group controls for tau-Horner relation equivalence."""

from collections import Counter
from itertools import product


def row_tables(modulus: int, base: tuple[int, ...], multiplier: int, arity: int):
    """Count unordered point rows separately for every target."""
    ordinary = Counter()
    horner = Counter()
    for points in product(base, repeat=arity):
        ordinary[sum(points) % modulus, tuple(sorted(points))] += 1
        transformed = tuple(
            (pow(multiplier, arity - 1 - i, modulus) * point) % modulus
            for i, point in enumerate(points)
        )
        horner[sum(transformed) % modulus, tuple(sorted(transformed))] += 1
    return ordinary, horner


def orbit(modulus: int, multiplier: int, seed: int) -> set[int]:
    values = set()
    value = seed
    while value not in values:
        values.add(value)
        value = (multiplier * value) % modulus
    assert value == seed
    return values


def main() -> None:
    for modulus, base, targets in (
        (31, tuple(sorted({0} | orbit(31, 2, 1))), range(31)),
        (93, tuple(sorted({0} | orbit(93, 2, 1))), range(0, 93, 3)),
    ):
        assert {(2 * point) % modulus for point in base} == set(base)
        for arity in (2, 3, 4):
            ordinary, horner = row_tables(modulus, base, 2, arity)
            assert ordinary == horner
            assert sum(count for (target, _), count in ordinary.items()
                       if target in targets) == sum(
                count for (target, _), count in horner.items()
                if target in targets
            )
            print(f"stable Z/{modulus}Z arity={arity}: exact row tables agree")

    base = (1, 2)
    ordinary, horner = row_tables(31, base, 2, 2)
    ordinary_counts = Counter()
    horner_counts = Counter()
    for (target, _), count in ordinary.items():
        ordinary_counts[target] += count
    for (target, _), count in horner.items():
        horner_counts[target] += count
    assert ordinary_counts[2] != horner_counts[2]
    assert sum(ordinary_counts.values()) == sum(horner_counts.values()) == 4
    print("nonstable Z/31Z: fixed-target counts differ; full-group means agree")


if __name__ == "__main__":
    main()
