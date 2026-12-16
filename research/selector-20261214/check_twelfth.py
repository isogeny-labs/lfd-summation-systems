"""Exact signed residue rankings on all reduced positive odd pairs through 1023."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd

from check_eleventh_alias import key, masses, require


FIRST = [1, 3, 5, 11, 21, 15, 17]
EXPECTED = {
    "entry": FIRST + [255, 32513, 43, 257, 32725, 7, 32511, 63, 65, 32705,
                      32703, 85, 1023],
    "column": FIRST + [43, 32725, 7, 65, 32703, 9, 63, 32705, 257, 32511,
                       255, 32513, 85],
}


def groups_through_1023():
    groups = defaultdict(list)
    for p in range(1, 1024, 2):
        for q in range(1, 1024, 2):
            if gcd(p, q) == 1:
                groups[key(p, q, 65536)].append((p, q))
    sizes = Counter(map(len, groups.values()))
    require(sum(map(len, groups.values())) == 212447 and len(groups) == 16135)
    require(max(sizes) == 31 and sizes[31] == 2)
    same = opposite = 0
    for group in groups.values():
        for (p, q), (r, s) in combinations(group, 2):
            a = (p*s-q*r) % 65536 == 0
            b = (p*s+q*r) % 65536 == 0
            require(a != b)
            same += a
            opposite += b
    require((same, opposite) == (662274, 704826))
    print(len(groups), "groups with", same, "equal and", opposite, "opposite ties")
    return groups


def rankings(groups):
    for model, expected in EXPECTED.items():
        lo, _ = masses(12, model)
        hi, _ = masses(16, model)
        score = {r: Fraction(hi[r], lo[key(r, 1, 4096)]) for r in hi}
        require(len(set(score.values())) == 16384)
        order = sorted(groups, key=score.get, reverse=True)
        require(order[:20] == expected)
        print(model, "first twenty distinct scores")
        print([(r, len(groups[r])) for r in order[:20]])
        print("rank of 63", order.index(63)+1)


def shortlist(groups):
    # The two rank-12 groups are nontrivial deviations with first delay 15.
    require(len(groups[32725]) == 24 and len(groups[32703]) == 16)
    union = set(EXPECTED["entry"][:19]) | set(EXPECTED["column"][:19])
    centers = set(FIRST + [7, 9, 43, 63, 65])
    require(all(groups[r] == [(r, 1)] for r in centers - {65}))
    require((65, 1) in groups[65] and len(groups[65]) == 17)
    # Apart from the center, ±65 mod 65536 has finite delay at least 16.
    require(all(p != 65*q for p, q in groups[65] if (p, q) != (65, 1)))
    ordinary = {r for r in union if key(r, 1, 1024) in (255, 257)}
    aliases = {32768-r for r in (43, 63, 65)}
    require(union == centers | ordinary | aliases | {85})
    require(len(ordinary) == 4 and len(union) == 20)
    require(Fraction(24826004, 10**6) < Fraction(720, 29))
    count = sum(len(groups[r]) for r in union)
    require(count == 152)
    print(count, "pairs in the two first-19 lists")
    # Once R(63)>15170/611, the old bound at 1023 suffices as well.
    extended = set(EXPECTED["entry"]) | set(EXPECTED["column"])
    require(extended == union | {1023} and len(groups[1023]) == 16)
    require(Fraction(24828053, 10**6) < Fraction(15170, 611))
    print(count+len(groups[1023]), "pairs in the two first-20 lists")


if __name__ == "__main__":
    groups = groups_through_1023()
    rankings(groups)
    shortlist(groups)
