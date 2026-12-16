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
        ranks = tuple(order.index(p)+1 for p in (31, 33))
        require(ranks == ((28, 33) if model == "entry" else (32, 37)))
        require(groups[31] == {False: 1} and groups[33] == {False: 32, True: 31})
        print(model, "ranks of 31 and 33", ranks)
        if model == "column":
            require(order[12:16] == [8197, 24571, 8187, 24581])
            require(sum(sum(groups[p].values()) for p in order[12:16]) == 410)
            for p in order[12:16]:
                require(key(p, 1, 16384) == 8187)
                require(any((s*p-5) % 16384 == 8192 for s in (1, -1)))
        print(model, "first 24", [(p, sum(groups[p].values())) for p in order[:24]])
        print("rank of 85", rank)


def deviations(groups):
    # For each odd denominator reconstruct the unique signed numerator
    # in the centered interval with the specified ratio modulo 65536.
    expected = {
        257: (1, 23, 14, 8, 8), 255: (1, 31, 14, 8, 0),
        127: (1, 26, 16, 0, 0), 129: (1, 26, 16, 16, 0),
        85: (1, 25, 24, 0, 0),
    }
    total = 0
    for center, counts in expected.items():
        signs, delays = Counter(), Counter()
        for q in range(1, 2048, 2):
            signed = (center*q+32768) % 65536 - 32768
            if abs(signed) > 2047 or gcd(signed, q) != 1:
                continue
            signs[signed < 0] += 1
            diff = center*q - signed
            if diff == 0:
                require((signed, q) == (center, 1))
                delays[0] += 1
            else:
                delay = (diff & -diff).bit_length()-1
                require(16 <= delay <= 19 and (diff >> delay) % 2 == 1)
                delays[delay] += 1
        require(signs == groups[center])
        require(tuple(delays[c] for c in (0, 16, 17, 18, 19)) == counts)
        total += sum(counts)
    require(total == 260)
    print(total, "pairs in five classes, including five exact centers")


def restricted_counts(groups):
    from check_thirteenth_partition import partition

    table = partition()
    pending = Counter()
    for r, signs in groups.items():
        kind, p, q, m = table[r % 4096]
        if kind == "pending":
            pending[p, q] += sum(signs.values())
    for p, q in list(pending):
        # Each exact center occurs as one reduced pair.
        require(gcd(p, q) == 1 and max(p, q) <= 2047)
        require(table[p*pow(q, -1, 4096) % 4096][1:3] == (p, q))
        pending[p, q] -= 1
    require(pending == {(1, 1): 1024})
    require(850105-sum(pending.values()) == 849081)
    delays = Counter()
    for p in range(1, 2048, 2):
        q = 2048-p
        require(gcd(p, q) == 1 and table[p*pow(q, -1, 4096) % 4096][0] == "pending")
        center, signed = (2047, p) if q % 4 == 1 else (2049, -p)
        diff = center*q-signed
        require(diff == 2048*(q+1 if signed < 0 else q-1))
        require(signed*pow(q, -1, 8192) % 8192 == center)
        if diff == 0:
            require((p, q) == (2047, 1))
        else:
            c = (diff & -diff).bit_length()-1
            require(c >= 13)
            delays[center, c] += 1
    expected = {(p, c): 1 << (21-c) for p in (2047, 2049) for c in range(13, 22)}
    expected[2049, 22] = 1
    require(delays == expected and sum(delays.values()) == 1023)
    require(849081 + 1 + sum(delays.values()) == 850105)
    print("849081 pairs before endpoint lift, 1 center and 1023 deviations, 850105 total")


def centers():
    count = sum(transitions((1 << c)+s) for c in range(7, 12) for s in (-1, 1))
    require(count == 31784 and count//8 * 4656 == 18498288)
    further = [2049]+[(1 << c)+s for c in range(12, 15) for s in (-1, 1)]
    extra = sum(transitions(p) for p in further)
    require(extra == 237600 and extra//8 * 4656 == 138283200)
    lower, cap = Fraction(49643, 2000), Fraction(248212, 10000)
    require(Fraction(24820324, 10**6) < cap < lower < Fraction(422, 17))
    require(transitions(13) == 56 and 7*4656 == 32592)
    require(cap < Fraction(695, 28) < lower)
    require(lower/cap == Fraction(248215, 248212))
    require((4*49643+256*2000)*160**2*(5*10**9) < 2**67)
    require(248212*40000000 + 10000*16*(9*40000000+8) < 2**46)
    require(43*1582*1583//2 == 53842579)
    print(count, "original and", extra, "additional full target branches")


if __name__ == "__main__":
    groups = census()
    restricted_counts(groups)
    rankings(groups)
    deviations(groups)
    centers()
