"""Verify six three-quadratic grid peaks by contracting the fitted row first.

Run with the 208-ray candidate and the raw 384^3 residual before truncation.
These samples check the contraction and grid arithmetic given those inputs.
"""
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import ceil
from operator import mul
import sys

import numpy as np

# Four tier leaders and two other rows. The latter include a case where
# truncating polynomial coefficients changes the ceiling of the peak.
EXPECTED = {
    32240: (501790, (4, 13, 4), Fraction(339209929, 676)),
    53976: (579403, (4, 0, 12), Fraction(9270435, 16)),
    53694: (587160, (4, 0, 12), Fraction(4697277, 8)),
    52457: (600326, (4, 0, 12), Fraction(9605209, 16)),
    9044: (568866, (0, 4, 14), Fraction(1913664285, 3364)),
    32466: (476155, (12, 2, 3), Fraction(270701180641, 568516)),
}


def truncated(x, divisor):
    """Divide a signed integer array toward zero, in place."""
    x[x < 0] += divisor - 1
    x //= divisor


def contract(candidate, residual, rows, n=208):
    """Stream the 128 basis slices and combine them before forming any Gram."""
    size = 3 * 384**2
    vectors = {}
    with open(candidate, 'rb') as f:
        for a in rows:
            f.seek(8 * (2 * n + 3 * n * (n+1) // 2 * 32 + 96**3 + a * 128))
            z = np.fromfile(f, '<i8', 128)
            truncated(z, 2**31)
            if len(z) != 128 or z.min() < -1048587 or z.max() > 1048587:
                raise ValueError('bad candidate row')
            vectors[a] = z
    total = {a: np.zeros(size, dtype=np.int64) for a in rows}
    # All partial sums are bounded by 128 * 1048587 * 83000000 < 2**63.
    with open(residual, 'rb') as f:
        for i in range(128):
            block = np.fromfile(f, '<i8', size)
            truncated(block, 8192)
            if len(block) != size or block.min() < -83000000 or block.max() > 83000000:
                raise ValueError('bad residual block')
            for a in rows:
                total[a] += vectors[a][i] * block
        if f.read(1):
            raise ValueError('extra residual data')
    return total


def quartic(row):
    tensor = row.reshape(3, 128, 3, 128, 3)
    slices = {}
    for p in product(range(3), repeat=3):
        i, j, k = p
        slices[p] = tensor[i, :, j, :, k].ravel().tolist()
    # Python integers for the small Gram, convolution and grid evaluations.
    coeff = {}
    for a, b in combinations_with_replacement(slices, 2):
        idx = tuple(i + j for i, j in zip(a, b))
        t = (a + b).count(1)
        dot = sum(map(mul, slices[a], slices[b]))
        value = dot * 24**t * 17**(6-t) * (1 if a == b else 2)
        coeff[idx] = coeff.get(idx, 0) + value
    return coeff


def peak(coeff):
    octant = [(1, 0), (5, 1), (5, 2), (3, 2)]
    half = octant + [(1, 1)] + [(y, x) for x, y in octant[:0:-1]]
    grid = half + [(-y, x) for x, y in half]
    powers = [tuple(x**(4-i)*y**i for i in range(5)) for x, y in grid]
    den = [(x*x+y*y)**2 for x, y in grid]
    truncated_coeff = {p: (abs(v) >> 90) * (-1 if v < 0 else 1)
                       for p, v in coeff.items()}
    if not all(-2**31 <= v < 2**31 for v in truncated_coeff.values()):
        raise OverflowError('quartic coefficient')
    best = full = Fraction(0)
    at = None
    for a, b, c in product(range(16), repeat=3):
        x, y, z = powers[a], powers[b], powers[c]
        norm = den[a] * den[b] * den[c]
        raw = rounded = 0
        for p, v in coeff.items():
            i, j, k = p
            w = x[i] * y[j] * z[k]
            raw += w * v
            rounded += w * truncated_coeff[p]
        full = max(full, Fraction(raw, norm << 90))
        val = Fraction(rounded, norm)
        if val > best:
            best, at = val, (a, b, c)
    return ceil(best), at, best, full


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit("usage: check_grid_sample.py candidate.bin residual.bin")
    for a, row in contract(sys.argv[1], sys.argv[2], EXPECTED).items():
        bound, at, best, full = peak(quartic(row))
        if (bound, at, best) != EXPECTED[a]:
            raise AssertionError((a, bound, at, best))
        if abs(best - full) >= Fraction(5, 4)**3:
            raise AssertionError((a, best, full))
        if a == 9044 and ceil(full) != 568867:
            raise AssertionError((a, full))
        print(a, bound, at, best, flush=True)
