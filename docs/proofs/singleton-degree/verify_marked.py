"""Finite identities in marked.md. Python 3.10+, assertions enabled."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from verify_abundance import Field, gaussian, rank
from verify_ordered import curves
from verify_two import complete
from verify_masks import mask_map, swap, dot

MARKS = list(combinations_with_replacement(range(4), 2))
ALL = (1 << 16)-1


def mark(u, v):
    return min(u, v), max(u, v)


def ordered(u, v):
    return u | (v << 2)


def census():
    F = Field(0x43)
    H = mask_map(F, [16, 2])
    data = curves(F, 20, 0)
    _, spaces = complete(F, [2])
    hist = Counter()
    cases = []
    example = next(U for U in spaces if len({(H[x], x in F.solve) for x in U}) == 8)
    for U in spaces:
        seen_diagonal = 0
        for pairs in data.values():
            live = [(x, y) for x, y in pairs if x in U and y in U]
            labels = [ordered(H[x], H[y]) for x, y in live]
            diagonal = [ordered(H[x], H[y]) for x, y in live if x == y]
            orbits = [mark(H[x], H[y]) for x, y in live if x < y]
            rebuilt = Counter(diagonal)
            for u, v in orbits:
                rebuilt[ordered(u, v)] += 1
                rebuilt[ordered(v, u)] += 1
            # Equality in all 16 cells gives equality after any rule.
            assert rebuilt == Counter(labels)
            hist[len(orbits)] += 1
            seen_diagonal += bool(diagonal)
            if U == example:
                cases.append((labels, diagonal, orbits))
        assert seen_diagonal <= len(U)-1
    assert sum(hist.values()) == len(spaces)*len(data)
    print("marked vectors", sum(hist.values()), "orbit totals", sorted(hist.items()))
    return cases


def boolean_rules(cases):
    affines = [sum((dot(d, z) ^ b) << z for z in range(16))
               for d, b in product(range(16), range(2))]
    factors = [[sum(1 << t for t in range(16) if (z ^ t) & (1 << j) == 0)
                for j in range(4)] for z in range(16)]
    symmetric = indicators = singles = offdiag = 0
    hull = Counter()
    for A in range(ALL+1):
        # Truth tables for a single nonlinear restriction and its products.
        g = ALL ^ A
        for z in range(16):
            if g >> z & 1:
                row = g
                for f in factors[z]:
                    row &= f
                assert row == (1 << z)
                indicators += 1
        if A:
            points = [z for z in range(16) if A >> z & 1]
            codim = 4-rank(z ^ points[0] for z in points)
            relations = [f for f in affines if f & A == 0]
            assert len(relations) == 1 << codim
            assert all(f & g == f for f in relations)
            hull[codim] += 1
        reverse = sum(((A >> swap(z)) & 1) << z for z in range(16))
        weights = {(u, v): ((A >> ordered(u, v)) & 1)+((A >> ordered(v, u)) & 1)
                   for u, v in MARKS}
        # Rates scaled by 32, giving mass 2 for unequal and 1 for equal labels.
        means = Counter()
        for (u, v), weight in weights.items():
            means[weight] += 1 + int(u != v)
        assert means[1] == 2*(A & ~reverse).bit_count()
        assert means[2] == (A & reverse).bit_count()
        assert sum(means.values()) == 16
        symmetric += A == reverse
        for labels, diagonal, orbits in cases:
            direct = sum((A >> z) & 1 for z in labels)
            diag = sum((A >> z) & 1 for z in diagonal)
            predicted = sum(weights[d] for d in orbits)
            assert predicted + diag == direct
            if not means[1]:
                assert predicted % 2 == 0
            singles += direct == 1
            offdiag += direct == 1 and diag == 0
    print("rules", ALL+1, "symmetric", symmetric, "indicator products", indicators)
    print("affine hull codimensions", sorted(hull.items()))
    print("rule-target entries", len(cases)*(ALL+1), "singleton", singles,
          "off-diagonal singleton", offdiag)


def refinement():
    F = Field(0x11b)
    q, H = F.q, mask_map(F, [16, 2])
    # Two targets, zero seed, one representative per binary plane.
    retained = {}
    for i, c in enumerate([1, 2]):
        for x, y in combinations(range(1, q), 2):
            xy = F.mul(x, y)
            if F.sq[xy] ^ F.mul(c, xy) ^ F.mul(F.sq[c], F.sq[x ^ y]) ^ 20:
                continue
            plane = frozenset((x, y, x ^ y))
            retained.setdefault(plane, (i, mark(H[x], H[y])))
    sizes = Counter(retained.values())
    coarse = Counter(i for i, d in retained.values())
    assert len(coarse) == 2
    total = gaussian(8, 4)
    print("retained planes", sorted(coarse.items()), "refined colors", len(sizes))
    for l in (1, 2, 3):
        # Use ordered lists, so grouping by colors needs no factorial factors.
        direct = Counter()
        actual = Counter()
        if 2*l <= 4:
            for ps in product(retained, repeat=l):
                if rank(x for plane in ps for x in plane) == 2*l:
                    direct[tuple(retained[P] for P in ps)] += 1
                    actual[tuple(retained[P][0] for P in ps)] += 1
        mult = gaussian(8-2*l, 4-2*l) if 2*l <= 4 else 0
        deficits = Counter()
        for labels in product(sizes, repeat=l):
            bound = total
            for label in labels:
                bound *= sizes[label]
            deficit = bound - direct[labels]*mult*q**l
            assert deficit >= 0
            deficits[tuple(i for i, d in labels)] += deficit
        for colors in product(coarse, repeat=l):
            bound = total
            for i in colors:
                bound *= coarse[i]
            assert deficits[colors] == bound-actual[colors]*mult*q**l
        print("length", l, "direct lists within rank cap", sum(direct.values()),
              "scaled deficit", sum(deficits.values()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    boolean_rules(census())
    refinement()
