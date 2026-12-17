"""Exact finite census through 8191 for distinct ranks sixteen through eighteen."""

from collections import Counter
from fractions import Fraction
from math import gcd

from check_eleventh_alias import key, masses, require


M = 1 << 16
ODDS = range(1, 8192, 2)
CENTERS = (13, 31, 33, 85, 127, 129, 255, 257)


def census():
    counts = [0]*M
    for q in ODDS:
        inverse = pow(q, -1, M)
        for p in ODDS:
            if gcd(p, q) == 1:
                counts[p*inverse % M] += 1
    require(sum(counts) == 13600523)
    # Exchanging numerator and denominator inverts the signed residue.
    require(all(counts[r] == counts[pow(r, -1, M)] for r in range(1, M, 2)))
    groups = {r: (counts[r], counts[-r]) for r in range(1, M//2, 2)
              if counts[r] or counts[-r]}
    require(len(groups) == 16379)
    # If b*r = a modulo m and |b*p-a*q| < m for all signed p in
    # the box, that congruence forces equality. Exclude r when the
    # resulting ratio a/b disagrees modulo M.
    missing = {10923: (1, 3, 32768), 16383: (-1, 1, 16384),
               16385: (1, 1, 16384), 32765: (-3, 1, 32768),
               32767: (-1, 1, 32768)}
    require(set(range(1, M//2, 2)) - groups.keys() == set(missing))
    for r, (a, b, m) in missing.items():
        require(M % m == 0 and (b*r-a) % m == 0 and (b*r-a) % M != 0)
        require((abs(a)+b)*8191 < m)
    sizes = Counter(map(sum, groups.values()))
    require(sum(n*k for n, k in sizes.items()) == sum(counts))
    require(max(sizes) == 1638 and [r for r, g in groups.items() if sum(g) == 1638]
            == [19661, 32763])
    same = sum(n*(n-1)//2 for n in counts)
    opposite = sum(x*y for x, y in groups.values())
    require((same, opposite) == (2823203202, 2823297508))
    require(same+opposite == sum(k*n*(n-1)//2 for n, k in sizes.items()))
    print(sum(counts), "pairs,", len(groups), "classes,", same, "same and",
          opposite, "opposite ties")
    return groups


def rankings(groups):
    for model, top, ranks in (
        ("entry", (32753, 17, 32751), (53, 45, 50, 35, 57, 56, 23, 26)),
        ("column", (8189, 21, 32747), (52, 49, 55, 43, 72, 73, 41, 39)),
    ):
        lo, _ = masses(12, model)
        hi, _ = masses(16, model)
        # The omitted normalization is common to all ratios within a model.
        score = {r: Fraction(v, lo[key(r, 1, 4096)]) for r, v in hi.items()}
        require(len(score) == len(set(score.values())) == M//4)
        order = sorted(groups, key=score.get, reverse=True)
        require(tuple(order[15:18]) == top)
        require(tuple(order.index(r)+1 for r in CENTERS) == ranks)
        print(model, "ranks 16 to 18", [(r, groups[r]) for r in top])
        print(model, "center ranks", dict(zip(CENTERS, ranks)))


def delays(groups):
    # Up to sign, class r agrees with the center for j initial bits.
    # Each tuple gives r, sign counts, oriented center, exact count and
    # the counts at every finite delay j with nonempty support.
    rows = (
        (13, (316, 315), 13, 1, {16: 630}),
        (31, (353, 352), 31, 1, {16: 440, 17: 264}),
        (33, (456, 455), 33, 1, {16: 414, 17: 248, 18: 248}),
        (85, (408, 408), 85, 1, {16: 387, 17: 236, 18: 96, 19: 96}),
        (127, (395, 394), 127, 1, {16: 406, 17: 212, 18: 106, 19: 64}),
        (129, (427, 426), 129, 1, {16: 406, 17: 212, 18: 106, 19: 64, 20: 64}),
        (255, (419, 419), 255, 1, {16: 435, 17: 208, 18: 108, 19: 54, 20: 32}),
        (257, (419, 419), 257, 1, {16: 403, 17: 208, 18: 108, 19: 54, 20: 32, 21: 32}),
    )
    predictions = (
        (32753, (455, 455), -15, 0, {15: 910}),
        (17, (482, 482), 17, 1, {16: 481, 17: 482}),
        (32751, (401, 402), -17, 0, {15: 803}),
        (8189, (569, 341), -3, 0, {13: 910}),
        (21, (391, 390), 21, 1, {16: 390, 17: 390}),
        (32747, (481, 481), -21, 0, {15: 962}),
    )
    require(len({row[0] for row in predictions}) == 6)
    require(sum(row[3] for row in predictions) == 2)
    require(sum(sum(row[4].values()) for row in predictions) == 5328)
    for r, expected, center, exact, finite in rows + predictions:
        signs, delays = Counter(), Counter()
        for q in ODDS:
            # At most one signed p in [-8191,8191] can equal rq modulo M.
            p = (r*q + M//2) % M - M//2
            if abs(p) > 8191 or gcd(p, q) != 1:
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
