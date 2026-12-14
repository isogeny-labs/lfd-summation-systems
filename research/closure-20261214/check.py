"""Finite leading-layer certificates for the direct five-summand inputs."""

import collections
import csv
import functools
import hashlib
import itertools
import json
import math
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


def lagrange(p):
    weights = []
    for i in range(17):
        q = [1]
        for j in range(17):
            if i == j:
                continue
            inv = pow(i - j, -1, p)
            q = [(a - j * b) * inv % p for a, b in zip([0] + q, q + [0])]
        weights.append(q)
    return weights


def coefficients(p, a, b, t):
    # H[x,y] is the coefficient of X3^15 X4^15 X5^15 after X1=x,X2=y.
    w = lagrange(p)
    ev = polynomial(p, a, b)
    H = [[0] * 17 for _ in range(17)]
    mixed = [0] * 6
    for xs in itertools.combinations_with_replacement(range(17), 5):
        mult = 120 // math.prod(
            math.factorial(u) for u in collections.Counter(xs).values()
        )
        z = mult * ev(xs + (t,)) % p
        # Average over 20 ordered positions, including repeated nodes.
        for i, j in itertools.combinations(range(5), 2):
            v = z * math.prod(w[x][15] for l, x in enumerate(xs) if l != i and l != j)
            H[xs[i]][xs[j]] += v
            H[xs[j]][xs[i]] += v
        q = [z]
        for x in xs:
            q = [(c * w[x][15] + d * w[x][16]) % p for c, d in zip(q + [0], [0] + q)]
        for i, e in enumerate(q):
            mixed[i] += e
    mixed = [c * pow(math.comb(5, i), -1, p) % p for i, c in enumerate(mixed)]
    H = [
        [
            sum(H[x][y] * w[x][i] for x in range(17)) * pow(20, -1, p) % p
            for y in range(17)
        ]
        for i in range(17)
    ]
    C = [
        [sum(H[i][y] * w[y][j] for y in range(17)) % p for j in range(17)]
        for i in range(17)
    ]
    assert C[15][15] == mixed[0] and C[16][15] == mixed[1] and C[16][16] == mixed[2]
    return C, mixed


def rank(rows, p):
    basis = {}
    for row in rows:
        for i in range(len(row)):
            if not row[i]:
                continue
            if i not in basis:
                inv = pow(row[i], -1, p)
                basis[i] = [x * inv % p for x in row]
                break
            row = [(x - row[i] * b) % p for x, b in zip(row, basis[i])]
    return len(basis)


def projection(C, min_weight):
    # Columns correspond to monomials in the first two blocks. Each row is
    # one permissible shift. Neither exponent ever exceeds 30.
    exps = [
        (x, y)
        for x, y in itertools.product(range(31), repeat=2)
        if x.bit_count() + y.bit_count() >= min_weight
    ]
    rows = [
        [
            C[x - i][y - j] if 0 <= x - i <= 16 and 0 <= y - j <= 16 else 0
            for x, y in exps
        ]
        for i, j in itertools.product(range(15), repeat=2)
    ]
    return exps, rows


def check_links(k, s):
    # A facet consists of s+1 holes. The construction below provides every
    # pair and all triples except those in one low five-bit block.
    n = 5 * k

    def available(holes):
        return len(holes) == s + 1 and (
            s == 1
            or any(i % k >= 5 for i in holes)
            or len({i // k for i in holes}) >= 2
        )

    for S in itertools.combinations(range(n), s):
        assert any(available(set(S) | {i}) for i in range(n) if i not in S)
    for R in itertools.combinations(range(n), s - 1):
        v = set(range(n)) - set(R)
        seen = {min(v)}
        stack = list(seen)
        while stack:
            i = stack.pop()
            for j in v - seen:
                if available(set(R) | {i, j}):
                    stack.append(j)
                    seen.add(j)
        assert seen == v
    return math.comb(n, s), math.comb(n, s - 1)


def main():
    raw = root / "../../experiments/ic-bounds-msum/results.jsonl"
    data = raw.read_bytes()
    assert (
        hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
        == "a0941a97e178676a2b90bec74c5ba7804f78409b"
    )
    coeffs = []
    bounds = []
    for line in data.splitlines():
        r = json.loads(line)
        if (r["m"], r["k"]) != (5, 4):
            continue
        p, a, b, t = (r[key] for key in ("p", "a", "b", "t"))
        C, mixed = coefficients(p, a, b, t)
        assert mixed[0] == r["top_coefficient"] and all(mixed)
        exps, rows = projection(C, 7)
        rank7 = rank(rows, p)
        assert len(exps) == rank7 == 125
        # Follow-up screen: can a single pair of shifted blocks isolate a
        # three-hole pattern and a one-hole pattern in weight six?
        exps, rows = projection(C, 6)
        target = [
            i
            for i, (x, y) in enumerate(exps)
            if x.bit_count() == 2 and y.bit_count() == 4
        ]
        assert len(exps) == 325 and len(target) == 50
        rank6 = rank(rows, p)
        restricted = rank(
            [[x for i, x in enumerate(row) if i not in target] for row in rows], p
        )
        dimension = rank6 - restricted
        coeffs.append([p, a, b, t, *mixed, rank7, rank6, restricted, dimension])
        print(coeffs[-1], flush=True)
        for k in range(5, ((p - 1) & -(p - 1)).bit_length()):
            bounds.append([p, a, b, t, k, 21, 5 * k + 1, 5 * k, 5 * k - 2])
    assert len(coeffs) == 8 and len(bounds) == 36
    for k in sorted({r[4] for r in bounds}):
        for s in (1, 2):
            check_links(k, s)
    for name, header, values in [
        (
            "coefficients",
            "p a b t c0 c1 c2 c3 c4 c5 rank7 rank6 outside_target isolated_dimension",
            coeffs,
        ),
        (
            "bounds",
            "p a b t k lower published_upper top_step_upper proposed_upper",
            bounds,
        ),
    ]:
        with (root / (name + ".csv")).open("w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(header.split())
            w.writerows(values)


if __name__ == "__main__":
    main()
