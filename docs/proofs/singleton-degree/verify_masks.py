"""Finite checks for masks.md. Run with assertions and Python 3.10+."""
from collections import Counter
from itertools import product
from math import isqrt
from verify_abundance import Field, gaussian, rank, span, subspaces
from verify_ordered import curves
from verify_two import complete


def affine_sets(d):
    for k in range(d+1):
        for rows in subspaces(d, k):
            direction = span(rows)
            for p in range(1 << d):
                A = frozenset(x ^ p for x in direction)
                if min(A) == p:
                    yield A


def swap(z):
    return ((z & 3) << 2) | (z >> 2)


def dot(x, y):
    return (x & y).bit_count() % 2


def mask_map(F, coeffs):
    assert rank([1]+coeffs) == len(coeffs)+1
    return [sum(int(F.mul(x, c) not in F.solve) << i for i, c in enumerate(coeffs))
            for x in range(F.q)]


def scalar_check():
    F = Field(0x11b)
    H = mask_map(F, [2, 16])
    # J of dimension one. The old direction has nonzero mask value.
    old = next(x for x in F.H if H[x])
    v = 7
    candidates = []
    for s in range(F.q):
        z = F.mul(s, v)
        w = F.sq[z]
        if z in F.solve and H[z] == H[w] == 0:
            candidates.append(s)
    assert len(candidates) == 1 << rank(candidates) and rank(candidates) >= F.n-5
    good = []
    for s in candidates:
        z = F.mul(s, v)
        w = F.sq[z]
        if rank([old, z, w]) != 3:
            continue
        good.append(s)
        for x in range(F.q):
            for dx, dy in [(0, 0), (z, z), (0, z ^ w), (z, w)]:
                assert H[x ^ dx] == H[x ^ dy] == H[x]
                assert (x in F.solve) == (x ^ dx in F.solve) == (x ^ dy in F.solve)
    assert good
    print("scalar candidates", len(candidates), "direct", len(good), "old mask", H[old])


def fourier_check(F, data, label, sets):
    equations = {}
    for A in sets:
        p = min(A)
        dual = [d for d in range(16) if all(dot(d, z ^ p) == 0 for z in A)]
        assert len(dual)*len(A) == 16
        equations[A] = [(d, (-1)**dot(d, p)) for d in dual]
    largest = 0
    for pairs in data.values():
        rows = Counter(label(x, y) for x, y in pairs)
        sums = [sum(v*(-1)**dot(d, z) for z, v in rows.items()) for d in range(16)]
        largest = max(largest, *map(abs, sums[1:]))
        for A in sets:
            rhs = sum(sign*sums[d] for d, sign in equations[A])
            assert 16*sum(rows[z] for z in A) == len(A)*rhs
    assert largest <= 8*isqrt(F.q)+2
    print("nontrivial sums", 15*len(data), "max absolute", largest,
          "affine inversions", len(data)*len(sets))


def center_check(F, spaces, H, label, sets):
    full = [U for U in spaces if len({(H[x], x in F.solve) for x in U}) == 8]
    assert full
    # Full rank makes the 3-bit labels bijective on a 3-space.
    # Test both possible trace constants for every restriction.
    U = full[0]
    for tau in (0, 1):
        for A in sets:
            centers = [(x << F.n) | y for x, y in product(U, repeat=2)
                       if label(x, y) in A and int(x ^ y not in F.solve) == tau]
            assert len(centers) == 2*len(A)
            assert 1 << rank(z ^ centers[0] for z in centers) == len(centers)
    print("completions", len(spaces), "full rank", len(full),
          "center rank tests", 2*len(sets))


def census(F, spaces, ix, data, label, oriented):
    # Binary quotient of dimension five, completion dimension two.
    mult = {h: gaussian(5-h, 2-h) if h <= 2 else 0 for h in range(5)}
    labels = {c: [(x, y, label(x, y)) for x, y in pairs] for c, pairs in data.items()}
    counts = {c: [Counter(z for x, y, z in pts if x in U and y in U)
                  for U in spaces] for c, pts in labels.items()}
    hist = Counter()
    mixed = 0
    c1, c2 = list(data)[:2]
    for A in oriented:
        reverse = frozenset(map(swap, A))
        first = {}
        for c, pts in labels.items():
            selected = [(x, y) for x, y, z in pts if z in A]
            assert all(x != y for x, y in selected)
            numbers = [sum(row[z] for z in A) for row in counts[c]]
            assert numbers == [sum(row[z] for z in reverse) for row in counts[c]]
            assert sum(numbers) == sum(mult[rank([ix[x], ix[y]])] for x, y in selected)
            hist.update(numbers)
            if c in (c1, c2):
                first[c] = (selected, numbers)
        lhs = sum(x*y for x, y in zip(first[c1][1], first[c2][1]))
        rhs = sum(mult[rank([ix[x], ix[y], ix[z], ix[w]])]
                  for (x, y), (z, w) in product(first[c1][0], first[c2][0]))
        assert lhs == rhs
        mixed += lhs
    assert sum(hist.values()) == len(spaces)*len(data)*len(oriented)
    print("first moments", len(data)*len(oriented), "mixed moments", len(oriented),
          "mixed total", mixed)
    print("entries", sum(hist.values()), "histogram", sorted(hist.items()))


def orbit_check(F, data, H):
    c, x, y = 1, 11, 16
    assert x in F.solve and y in F.solve and (H[x], H[y]) == (1, 2)
    seed = span([x, y])
    orbit = {(x, y), (y, x)}
    assert {(z, w) for z, w in data[c] if z in seed and w in seed} == orbit
    _, extensions = complete(F, [x, y])
    preserved = full = 0
    for U in extensions:
        live = {(z, w) for z, w in data[c] if z in U and w in U}
        assert orbit <= live
        if live == orbit:
            assert [(z, w) for z, w in live if (H[z], H[w]) == (1, 2)] == [(x, y)]
            preserved += 1
            full += int(len({(H[z], z in F.solve) for z in U}) == 8)
    assert full
    print("orbit extensions", len(extensions), "preserved", preserved, "full rank", full)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    scalar_check()
    field = Field(0x43)
    data = curves(field, 20, 0)
    H = mask_map(field, [16, 2])
    assert H[2] and 2 in field.solve
    ix, spaces = complete(field, [2])
    sets = list(affine_sets(4))
    assert len(sets) == len(set(sets)) == sum(gaussian(4, k)*2**(4-k) for k in range(5))
    oriented = [A for A in sets if A.isdisjoint(map(swap, A))]
    print("affine sets", len(sets), "oriented by size", sorted(Counter(map(len, oriented)).items()))

    def label(x, y):
        return H[x] | (H[y] << 2)

    fourier_check(field, data, label, sets)
    center_check(field, spaces, H, label, sets)
    census(field, spaces, ix, data, label, oriented)
    orbit_check(field, data, H)
