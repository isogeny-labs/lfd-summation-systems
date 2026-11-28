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


def binary_mul(a: int, b: int, modulus: int) -> int:
    """Independent schoolbook GF(2^n) multiplication for the frozen witnesses."""
    product_value = 0
    while b:
        if b & 1:
            product_value ^= a
        a <<= 1
        b >>= 1
    degree = modulus.bit_length() - 1
    while product_value.bit_length() > degree:
        product_value ^= modulus << (product_value.bit_length() - degree - 1)
    return product_value


def check_frozen_koblitz_witnesses() -> None:
    # EXP-FROB-5e15ed specification.yaml, SHA-256
    # 8e0f393a29c8dc7354e0c0afb08872e4cc388311bc405757a8f660ae3f1916bf.
    # Each (x,y) lies in the frozen point base; its Frobenius image leaves it.
    cells = (
        (17, 8, (1 << 17) | (1 << 3) | 1, 1, 1, 17, 124076),
        (17, 6, (1 << 17) | (1 << 3) | 1, 1, 1, 8, 42505),
        (19, 9, (1 << 19) | (1 << 5) | (1 << 2) | (1 << 1) | 1,
         0, 1, 32, 76219),
        (19, 6, (1 << 19) | (1 << 5) | (1 << 2) | (1 << 1) | 1,
         0, 1, 8, 441754),
    )
    for n, ell, modulus, a2, b6, x, y in cells:
        mul = lambda u, v: binary_mul(u, v, modulus)
        on_curve = lambda u, v: (mul(v, v) ^ mul(u, v)) == (
            mul(mul(u, u), u) ^ mul(a2, mul(u, u)) ^ b6
        )
        square_x, square_y = mul(x, x), mul(y, y)
        assert x < (1 << ell) and y < (1 << n)
        assert on_curve(x, y) and on_curve(square_x, square_y)
        assert square_x >= (1 << ell)
        print(f"frozen Koblitz n={n} ell={ell}: x={x}, tau(x)={square_x} leaves base")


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
    check_frozen_koblitz_witnesses()


if __name__ == "__main__":
    main()
