"""Finite checks for translates.md. Python 3.10+ with verify_abundance."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import isqrt
from verify_abundance import Field, span, rank, gaussian, subspaces


def translated_curves():
    F = Field(0x13)
    sq, H, mul, q = F.sq, set(F.H), F.mul, F.q
    elements = range(q)
    roots = {sq[z]: z for z in elements}
    systems = []
    for rows in subspaces(4, 2):
        U = span(rows)
        if set(U) <= H:
            continue
        reps = [a for a in elements if a == min(a ^ z for z in U)]
        assert len(reps) == 4
        systems.append((U, list(product(reps, repeat=2))))
    assert len(systems) == gaussian(4, 2)-gaussian(3, 2)
    trace_counts, ranks = Counter(), Counter()
    identities = 0
    for b, c in product(range(1, q), repeat=2):
        delta = mul(roots[b], F.inv(c))
        tau = int(mul(b, F.inv(sq[c])) not in H)
        assert delta and (delta not in H) == tau
        # On the entire field, check both h above each compatible center.
        seen = Counter()
        for x, h in product(elements, repeat=2):
            y = x ^ sq[h] ^ h ^ delta
            xy = mul(x, y)
            g = xy ^ mul(c, sq[h])
            f = sq[xy] ^ mul(c, xy) ^ mul(sq[c], sq[x ^ y]) ^ b
            assert f == sq[g] ^ mul(c, g)
            assert (x ^ y not in H) == tau
            if not g:
                assert x or (sq[h] ^ h ^ delta)
            seen[x, y] += 1
            identities += 1
        solutions = set()
        for x, y in product(elements, repeat=2):
            xy = mul(x, y)
            f = sq[xy] ^ mul(c, xy) ^ mul(sq[c], sq[x ^ y]) ^ b
            assert seen[x, y] == 2*int((x ^ y not in H) == tau)
            assert (mul(f, F.inv(sq[c])) not in H) == (tau ^ int(x ^ y not in H))
            if not f:
                solutions.add((x, y))
        for U, offsets in systems:
            covered = set()
            for alpha, beta in offsets:
                centers = []
                coords = []
                for i, z in enumerate(U):
                    for j, v in enumerate(U):
                        x, y = alpha ^ z, beta ^ v
                        if seen[x, y]:
                            centers.append(i | (j << 2) | 16)
                        if (x, y) in solutions:
                            assert (x, y) not in covered and seen[x, y]
                            covered.add((x, y))
                            coords.extend([z, v])
                # Augmented bit vectors have five coordinates. Rank four
                # means their vanishing affine forms have dimension one.
                assert len(centers) == 8 and rank(centers) == 4
                assert len({e & 3 for e in centers}) == 4
                assert len({(e >> 2) & 3 for e in centers}) == 4
                ranks[rank(coords)] += 1
                trace_counts[tau] += 1
            assert covered == solutions
    print("twist identities", identities, "nonzero trace spaces", len(systems))
    print("translated instances by trace", sorted(trace_counts.items()))
    print("translated-back span dimensions", sorted(ranks.items()))


def completions():
    F = Field(0x11b)
    root, c = 2, 1
    b = F.sq[F.sq[root]] ^ F.mul(c, F.sq[root])
    H, sq, mul = set(F.H), F.sq, F.mul
    assert b == 20 and root in H
    pairs = []
    for x, y in combinations_with_replacement(range(F.q), 2):
        xy = mul(x, y)
        if not (sq[xy] ^ mul(c, xy) ^ mul(sq[c], sq[x ^ y]) ^ b):
            pairs.append((x, y))
    assert abs(sum(1+(x != y) for x, y in pairs)+2-F.q-1) <= 2*isqrt(F.q)
    pairs.remove((root, root))
    assert all(x not in (0, root) or y not in (0, root) for x, y in pairs)
    # A coordinate system with root as the first bit.
    base = [root]+[1 << i for i in range(F.n) if 1 << i != root]
    vals = span(base)
    idx = {x: i >> 1 for i, x in enumerate(vals)}
    ranks = Counter(rank([idx[x], idx[y]]) for x, y in pairs)
    assert set(ranks) <= {1, 2}
    singles = success = total = extra = kernel = 0
    for rows in subspaces(7, 3):
        U = set(span([root]+[vals[i << 1] for i in rows]))
        assert len(U) == 16
        extras = sum(x in U and y in U for x, y in pairs)
        total += 1
        kernel += int(U <= H)
        singles += int(extras == 0)
        success += int(not U <= H and extras == 0)
        extra += extras
    assert total == gaussian(7, 3) and kernel == gaussian(6, 3)
    assert extra == sum(num*gaussian(7-i, 3-i) for i, num in ranks.items())
    assert success >= total-extra-kernel
    print("completions", total, "in kernel", kernel, "singleton", singles,
          "singleton with nonzero trace", success)
    print("extra pairs by rank", sorted(ranks.items()), "total incidences", extra)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    translated_curves()
    completions()
