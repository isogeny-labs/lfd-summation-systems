"""Exact finite census through 4095 for the fourteenth and fifteenth comparisons."""

from collections import Counter
from fractions import Fraction
from math import gcd

from check_eleventh_alias import key, masses, require


M = 1 << 16
ODDS = range(1, 4096, 2)
CENTERS = (31, 33, 85, 127, 129)


def census():
    counts = [0]*M
    for q in ODDS:
        inverse = pow(q, -1, M)
        for p in ODDS:
            if gcd(p, q) == 1:
                counts[p*inverse % M] += 1
    require(sum(counts) == 3398953)
    # Exchanging numerator and denominator inverts the signed residue.
    require(all(counts[r] == counts[pow(r, -1, M)] for r in range(1, M, 2)))
    groups = {r: (counts[r], counts[-r]) for r in range(1, M//2, 2)
              if counts[r] or counts[-r]}
    require(len(groups) == 16365)
    sizes = Counter(map(sum, groups.values()))
    require(sum(n*k for n, k in sizes.items()) == sum(counts))
    require(max(sizes) == 455 and [r for r, g in groups.items() if sum(g) == 455]
            == [3641, 32759])
    same = sum(n*(n-1)//2 for n in counts)
    opposite = sum(x*y for x, y in groups.values())
    require((same, opposite) == (176301092, 176501314))
    require(same+opposite == sum(k*n*(n-1)//2 for n, k in sizes.items()))
    print(sum(counts), "pairs,", len(groups), "classes,", same, "same and",
          opposite, "opposite ties")
    return groups


def rankings(groups):
    for model, top, ranks in (
        ("entry", (8189, 24579), (37, 42, 27, 49, 48)),
        ("column", (17, 32751), (41, 47, 35, 64, 65)),
    ):
        lo, _ = masses(12, model)
        hi, _ = masses(16, model)
        # The omitted normalization is common to all ratios within a model.
        score = {r: Fraction(v, lo[key(r, 1, 4096)]) for r, v in hi.items()}
        require(len(score) == len(set(score.values())) == M//4)
        order = sorted(groups, key=score.get, reverse=True)
        require(tuple(order[13:15]) == top)
        require(tuple(order.index(r)+1 for r in CENTERS) == ranks)
        print(model, "ranks 14 and 15", [(r, groups[r]) for r in top])
        print(model, "center ranks", dict(zip(CENTERS, ranks)))


def delays(groups):
    # Up to sign, class r agrees with the center for j initial bits.
    # Each tuple gives r, sign counts, oriented center, exact count and
    # the counts at every finite delay j with nonempty support.
    rows = (
        (31, (67, 66), 31, 1, {16: 132}),
        (33, (125, 124), 33, 1, {16: 124, 17: 124}),
        (85, (109, 109), 85, 1, {16: 121, 17: 48, 18: 48}),
        (127, (98, 97), 127, 1, {16: 108, 17: 54, 18: 32}),
        (129, (114, 113), 129, 1, {16: 108, 17: 54, 18: 32, 19: 32}),
        (8189, (171, 170), -3, 0, {13: 341}),
        (24579, (171, 170), 3, 0, {13: 341}),
        (17, (121, 121), 17, 1, {16: 241}),
        (32751, (121, 120), -17, 0, {15: 241}),
    )
    for r, expected, center, exact, finite in rows:
        signs, delays = Counter(), Counter()
        for q in ODDS:
            # At most one signed p in [-4095,4095] can equal rq modulo M.
            p = (r*q + M//2) % M - M//2
            if abs(p) > 4095 or gcd(p, q) != 1:
                continue
            signs[p < 0] += 1
            delta = p-center*q
            if delta:
                delays[(delta & -delta).bit_length()-1] += 1
            else:
                require((p, q) == (center, 1))
                delays[0] += 1
        require((signs[False], signs[True]) == groups[r] == expected)
        require(delays.pop(0, 0) == exact and delays == finite)
        print(r, expected, "center", center, "exact", exact, "delays", finite)


if __name__ == "__main__":
    groups = census()
    rankings(groups)
    delays(groups)
