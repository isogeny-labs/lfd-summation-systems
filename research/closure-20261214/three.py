"""Check a three-block lift, including degree-19 contamination in unshifted blocks."""

import csv
import itertools

import numpy as np
from flint import nmod_mat

from crosscheck import root, tensor


def system(full):
    # Row order: weight 12 and 11, unshifted leakage, relevant weight 10.
    triples = list(itertools.product(range(31), repeat=3))

    def w(x):
        return sum(t.bit_count() for t in x)

    high = [(*x, 15, 15) for x in triples if w(x) >= 11]
    leaks = [(*x, j, 15) for x in triples if w(x) == 12 for j in (7, 11, 13, 14)]
    bottom = [(*x, 15, 15) for x in triples if w(x) == 10 and x[2] == 15]
    rows = high + leaks + bottom
    assert (len(high), len(leaks), len(bottom)) == (875, 500, 200)
    shifts = np.array(list(itertools.product(range(15), repeat=3))).T
    # Padded negative indices -14..-1 hit zeros at 31..44.
    slices = {}
    result = []
    for a, b, c, d, e in rows:
        if (d, e) not in slices:
            slices[d, e] = np.pad(full[:, :, :, d, e], ((0, 28),) * 3)
        result.append(slices[d, e][a - shifts[0], b - shifts[1], c - shifts[2]])
    return np.array(result), rows


def unit_targets(mat, n):
    # Request unit responses on the last n constraints and zeros above.
    m = mat.shape[0]
    targets = np.zeros((m, n), dtype=np.int64)
    targets[m - n :] = np.eye(n, dtype=np.int64)
    return targets


def solve_check(mat, n, p):
    rhs = unit_targets(mat, n)
    d = mat.shape[1]
    augmented = nmod_mat(np.column_stack((mat, rhs)).tolist(), p)
    reduced, rank = augmented.rref(inplace=True)
    # Set all nonpivot unknowns to zero.
    sol = np.zeros((d, n), dtype=np.int64)
    col = 0
    for i in range(rank):
        while col < d and not reduced[i, col]:
            col += 1
        assert col < d
        sol[col] = [int(reduced[i, j]) for j in range(d, d + n)]
        col += 1
    # Verify explicit solutions outside the elimination library. All terms
    # are nonnegative integers and even the full dot product fits in 53 bits.
    assert d * (p - 1) ** 2 < 2**53 and 0 <= sol.min() and sol.max() < p
    result = mat.astype(np.float64) @ sol.astype(np.float64)
    assert np.array_equal(result.astype(np.int64) % p, rhs)
    return rank


def run(p, a, b, t):
    full = tensor(p, a, b, t)
    mat, rows = system(full)
    # Independent coordinate check. Spot-check shifted columns by explicit
    # coordinate subtraction, without negative indices or cyclic wrap.
    for j, (x, y, z) in enumerate(itertools.product(range(15), repeat=3)):
        if j % 71 and j != 3374:
            continue
        for i, (l, m, n, s, t0) in enumerate(rows):
            old = (l - x, m - y, n - z)
            value = full[(*old, s, t0)] if min(old) >= 0 and max(old) <= 16 else 0
            assert mat[i, j] == value
    assert 0 <= mat.min() and mat.max() < p
    rh = solve_check(mat[:875], 875, p)
    r = solve_check(mat, 200, p)
    assert rh == 875 and r == 1379
    print(p, t, rh, r - 200, r, flush=True)
    return [p, a, b, t, rh, r - 200, r]


if __name__ == "__main__":
    with (root / "coefficients.csv").open() as f:
        cases = list(csv.DictReader(f))
    records = [run(*(int(row[k]) for k in ("p", "a", "b", "t"))) for row in cases]
    assert len(records) == 8
    with (root / "three.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["p", "a", "b", "t", "high", "high_with_leakage", "with_bottom"])
        w.writerows(records)
