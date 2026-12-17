"""Replay the univariate fibre recurrence and audit the proposed intervals."""

import csv
from collections import Counter
from itertools import product
from math import isqrt
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parent


def require(test, failure):
    if not test:
        raise ValueError(failure)


def add(row, scale, other, p):
    for j, c in other.items():
        r = (row.get(j, 0) + scale * c) % p
        if r:
            row[j] = r
        else:
            row.pop(j, None)
    return row


def remainder(row, q, p):
    row = row.copy()
    d = max(q)
    while row and max(row) >= d:
        j = max(row)
        c = row[j] * pow(q[d], -1, p)
        add(row, -c, {i + j - d: b for i, b in q.items()}, p)
    return row


def gcd(q, N, p):
    a, b = {N: 1, 0: p - 1}, q
    while b:
        a, b = b, remainder(a, b, p)
    return add({}, pow(a[max(a)], -1, p), a, p)


def shift(row, bit, N, budget):
    # Charge before reduction, even if a carry will follow.
    require(all(e.bit_count() < budget for e in row), "illegal product")
    return {(e + bit) % N: c for e, c in row.items()}


def reduce_by(rows, row, p):
    row = row.copy()
    while row and max(row) in rows:
        add(row, -row[max(row)], rows[max(row)], p)
    return row


def replay(q, p, k, m):
    N = 1 << k
    require(
        q and q[max(q)] == 1 and max(q) <= 1 << (m - 1) and k >= m >= 2, "bad input"
    )
    d = max(q)
    if d == 0:
        return "constant"
    # Independent truth table of ordinary remainders, without grid wrap.
    rem = [{0: 1}]
    for _ in range(N + d - 1):
        rem.append(remainder({e + 1: c for e, c in rem[-1].items()}, q, p))
    first = q if d == 1 else {}
    for i in range(k + 1):
        step = 1 << i
        family = [first]
        for j in range(d - 1):
            new = shift(family[-1], 1, N, m)
            family.append(add(new, rem[step + j].get(d - 1, 0), q, p))
        for j, row in enumerate(family):
            expected = add({(step + j) % N: 1}, -1, rem[step + j], p)
            require(row == expected, "row mismatch")
        if i < k:
            first = shift(first, step, N, m)
            for j, c in rem[step].items():
                add(first, c, family[j], p)

    # Echelonize actual final rows. Compare with Euclidean gcd, including
    # the correction of every basis element under every chain variable.
    basis = {}
    for row in family:
        row = reduce_by(basis, row, p)
        if row:
            b = max(row)
            basis[b] = add({}, pow(row[b], -1, p), row, p)
    g = gcd(q, N, p)
    r = max(g)
    require(len(basis) == d - r, "wrong terminal rank")
    if r == 0:
        require(not reduce_by(basis, {0: 1}, p), "constant missing")
        return "unit"
    for i, j in product(range(k), range(r)):
        e = (1 << i) + j
        correction = add(rem[e].copy(), -1, remainder({e: 1}, g, p), p)
        require(not reduce_by(basis, correction, p), "missing correction")
    return "divisor" if d == r else "partial"


def cases():
    # Exhaust all monic polynomials through degree four over F3 and F5.
    for p in (3, 5):
        for d in range(5):
            for c in product(range(p), repeat=d):
                q = {j: a for j, a in enumerate((*c, 1)) if a}
                for k in (3, 4, 5):
                    yield q, p, k, 3
    rng = Random(637)
    for m in range(2, 7):
        for d in range(1, 2 ** (m - 1) + 1):
            for k in (m, m + 2):
                p = 257
                yield {d: 1, 0: p - 1}, p, k, m
                # Repeated root at 1 when d > 1.
                q = {0: 1}
                for _ in range(d):
                    q = add({e + 1: v for e, v in q.items()}, -1, q, p)
                yield q, p, k, m
                c = [rng.randrange(p) for _ in range(d)]
                yield {j: a for j, a in enumerate((*c, 1)) if a}, p, k, m


def intervals():
    path = ROOT.parent / "closure-20261214" / "square-bounds.csv"
    with path.open() as f:
        rows = list(csv.DictReader(f))
    require(len(rows) == 36, "unexpected source size")
    out = []
    for row in rows:
        p, a, b, t, k, lower, old = (
            int(row[x]) for x in ("p", "a", "b", "t", "k", "lower", "proposed_upper")
        )
        require(
            k >= 5 and (p - 1) % (1 << k) == 0 and old == 5 * k - 4 and lower == 21,
            "bad interval",
        )
        require(p > 2 and all(p % d for d in range(2, isqrt(p) + 1)), "not prime")
        require((4 * a**3 + 27 * b * b) % p, "singular")
        cap = 4 * k + 5
        out.append([p, a, b, t, k, lower, old, cap, min(old, cap)])
    with (ROOT / "bounds.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(
            [
                "p",
                "a",
                "b",
                "t",
                "k",
                "lower",
                "previous_upper",
                "selector_upper",
                "combined_upper",
            ]
        )
        w.writerows(out)
    print("improved", sum(r[-1] < r[-3] for r in out), "of", len(out))


if __name__ == "__main__":
    counts = Counter(replay(*case) for case in cases())
    print("verified", sum(counts.values()), dict(counts))
    # Verify that the multiplication guard rejects a saturated source.
    try:
        shift({15: 1}, 1, 32, 4)
    except ValueError as error:
        require(str(error) == "illegal product", "unexpected exception")
    else:
        raise ValueError("missing degree check")
    intervals()
