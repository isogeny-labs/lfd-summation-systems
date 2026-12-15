"""Independent balanced Sylvester checks for the 14 recorded exceptional tiny grids."""

import collections
import csv
import functools
import itertools
import json
from pathlib import Path

root = Path(__file__).resolve().parent


def polynomial(p, a, b):
    # Use homogeneous resultants with formal degrees, even at specializations.
    def det(f, g):
        matrix = []
        for poly, d in ((f, len(g) - 1), (g, len(f) - 1)):
            for j in range(d):
                matrix.append([0] * j + list(reversed(poly)) + [0] * (d - 1 - j))
        v = 1
        for i, row in enumerate(matrix):
            if not row[i]:
                j = next((j for j in range(i + 1, len(matrix)) if matrix[j][i]), None)
                if j is None:
                    return 0
                matrix[i], matrix[j] = matrix[j], matrix[i]
                row = matrix[i]
                v = -v
            v = v * row[i] % p
            c = pow(row[i], -1, p)
            for other in matrix[i + 1 :]:
                if other[i]:
                    scale = c * other[i] % p
                    for j in range(i, len(row)):
                        other[j] = (other[j] - scale * row[j]) % p
        return v

    @functools.cache
    def coeff(xs):
        if len(xs) == 2:
            u, v = xs
            return tuple(
                z % p
                for z in (
                    (u * v - a) ** 2 - 4 * b * (u + v),
                    -2 * ((u + v) * (u * v + a) + 2 * b),
                    (u - v) ** 2,
                )
            )
        # Newton interpolation of the polynomial in the last coordinate
        d = 2 ** (len(xs) - 1)
        c = [0] * (d + 1)
        basis = [1]
        for z in range(d + 1):
            residual = value(xs + (z,)) - sum(u * pow(z, j, p) for j, u in enumerate(c))
            divisor = sum(u * pow(z, j, p) for j, u in enumerate(basis))
            r = residual * pow(divisor, -1, p) % p
            for j, u in enumerate(basis):
                c[j] = (c[j] + r * u) % p
            basis = [(l - z * h) % p for l, h in zip([0] + basis, basis + [0])]
        return tuple(c)

    def value(xs):
        i = len(xs) // 2
        return det(coeff(xs[:i]), coeff(xs[i:]))

    return value


def verify(p, a, b, t, m, k):
    value = polynomial(p, a, b)
    size = 2**k
    H = [x for x in range(1, p) if pow(x, size, p) == 1]
    assert len(H) == size
    grid = {
        xs: value(xs + (t,)) for xs in itertools.combinations_with_replacement(H, m)
    }
    data = [grid[tuple(sorted(xs))] for xs in itertools.product(H, repeat=m)]
    zeros = data.count(0)
    # Inverse character transform on the product grid, one coordinate at a time
    weights = [[pow(x, -j, p) * pow(size, -1, p) % p for x in H] for j in range(size)]
    for axis in range(m):
        stride = size**axis
        for block in range(0, len(data), stride * size):
            for r in range(block, block + stride):
                vec = data[r : r + size * stride : stride]
                data[r : r + size * stride : stride] = [
                    sum(x * y for x, y in zip(vec, w)) % p for w in weights
                ]
    hist = collections.Counter(str(j.bit_count()) for j, v in enumerate(data) if v)
    return zeros, dict(hist), data[-1], data[-2]


if __name__ == "__main__":
    raw = [
        json.loads(s)
        for s in (root / "../../experiments/ic-bounds-msum/results.jsonl")
        .read_text()
        .splitlines()
    ]

    def key(r):
        return tuple(int(r[s]) for s in ("p", "a", "b", "t", "m", "k"))

    cases = {key(r) for r in csv.DictReader((root / "degree-exceptions.csv").open())}
    assert len(cases) == 14
    with (root / "recomputed-inputs.csv").open("w", newline="") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(
            [
                "p",
                "a",
                "b",
                "t",
                "m",
                "k",
                "grid size",
                "zeros",
                "degree",
                "top coefficient",
                "shifted top coefficient",
                "terms",
            ]
        )
        for case in sorted(cases):
            (rec,) = [r for r in raw if key(r) == case]
            zeros, hist, top, shift = verify(*case)
            assert hist == rec["nf_terms_by_degree"] and zeros == rec["zeros"] == 0
            assert top == rec["top_coefficient"] == 0
            assert (shift != 0) == (rec["nf_degree"] != 0)
            print(case, zeros, max(map(int, hist)), top, shift)
            w.writerow(
                [
                    *case,
                    rec["points"],
                    zeros,
                    max(map(int, hist)),
                    top,
                    shift,
                    sum(hist.values()),
                ]
            )
