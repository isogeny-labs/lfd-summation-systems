"""Compare whole-product masked closure, ideal intersection and evaluation ranks."""

from itertools import product

from check_active import P, degree, insert, plus, random_case, require, times, weight
from check_profile import fibre_moduli
from check_width import core


def intersect(rows, allowed):
    """Eliminate outside columns, retaining combinations supported inside."""
    outside, inside = {}, {}
    for row in rows:
        while row:
            key = max(row.keys() - allowed, default=None)
            if key is None:
                insert(inside, row)
                break
            if key not in outside:
                s = pow(row[key], -1, P)
                outside[key] = {z: v * s % P for z, v in row.items()}
                break
            row = plus(row, outside[key], -row[key])
    return inside


def restricted_basis(inputs, B, k, T, mask):
    M, N = 1 << B, 1 << k
    shifts = [(1 << i, 0) for i in range(B)] + [(0, 1 << i) for i in range(k)]
    sources = [
        (
            a,
            b,
            {
                z
                for z in mask
                if weight(z) < T and ((z[0] + a) % M, (z[1] + b) % N) in mask
            },
        )
        for a, b in shifts
    ]
    rows = {}
    for f in inputs:
        require(degree(f) <= T and f.keys() <= mask, "input out of bounds")
        insert(rows, f)
    while True:
        size = len(rows)
        for a, b, allowed in sources:
            for f in intersect(rows.values(), allowed).values():
                row = times(f, a, b, M, N)
                require(row.keys() <= mask and degree(f) < T, "illegal product")
                insert(rows, row)
        if size == len(rows):
            return rows


def formula(inputs, B, k, r, mask):
    grid = {a for a in range(1, P) if pow(a, 1 << B, P) == 1}
    moduli = fibre_moduli(inputs, grid, k, r)
    inactive = grid - moduli.keys()
    ranks = {}
    for i, j in mask:
        insert(ranks.setdefault(j, {}), {(a, 0): pow(a, i, P) for a in inactive})
    return (
        len(mask) - sum(map(len, ranks.values())) - sum(max(g) for g in moduli.values())
    )


def audit(inputs, B, k, r, T, mask):
    require(all(weight(z) <= T for z in mask), "overweight mask")
    M, N = 1 << B, 1 << k
    ideal = {}
    for f in inputs:
        for a, b in product(range(M), range(N)):
            insert(ideal, times(f, a, b, M, N))
    actual = len(restricted_basis(inputs, B, k, T, mask))
    target = len(intersect(ideal.values(), mask))
    expected = formula(inputs, B, k, r, mask)
    require(actual == target == expected, (actual, target, expected, inputs, mask))


def build(inputs, B, k, r, d, query):
    mask = set(product(range(1 << B), core(k, d)))
    for f in inputs:
        eligible = all(j.bit_count() <= r for _, j in f)
        for i, j in f:
            for a in range(1 << B) if eligible else [i]:
                mask.add((a, j))
    mask.update(query)
    for i, j in list(mask):
        while j:
            j ^= 1 << (j.bit_length() - 1)
            mask.add((i, j))
    return mask


def main():
    checks = smaller = 0
    for B, k, r in [(1, 3, 1), (2, 4, 1), (1, 4, 2), (1, 4, 1)]:
        for seed in range(12):
            rows, _ = random_case(B, k, r, seed)
            if r == 2 and seed % 2:
                rows = [{(0, 6): 1, (0, 0): P - 1}, rows[-1]]
            for T in range(B + r + 1, B + k + 1):
                inputs = [f for f in rows if degree(f) <= T]
                query = {(0, (1 << min(T, k)) - 1): 1}
                mask = build(inputs, B, k, r, (2 << r) - 2, query)
                audit(inputs, B, k, r, T, mask)
                checks += 1
                smaller += len(mask) < sum(
                    weight(z) <= T for z in product(range(1 << B), range(1 << k))
                )
    print("masked closure checks", checks, "strictly smaller", smaller)


if __name__ == "__main__":
    main()
