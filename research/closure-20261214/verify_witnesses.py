"""Replay the sparse certificates without FLINT, nullspaces or rank tests."""

import csv
from itertools import combinations_with_replacement, permutations, product

import numpy as np

from check import lagrange, polynomial, root


def read_witnesses(path, p):
    with path.open() as f:
        rows = csv.reader(f)
        if next(rows, None) != ["index", "first", "second"]:
            raise ValueError("bad header")
        result = [[], []]
        last = -1
        for entry in rows:
            idx, u, v = map(int, entry)
            if not (last < idx < 15**3 and 0 <= u < p and 0 <= v < p and u + v):
                raise ValueError("invalid index or coefficient")
            last = idx
            for group, c in enumerate((u, v)):
                if c:
                    result[group].append((idx // 225, idx // 15 % 15, idx % 15, c))
    return result


def coefficients(p, a, b, t):
    # Balanced Sylvester determinants on sorted evaluation tuples. Restore
    # every ordered grid entry and interpolate one axis at a time.
    ev = polynomial(p, a, b)
    values = np.empty((17,) * 5, dtype=np.int64)
    for xs in combinations_with_replacement(range(17), 5):
        y = ev(xs + (t,))
        for ix in set(permutations(xs)):
            values[ix] = y
    weights = np.array(lagrange(p), dtype=np.int64)
    for axis in range(5):
        v = np.moveaxis(values, axis, -1)
        values = np.moveaxis((v @ weights) % p, -1, axis)
    return values


def verify(full, p, shifts, group):
    # Shift entire coefficient blocks by slice addition. Check both orders
    # of U,V, including terms beyond the projected orientation of interest.
    weights = np.array([i.bit_count() for i in range(31)])
    degree = weights[:, None, None] + weights[None, :, None] + weights[None, None, :]
    for u, v in product(range(17), repeat=2):
        ext = int(weights[u] + weights[v])
        if ext < 6:
            continue
        h = np.zeros((31,) * 3, dtype=np.int64)
        for i, j, k, c in shifts:
            h[i : i + 17, j : j + 17, k : k + 17] += c * full[:, :, :, u, v]
        h %= p
        if (
            h[degree + ext > 18].any()
            or h[:, :, :16][degree[:, :, :16] + ext == 18].any()
        ):
            raise ValueError(f"uncancelled high term at U,V = {u},{v}")
        if u == v == 15:
            # Rows index the sole retained bit. Columns index the single hole.
            one = np.array([1, 2, 4, 8, 16])
            A = h[one[:, None], 31 - one, 15]
            B = h[31 - one, one[:, None], 15]
            expected = np.zeros((5, 5), dtype=np.int64)
            for bit in range(5):
                if bit // 3 == group:
                    expected[bit, 2 + bit % 3] = 1
            if not np.array_equal(A, expected) or B.any():
                raise ValueError("wrong exceptional projection")


def main():
    with (root / "coefficients.csv").open() as f:
        cases = [
            tuple(int(row[k]) for k in ("p", "a", "b", "t"))
            for row in csv.DictReader(f)
        ]
    if len(cases) != 8 or len(set(cases)) != 8:
        raise ValueError("expected eight distinct input tuples")
    for p, a, b, t in cases:
        if 3375 * (p - 1) ** 2 >= 2**63:
            raise ValueError("integer accumulation would be unsafe")
        pair = read_witnesses(root / "witnesses" / f"{p}-{a}-{b}-{t}.csv", p)
        full = coefficients(p, a, b, t)
        for group, shifts in enumerate(pair):
            verify(full, p, shifts, group)
        print("verified", p, a, b, t, flush=True)


if __name__ == "__main__":
    main()
