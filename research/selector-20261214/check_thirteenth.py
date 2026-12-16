"""Independent finite census and direct center checks for the thirteenth comparison."""

from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd

from check_center_states import transitions
from check_eleventh_alias import masses, key, require


def census():
    # Count the two signs separately within each canonical class.
    groups = defaultdict(Counter)
    for q in range(1, 2048, 2):
        inv = pow(q, -1, 65536)
        for p in range(1, 2048, 2):
            if gcd(p, q) != 1:
                continue
            r = p*inv % 65536
            groups[min(r, 65536-r)][r > 32768] += 1
    sizes = Counter(sum(c.values()) for c in groups.values())
    require(len(groups) == 16315 and sum(k*v for k, v in sizes.items()) == 850105)
    require(max(sizes) == 120 and sizes[120] == 2)
    same = sum(n*(n-1)//2 for c in groups.values() for n in c.values())
    opposite = sum(c[False]*c[True] for c in groups.values())
    require((same, opposite) == (10985044, 11087846))
    require(groups[85] == {False: 25, True: 25})
    print(len(groups), "scores with", same, "same and", opposite, "opposite ties")
    return groups


def rankings(groups):
    for model, rank, r, size in (("entry", 21, 257, 54), ("column", 26, 8197, 103)):
        lo, _ = masses(12, model)
        hi, _ = masses(16, model)
        score = {p: Fraction(hi[p], lo[key(p, 1, 4096)]) for p in hi}
        require(len(set(score.values())) == 16384)
        order = sorted(groups, key=score.get, reverse=True)
        require(order[rank-1] == 85 and order[12] == r)
        require(sum(groups[r].values()) == size)
        if model == "column":
            require(order[12:16] == [8197, 24571, 8187, 24581])
            require(sum(sum(groups[p].values()) for p in order[12:16]) == 410)
            for p in order[12:16]:
                require(key(p, 1, 16384) in (8197, 8187))
                require(any((s*p-5) % 16384 == 8192 for s in (1, -1)))
        print(model, "first 24", [(p, sum(groups[p].values())) for p in order[:24]])
        print("rank of 85", rank)


def centers():
    count = sum(transitions((1 << c)+s) for c in range(7, 12) for s in (-1, 1))
    require(count == 31784 and count//8 * 4656 == 18498288)
    lower, cap = Fraction(49643, 2000), Fraction(248212, 10000)
    require(Fraction(24820324, 10**6) < cap < lower < Fraction(422, 17))
    require(lower/cap == Fraction(248215, 248212))
    require((4*49643+256*2000)*160**2*(5*10**9) < 2**67)
    require(248212*40000000 + 10000*16*(9*40000000+8) < 2**46)
    require(43*1582*1583//2 == 53842579)
    print(count, "full target branches")


if __name__ == "__main__":
    rankings(census())
    centers()
