"""Finite checks of sharp.md. Use Python 3.10+ with assertions enabled."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb, prod
from verify_abundance import Field, gaussian, rank, span, subspaces
from verify_conditioned import labels


def exchange():
    # Two prefix planes in dimension five. All planes meeting their sum in a line.
    outside = [(a, b) for a in range(1, 16) for b in range(16) if b < (a ^ b)]
    assert len(outside) == 120
    tests = zero = usable = 0
    for offset in (0, 2):
        def component(x):
            return (x >> offset) & 3
        other = [1 << (2-offset), 2 << (2-offset)]
        images = set()
        for a, b in outside:
            u = component(a)
            if not u:
                continue
            images.add(frozenset(span([u, 4 ^ component(b)])))
            exchanged = other+[a, 16 ^ b]
            assert rank(exchanged) == 4
            for c, d in outside:
                if (a, b) == (c, d):
                    continue
                tests += 1
                omitted_inside = rank(exchanged+[c, 16 ^ d]) == 4
                line = component(b ^ d)
                assert omitted_inside == (component(c) in (0, u) and line in (0, u))
                zero += omitted_inside
                if component(c) == 0 and not omitted_inside:
                    usable += 1
                    assert rank([u, line]) == 2
                    # Both choices of outside basis vector for each plane.
                    for e, f in product([0, 1], repeat=2):
                        assert rank([u, component(b ^ d ^ (e*a) ^ (f*c))]) == 2
        assert len(images) == 6
    print("exchange tests", tests, "zero increments", zero, "invertible cases", usable)


def curve(F, c):
    return {(x, y) for x, y in product(range(F.q), repeat=2)
            if F.sq[F.mul(x, y)] ^ F.mul(c, F.mul(x, y)) ^
            F.mul(F.sq[c], F.sq[x ^ y]) ^ 1 == 0}


def intersections():
    F = Field(0x13)
    sets = {c: curve(F, c) for c in range(1, F.q)}
    count = maximum = exact = 0
    for c, pts in sets.items():
        for i, j in permutations(range(3), 2):
            transformed = set()
            for x, y in pts:
                coord = [x, y, x ^ y]
                transformed.add((coord[i], coord[j]))
            for e, f in product(range(F.q), repeat=2):
                moved = {(x ^ e, y ^ f) for x, y in transformed}
                for d, other in sets.items():
                    count += 1
                    same = c == d and e == f == 0 and {i, j} == {0, 1}
                    assert same == (moved == other)
                    if same:
                        exact += 1
                    else:
                        maximum = max(maximum, len(moved & other))
    assert maximum <= 16
    print("quartic comparisons", count, "coincidences", exact, "max proper", maximum)


def matched(v):
    return min(v[0], v[2])+min(v[1], v[3])


def subcounts(v):
    return product(*(range(i+1) for i in v))


def binomial(v, t):
    return prod(comb(x, y) for x, y in zip(v, t))


def inversion():
    # Two marks on each side, diagonal event with total in [2,3].
    counts = list(product(range(5), repeat=4))
    diagonal = [(i, j, i, j) for i, j in product(range(5), repeat=2) if 2 <= i+j <= 3]
    columns = {}
    for v in counts:
        col = sum((-1)**(sum(v)-sum(t))*binomial(v, t)
                  for t in diagonal if all(x >= y for x, y in zip(v, t)))
        assert abs(col) <= 2**sum(v)
        if matched(v) < 2:
            assert col == 0
        columns[v] = col
    for v in counts:
        assert sum(columns[t]*binomial(v, t) for t in subcounts(v)) == int(v in diagonal)
    print("inversion vectors", len(counts), "nonzero columns", sum(bool(c) for c in columns.values()))


def completions():
    # One target on each side, zero seed. The target labels agree.
    F = Field(0x11b)
    H, T = labels(F, 16), labels(F, 2)
    c = 3
    d = F.sq[c]
    assert c != d and T[c] == T[d]
    assert all((z ^ F.inv(F.sq[z])) in F.solve for z in (c, d))
    retained = {}
    for side, target in enumerate([c, d]):
        for x, y in sorted(curve(F, target)):
            if 0 < x < y:
                plane = tuple(sorted((x, y, x ^ y)))
                retained.setdefault(plane, (side, tuple(sorted((H[x], H[y])))))
    by_first = defaultdict(list)
    for (x, y, _), label in retained.items():
        by_first[x].append((y, label))

    # For each pair of matched planes count containing spaces independently
    # by the dimension of their sum. A rank-four sum is a direct pair.
    expected = Counter()
    for (P, (side, mark)), (Q, (other, label)) in combinations(retained.items(), 2):
        if side != other and mark == label:
            h = rank(P+Q)
            expected[h] += gaussian(8-h, 4-h)
    counts = Counter()
    total = direct_matches = all_matches = 0
    for rows in subspaces(8, 4):
        total += 1
        U = set(span(rows))
        live = [(x, y, label) for x in U for y, label in by_first[x] if y in U]
        for (x, y, (i, m)), (z, w, (j, n)) in combinations(live, 2):
            if i != j and m == n:
                counts[rank([x, y, z, w])] += 1
        if live:
            left = sorted(m for _, _, (i, m) in live if i == 0)
            right = sorted(m for _, _, (i, m) in live if i == 1)
            if left == right:
                all_matches += 1
                direct_matches += rank(t for x, y, _ in live for t in (x, y)) == 2*len(live)
    assert total == gaussian(8, 4) and counts == expected
    assert all_matches >= direct_matches > 0
    print("targets", c, d, "planes", len(retained), "completions", total)
    print("matched pair incidences by rank", sorted(counts.items()),
          "nonempty collisions", all_matches, "direct collisions", direct_matches)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    exchange()
    intersections()
    inversion()
    completions()
