"""Filtered ideal dimensions over F17, with one base block and one X block."""

from itertools import accumulate, product
from math import comb

from check_active import P, insert, plus, random_case, require, selectors, times, weight
from check_transfer import add, remainder


def mul_mod(left, right, q):
    row = {}
    for i, c in left.items():
        add(row, c, {i + j: v for j, v in right.items()}, P)
    return remainder(row, q, P)


def residue(row, powers, q):
    """Reduce a sparse univariate row using precomputed binary powers."""
    out = {}
    for j, c in row.items():
        term = {0: c}
        while j:
            bit = j & -j
            term = mul_mod(term, powers[bit.bit_length() - 1], q)
            j -= bit
        add(out, 1, term, P)
    return out


def gcd(a, b):
    while b:
        a, b = b, remainder(a, b, P)
    return add({}, pow(a[max(a)], -1, P), a, P)


def fibre_moduli(inputs, grid, k, r):
    """Return the common monic divisor on each active fibre, including units."""
    eligible = [all(j.bit_count() <= r for _, j in f) for f in inputs]
    moduli = {}
    for a in grid:
        rows = []
        for f in inputs:
            row = {}
            for (i, j), c in f.items():
                add(row, pow(a, i, P), {j: c}, P)
            rows.append(row)
        if not any(rows):
            continue
        pivots = [
            q for q, ok in zip(rows, eligible) if ok and q and max(q) <= (2 << r) - 2
        ]
        require(pivots, "active fibre without an eligible pivot")
        q = min(pivots, key=max)
        if max(q) == 0:
            moduli[a] = {0: 1}
            continue
        powers = [remainder({1: 1}, q, P)]
        for _ in range(k):
            powers.append(mul_mod(powers[-1], powers[-1], q))
        g = gcd(q, add(powers.pop(), -1, {0: 1}, P))
        for f in rows:
            if max(g) == 0:
                break
            g = gcd(g, residue(f, powers, q))
        moduli[a] = g
    return moduli


def base_layers(grid, moduli, B):
    """Compute dimensions of S_h and bases for their constant images."""
    pivots, image = {}, {}
    sizes, bases = [], []
    count = 0
    # Eliminate inactive slots while carrying the active evaluations along.
    for h in range(B + 1):
        for i in range(1 << B):
            if i.bit_count() != h:
                continue
            row = {(a, 0): pow(a, i, P) for a in grid}
            while row:
                key = max((z for z in row if z[0] not in moduli), default=None)
                if key is None:
                    count += 1
                    insert(image, {z: c for z, c in row.items() if max(moduli[z[0]])})
                    break
                if key not in pivots:
                    inv = pow(row[key], -1, P)
                    pivots[key] = {z: c * inv % P for z, c in row.items()}
                    break
                row = plus(row, pivots[key], -row[key])
        sizes.append(count)
        bases.append(image.copy())
    require(count == len(moduli), "incorrect active dimension")
    return sizes, bases


def advance(row, powers, moduli):
    """Apply one X bit in the direct sum of fibre quotients."""
    blocks = {}
    for (a, j), c in row.items():
        blocks.setdefault(a, {})[j] = c
    out = {}
    for a, block in blocks.items():
        for j, c in mul_mod(block, powers[a], moduli[a]).items():
            out[a, j] = c
    return out


def profile(inputs, B, k, r):
    """Return dim(I intersect filtration <= t) for all 0 <= t <= B+k.

    Inputs use check_active's sparse reduced (Y exponent, X exponent) format.
    Only the base grid has to split over F17.
    """
    require(0 <= B <= 4 and 1 <= r < k, "unsupported block parameters")
    for f in inputs:
        require(
            all(0 <= i < 1 << B and 0 <= j < 1 << k for i, j in f), "unreduced input"
        )
    grid = [a for a in range(1, P) if pow(a, 1 << B, P) == 1]
    moduli = fibre_moduli(inputs, grid, k, r)
    sizes, bases = base_layers(grid, moduli, B)
    rank = sum(max(g) for g in moduli.values())
    # For t >= B+r every residual basis element has a selector lift.
    spaces = [bases[min(t, B)].copy() for t in range(B + r)]
    powers = {a: remainder({1: 1}, g, P) for a, g in moduli.items() if max(g)}
    for _ in range(k):
        # Descending order uses each bit at most once.
        for t in reversed(range(1, len(spaces))):
            if len(spaces[t]) < rank:
                for row in spaces[t - 1].values():
                    insert(spaces[t], advance(row, powers, moduli))
        powers = {a: mul_mod(u, u, moduli[a]) for a, u in powers.items()}

    # A base direction entering at h can carry any X monomial of weight <= t-h.
    jumps = [sizes[0]] + [sizes[h] - sizes[h - 1] for h in range(1, B + 1)]
    prefix = list(accumulate(comb(k, i) for i in range(k + 1)))
    result = []
    for t in range(B + k + 1):
        ambient = sum(v * prefix[min(k, t - h)] for h, v in enumerate(jumps) if h <= t)
        result.append(ambient - (len(spaces[t]) if t < len(spaces) else rank))
    return result


def direct(inputs, B, k):
    """Independent oracle for tiny instances via all cyclic translates."""
    M, N = 1 << B, 1 << k
    basis = {}
    for f in inputs:
        for i, j in product(range(M), range(N)):
            insert(basis, times(f, i, j, M, N))
    return [sum(weight(z) <= t for z in basis) for t in range(B + k + 1)]


def main():
    total = 0
    for B, k, r in [(1, 3, 1), (2, 3, 1), (1, 4, 2), (2, 4, 1), (2, 4, 2)]:
        cases = [random_case(B, k, r, seed)[0] for seed in range(32)]
        cases.append([])
        roots = [plus(times(e, 0, 1 << r, 1 << B, 1 << k), e, -1) for e in selectors(B)]
        cases.extend(roots[:j] for j in range(1, len(roots) + 1))
        for inputs in cases:
            dims = profile(inputs, B, k, r)
            require(
                dims == direct(inputs, B, k), f"rank mismatch for {B, k, r, inputs}"
            )
            total += len(dims)
    print("cyclic translate checks", total)

    # The quotient by X^4-1 drops all X bits above the first two.
    # The sparse high-degree input is redundant, even over a nonsplit X grid.
    B, k, r = 2, 96, 2
    inputs = [{(0, 4): 1, (0, 0): P - 1}, {(0, (1 << k) - 1): 1, (0, 3): P - 1}]
    expected = list(
        accumulate(comb(B + k, t) - comb(B + r, t) for t in range(B + k + 1))
    )
    require(profile(inputs, B, k, r) == expected, "deep chain mismatch")
    print("depth", k, "closed form checks", len(expected))


if __name__ == "__main__":
    main()
