#!/usr/bin/env python3
"""Independent exact controls for the written Newton-factorization review.

This is a bounded algebraic regression panel, not Lean kernel evidence or a
performance experiment. Only Python's standard library is required. The
determinant uses the signed permutation formula, including over composite
residue rings; no division or field conversion occurs.
"""

from functools import lru_cache
from itertools import permutations
import json
from pathlib import Path
import random


def normalize(value, modulus):
    return value if modulus is None else value % modulus


def coefficient(poly, degree):
    return poly[degree] if 0 <= degree < len(poly) else 0


def polyMul(left, right, modulus):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] = normalize(result[i + j] + a * b, modulus)
    return result


def prefix(roots, length, modulus, offset=0):
    result = [normalize(1, modulus)]
    for root in roots[offset:offset + length]:
        result = polyMul(result, [normalize(-root, modulus), normalize(1, modulus)], modulus)
    return result


def matMul(left, right, modulus):
    size = len(left)
    return [[normalize(sum(left[i][k] * right[k][j] for k in range(size)), modulus)
             for j in range(size)] for i in range(size)]


def determinant(matrix, modulus):
    size = len(matrix)
    result = 0
    for permutation in permutations(range(size)):
        inversions = sum(permutation[i] > permutation[j]
                         for i in range(size) for j in range(i + 1, size))
        term = -1 if inversions % 2 else 1
        for row, column in enumerate(permutation):
            term *= matrix[row][column]
        result = normalize(result + term, modulus)
    return normalize(result, modulus)


def paddedMatrix(d, e, f, g, modulus):
    size = d + e
    return [[normalize(
        (coefficient(f, d - (column - row)) if row <= column <= row + d else 0)
        if row < e else
        (coefficient(g, e - (column - (row - e))) if row - e <= column <= row else 0),
        modulus) for column in range(size)] for row in range(size)]


def evaluate(poly, value, modulus):
    result = 0
    for coeff in reversed(poly):
        result = normalize(result * value + coeff, modulus)
    return result


def newtonCoordinates(poly, roots, size, modulus):
    """Independent monic basis elimination; does not use newtonCoeff."""
    assert all(value == 0 for value in poly[size:])
    residual = [coefficient(poly, degree) for degree in range(size)]
    coordinates = [0] * size
    for degree in reversed(range(size)):
        leading = residual[degree]
        coordinates[degree] = leading
        basis = prefix(roots, degree, modulus)
        for k in range(degree + 1):
            residual[k] = normalize(residual[k] - leading * basis[k], modulus)
    assert all(value == 0 for value in residual)
    return coordinates


def matrices(d, e, roots, a, g, modulus):
    size = d + e
    f = [normalize(a * value, modulus) for value in prefix(roots, d, modulus)]
    m = paddedMatrix(d, e, f, g, modulus)
    t = [[coefficient(prefix(roots, size - 1 - i, modulus), size - 1 - c)
          for c in range(size)] for i in range(size)]
    u = [[(coefficient(prefix(roots, e - 1 - i, modulus, offset=d), e - 1 - c)
           if c < e else 0) if i < e else (0 if c < e else t[i][c])
          for c in range(size)] for i in range(size)]

    @lru_cache(maxsize=None)
    def newtonCoeff(k, j, offset):
        if k == 0:
            return normalize(int(offset == 0), modulus)
        if offset == 0:
            return normalize(roots[j] * newtonCoeff(k - 1, j, 0), modulus)
        return normalize(newtonCoeff(k - 1, j + 1, offset - 1) +
                         roots[j] * newtonCoeff(k - 1, j, offset), modulus)

    def weighted(j, offset):
        return normalize(sum(coefficient(g, k) * newtonCoeff(k, j, offset)
                             for k in range(e + 1)), modulus)

    h = [[(a if i == c else 0) if i < e else
          (weighted(size - 1 - i, i - c) if c <= i and i - c <= e else 0)
          for c in range(size)] for i in range(size)]
    h = [[normalize(value, modulus) for value in row] for row in h]

    # Independent coefficient extraction cross-checks the recurrence-backed H.
    for i in range(e, size):
        product = polyMul(g, prefix(roots, size - 1 - i, modulus), modulus)
        coordinates = newtonCoordinates(product, roots, size, modulus)
        assert h[i] == list(reversed(coordinates))
    return m, u, h, t


def run():
    seed = 20261202
    rng = random.Random(seed)
    rings = [None, 1, 2, 3, 4, 5, 6, 8, 9, 12]
    counts = {}
    total = 0
    for modulus in rings:
        name = "Z" if modulus is None else f"Z/{modulus}Z"
        counts[name] = 0
        for d in range(4):
            for e in range(4):
                size = d + e
                for sample in range(12):
                    roots = [normalize(rng.randrange(-3, 4), modulus) for _ in range(size + 4)]
                    a = normalize(rng.randrange(-3, 4), modulus)
                    g = [normalize(rng.randrange(-3, 4), modulus) for _ in range(e + 1)]
                    if sample == 0:
                        a = 0
                    elif sample == 1:
                        g = [0] * (e + 1)
                    elif sample == 2:
                        roots = [normalize(2, modulus)] * (size + 4)
                    elif sample == 3:
                        g = [normalize(3, modulus)] + [0] * e
                    m, u, h, t = matrices(d, e, roots, a, g, modulus)
                    assert matMul(u, m, modulus) == matMul(h, t, modulus)
                    expected = normalize(a ** e, modulus)
                    for root in roots[:d]:
                        expected = normalize(expected * evaluate(g, root, modulus), modulus)
                    assert determinant(m, modulus) == expected
                    assert determinant(h, modulus) == expected
                    assert determinant(u, modulus) == normalize(1, modulus)
                    assert determinant(t, modulus) == normalize(1, modulus)
                    # Explicit bijections used in the written proof.
                    assert sorted(e - 1 - k for k in range(e)) == list(range(e))
                    assert sorted(size - 1 - k for k in range(e, size)) == list(range(d))
                    for i in range(e, size):
                        guarded = [k for k in range(size) if k <= i and i - k <= e]
                        assert sorted(i - k for k in guarded) == list(range(e + 1))
                        assert all(size - 1 - (i - j) == size - 1 - i + j
                                   for j in range(e + 1))
                    counts[name] += 1
                    total += 1

    m, u, h, t = matrices(1, 2, [2, 3, 3, 3, 3, 3, 3], 1, [1, 0, 0], None)
    oldU = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    oldEntry = matMul(oldU, m, None)[0][1]
    correctEntry = matMul(h, t, None)[0][1]
    assert (oldEntry, correctEntry) == (-2, -5)
    assert matMul(oldU, m, None) != matMul(h, t, None)
    badShift = [[1, -2, 0], [0, 1, 0], [0, 0, 1]]
    assert matMul(badShift, m, None) != matMul(h, t, None)

    m2, u2, h2, t2 = matrices(2, 1, [2, 3, 5, 7, 11, 13, 17], 1, [7, -1], None)
    transpose = [list(row) for row in zip(*h2)]
    assert matMul(u2, m2, None) != matMul(transpose, t2, None)
    m3, _, _, _ = matrices(1, 1, [2, 3, 3, 3, 3, 3], 1, [-3, 1], None)
    assert determinant(m3, None) == -1
    # A root-factorization premise is necessary; changing F alone breaks UM=HT.
    badM = paddedMatrix(1, 2, [-4, 1], [1, 0, 0], None)
    assert matMul(u, badM, None) != matMul(h, t, None)

    paddedConstant = determinant(paddedMatrix(2, 2, [1], [1], None), None)
    actualConstant = determinant(paddedMatrix(0, 0, [1], [1], None), None)
    assert (paddedConstant, actualConstant) == (0, 1)
    zeroDivisor, _, _, _ = matrices(1, 1, [1] * 6, 2, [3, 0], 6)
    assert determinant(zeroDivisor, 6) == 0
    assert all(evaluate([3, 0], value, 6) != 0 for value in range(6))

    result = {
        "status": "pass",
        "evidence_kind": "bounded exact arithmetic controls; not a universal proof or Lean kernel receipt",
        "seed": seed,
        "degree_grid": {"d": [0, 1, 2, 3], "e": [0, 1, 2, 3]},
        "samples_per_degree_pair_per_ring": 12,
        "cases": total,
        "cases_by_ring": counts,
        "matrix_equality_mismatches": 0,
        "determinant_formula_mismatches": 0,
        "newton_coordinate_crosscheck": "monic descending elimination independent of recurrence",
        "controls": {
            "old_top_identity_rejected": {"lhs_0_1": oldEntry, "rhs_0_1": correctEntry},
            "unshifted_top_prefix_rejected": True,
            "transposed_H_rejected": True,
            "root_factorization_premise_omission_rejected": True,
            "odd_degree_sign": -1,
            "constant_padding": {"prescribed_2_2": paddedConstant, "actual_0_0": actualConstant},
            "zero_divisor_resultant_zero_without_common_root": {"ring": "Z/6Z", "P": "2(X-1)", "Q": "3", "prescribed_degrees": [1, 1]}
        }
    }
    output = Path(__file__).with_name("review_controls.json")
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    run()
