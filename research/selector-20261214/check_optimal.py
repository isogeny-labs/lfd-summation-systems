"""Exhaust masks through the claimed optimum for one explicit F17 unit."""

from itertools import combinations, product

from check_active import P, insert, require
from check_radix import contains_one
from check_transfer import gcd, remainder

B = k = 3
M = N = 8
r = 2
L = 4
DENSE = set(product(range(M), range(L + 1)))
EXTRA = sorted(product(range(M), range(L + 1, N)))


def columns(q):
    grid = [a for a in range(1, P) if pow(a, M, P) == 1]
    result = {z: {} for z in sorted(DENSE) + EXTRA}
    for a in grid:
        f = {j: sum(q[i, j] * pow(a, i, P) for i in range(M)) % P for j in range(L + 1)}
        f = {j: c for j, c in f.items() if c}
        if not f or max(f) != L or gcd(f, N, P) != {0: 1}:
            return None
        for (i, j), row in result.items():
            for t, c in remainder({j: pow(a, i, P)}, f, P).items():
                row[a, t] = c
    return result


def verify_edges(cols, masks):
    seen = set()
    for mask in masks:
        for h in (2, 4):
            source = tuple(sorted((i, j) for i, j in mask if (i, (j + h) % N) in mask))
            if source not in seen:
                basis = {}
                for z in source:
                    require(insert(basis, cols[z]) is not None, ("dependent", source))
                seen.add(source)
    print("independent source sets", len(seen))


def main():
    # Rows in ascending Y order, then ascending X order.
    coeffs = [
        12,
        8,
        3,
        8,
        8,
        13,
        8,
        6,
        2,
        10,
        7,
        5,
        16,
        14,
        11,
        6,
        7,
        2,
        13,
        15,
        15,
        3,
        11,
        2,
        10,
        16,
        11,
        5,
        16,
        2,
        2,
        2,
        7,
        14,
        6,
        15,
        5,
        8,
        10,
        4,
    ]
    q = dict(zip(sorted(DENSE), coeffs, strict=True))
    cols = columns(q)
    require(cols is not None, "missing unit")
    masks = [
        DENSE.union(extra) for p in range(N - L) for extra in combinations(EXTRA, p)
    ]
    verify_edges(cols, masks)
    successes = []
    for mask in masks:
        if contains_one([q], B, k, r, mask):
            successes.append(mask - DENSE)
    predicted = [
        {(a, j) for j in range(L + 1, N)}
        for a in range(M)
        if k + a.bit_count() < B + r + 1
    ]
    require(successes == predicted, ("mask mismatch", successes))
    print(
        "masks",
        len(masks),
        "minimum",
        len(DENSE) + N - L - 1,
        "successful",
        len(successes),
    )


if __name__ == "__main__":
    main()
