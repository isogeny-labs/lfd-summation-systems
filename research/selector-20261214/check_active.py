"""Independent exact closure checks on small square-chain products over F17."""

import csv
from collections import Counter
from itertools import product
from pathlib import Path
from random import Random

P = 17


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def plus(a, b, factor=1):
    c = a.copy()
    for xy, s in b.items():
        t = (c.get(xy, 0) + factor * s) % P
        if t:
            c[xy] = t
        else:
            c.pop(xy, None)
    return c


def weight(xy):
    return xy[0].bit_count() + xy[1].bit_count()


def degree(row):
    return max(map(weight, row), default=0)


def times(row, i, j, M, N):
    return {((y + i) % M, (x + j) % N): s for (y, x), s in row.items()}


def insert(basis, row):
    # Descending degree ensures that rows with low pivots span the low slice.
    while row:
        key = max(row, key=lambda z: (weight(z), z))
        if key not in basis:
            c = pow(row[key], -1, P)
            basis[key] = {xy: v * c % P for xy, v in row.items()}
            return basis[key]
        row = plus(row, basis[key], -row[key])
    return None


def closure(inputs, B, k, T):
    # No fibre reduction or assumed theorem is used here.
    basis = {}
    todo = [f for f in inputs if degree(f) <= T]
    bits = [(1 << i, 0) for i in range(B)] + [(0, 1 << i) for i in range(k)]
    while todo:
        new = insert(basis, todo.pop())
        if new and degree(new) < T:
            todo.extend(times(new, i, j, 1 << B, 1 << k) for i, j in bits)
    return len(basis)


def audit(inputs, B, k, r):
    M, N, D = 1 << B, 1 << k, B + r + 1
    basis = {}
    layers = {}
    # The entire ideal is the span of all cyclic translates. Record
    # dimension and degree-T slice for each generator threshold.
    for T in range(B + k + 1):
        for f in inputs:
            if degree(f) == T:
                for i, j in product(range(M), range(N)):
                    insert(basis, times(f, i, j, M, N))
        layers[T] = (len(basis), sum(weight(xy) <= T for xy in basis))
    delta = min(T for T, (dimension, _) in layers.items() if dimension == len(basis))
    full = {T: sum(weight(xy) <= T for xy in basis) for T in layers}
    # Determine the least bound at or above budget 2, where the ordinary
    # chain bridge applies. Check all subsequent budgets, not just the first.
    dims = {T: closure(inputs, B, k, T) for T in range(2, B + k + 1)}
    bound = max([2] + [T + 1 for T in dims if dims[T] != full[T]])
    saturated = all(dims[T] == layers[T][1] for T in dims if T >= D)
    return D, delta, bound, saturated


def selectors(B):
    M = 1 << B
    return [
        {(j, 0): pow(a, -j, P) * pow(M, -1, P) % P for j in range(M)}
        for a in range(1, P)
        if pow(a, M, P) == 1
    ]


def random_case(B, k, r, seed):
    rng = Random(seed)
    M, N = 1 << B, 1 << k
    # One or more active fibres. Each has a pivot divisible by X-1.
    # No input acts on the omitted fibres.
    sel = selectors(B)
    rows = [{}, {}, {}]
    active = 1 + seed % M
    for index, e in enumerate(sel[:active]):
        j = index % 2
        d = rng.randint(1, 1 << r)
        rows[j] = plus(rows[j], plus(times(e, 0, d, M, N), e, -1))
        if seed % 3:
            # Higher degree on the other fibres is allowed for a pivot
            # with low global X-weight.
            rows[1 - j] = plus(rows[1 - j], times(e, 0, N // 2, M, N))
        exp = rng.randrange(N)
        extra = times(e, 0, exp, M, N)
        if seed % 2 == 0:
            extra = plus(times(extra, 0, 1, M, N), extra, -1)
        rows[2] = plus(rows[2], extra, rng.randrange(1, P))
    return [f for f in rows if f], active


def main():
    tests = []
    for B, k, r in [(1, 3, 1), (2, 3, 1), (1, 4, 2), (2, 4, 1), (2, 4, 2)]:
        for seed in range(32):
            rows, num = random_case(B, k, r, seed)
            D, delta, bound, sat = audit(rows, B, k, r)
            require(sat and bound <= max(D, delta), "visible ideal failed")
            if delta >= D:
                require(bound == delta, "threshold failed")
            tests.append([B, k, r, seed, num, D, delta, bound])
    e, f = selectors(1)
    q = plus(times(e, 0, 1, 2, 8), e, -1)
    exact = audit([q, times(e, 0, 7, 2, 8)], 1, 3, 1)
    require(exact == (3, 4, 4, True), "inactive fibre example")
    bad = audit([plus(e, times(f, 0, 3, 2, 8)), plus(f, times(e, 0, 5, 2, 8))], 1, 3, 1)
    require(bad[:2] == (3, 3) and bad[2] > 3 and not bad[3], "pointwise counterexample")
    with Path(__file__).with_name("active.csv").open("w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["B", "k", "r", "seed", "active", "D", "delta", "least_bound_ge_2"])
        w.writerows(tests)
    print(
        "checked", len(tests), "inactive present", sum(t[4] < 1 << t[0] for t in tests)
    )
    print("delta minus D", dict(Counter(t[6] - t[5] for t in tests)))
    print("inactive example", exact, "pointwise counterexample", bad)


if __name__ == "__main__":
    main()
