"""Exact finite ranks 22–25 from the first saturated box onward."""

from collections import Counter
from math import gcd

from check_eleventh_alias import key, masses, require
from check_nineteenth import LIMIT, M
from check_restricted18 import SPLIT
from check_thirteenth_partition import DELAYED


N = LIMIT + 2

# Rows in decreasing score order. Each gives the key, signed center,
# positive and negative counts at N, and the delay for noncentral keys.
# None means that the key itself is the center.
ROWS = {
    "entry": ((32751, -17, 1602, 1603, 15),
              (8195, 3, 1753, 1635, 13),
              (24573, -3, 1635, 1752, 13),
              (8189, -3, 1636, 1752, 13)),
    "column": ((32747, -21, 1558, 1556, 15),
               (15, 15, 1457, 1458, None),
               (32753, -15, 1815, 1815, 15),
               (17, 17, 1768, 1767, None)),
}

# (positive, negative) by delay. Zero denotes exact equality.
HISTOGRAMS = {
    15: {0: (1, 0), 16: (910, 911), 17: (546, 546), 18: (0, 1)},
    17: {0: (1, 0), 16: (803, 803), 17: (482, 482), 18: (482, 482)},
}


def saturation(m):
    """Construct a reduced pair for every key at width m."""
    modulus = 1 << m
    h = modulus//4
    # The last key 2h-1 forces x+q divisible by 2h, where x is
    # the signed numerator. Through h only odds up to h-1 occur.
    # This would force x=-q, giving -1 instead of 2h-1 modulo 4h.
    last = 2*h-1
    require(h % 2 == 0 and 2*(h-1) < 2*h)
    require((last+1) % (2*h) == 0 and (last+1) % modulus != 0)
    for r in range(1, 2*h, 2):
        if r <= h+1:
            x, q = r, 1
        else:
            d = 2*h-r
            q = ((h-1+d-1)//d) | 1
            require(1 <= q <= h-1 and h-1 <= q*d < h-1+2*d)
            x = 2*h-q*d
        require(1 <= abs(x) <= h+1 and gcd(x, q) == 1)
        require((x-r*q) % modulus == 0 and key(abs(x), q, modulus) == r)


def finite_bound(center, minimum):
    """Use previously verified delayed bounds, in millionths."""
    p = abs(center)
    if p == 17:
        modulus, bound, _ = SPLIT[p]
        # The first split covers delay 8, the later bound needs j>8.
        require(modulus == 256 and minimum > 8 and bound == 24805303)
        return bound
    if p == 3:
        require(minimum > 9)
        return 24812457  # check_three22.cpp
    require(minimum > 8)
    bound = DELAYED[p, 1, 8]
    require(bound == {15: 24812264, 21: 24813341}[p])
    return bound


def valuation(x):
    require(x != 0)
    return (x & -x).bit_length()-1


def orientations(r, t, positive, negative, delay):
    # Enumerate by numerator, in the opposite direction from the
    # denominator loop in check_nineteenth. Each sign fixes q modulo M.
    hist = Counter()
    inverse = pow(r, -1, M)
    for p in range(1, N+1, 2):
        for x in (p, -p):
            q = x*inverse % M
            if q > N or gcd(p, q) != 1:
                continue
            require(key(p, q, M) == r and (x-r*q) % M == 0)
            delta = x-t*q
            if delta == 0:
                require((x, q) == (t, 1))
            hist[valuation(delta) if delta else 0, x < 0] += 1
    expected = {delay: (positive, negative)} if delay else HISTOGRAMS[r]
    require(hist == Counter({(j, sign): n for j, pair in expected.items()
                             for sign, n in enumerate(pair) if n}))
    require(tuple(sum(pair[s] for pair in expected.values()) for s in (0, 1))
            == (positive, negative))

    # For any larger box, x-tq=(r-t)q+M*k with q odd. If r!=t
    # the first summand fixes the exact valuation below 16. Otherwise
    # nonzero differences have valuation at least 16 and all such
    # delays occur as the box grows, by x=t±2^j with q=1.
    if r != t:
        require(valuation(r-t) == delay < 16)
        return finite_bound(t, delay)
    require(delay is None and t in (15, 17))
    for j in range(16, 33):
        for sign in (-1, 1):
            x = t + sign*(1 << j)
            require(x % M == r and valuation(x-t) == j)
    return finite_bound(t, 16)


# For each possible signed key list the two saturated ranks and,
# where needed, the ranks when the positive center first occurs.
PROJECTION = {
    511: ((159, 371), (80, 221)),
    4095: ((101, 70), (88, 57)),
    4097: ((103, 69), (94, 60)),
    8191: ((8, 8), None),
    8193: ((7, 10), None),
    16383: ((5, 6), None),
    16385: ((6, 5), None),
    32767: ((2, 2), None),
    1: ((1, 1), None),
}


def small_boxes():
    # Cancelling any common odd divisor preserves a key.
    boxes = {}
    for n, expected in ((511, 15441), (4095, 16365), (4097, 16371)):
        found = set()
        for q in range(1, n+1, 2):
            inv = pow(q, -1, M)
            for p in range(1, n+1, 2):
                s = p*inv % M
                found.add(min(s, M-s))
        require(len(found) == expected and n in found)
        boxes[n] = found
    return boxes


def projection(model, hi, den, boxes):
    slot = int(model == "column")
    centers = (2**c+s for c in range(12, 16) for s in (-1, 1))
    possible = {key(p, 1, M) for p in centers} | {511, 1}
    require(possible == set(PROJECTION))
    for r, (full, first) in PROJECTION.items():
        better = {s for s in hi if hi[s]*den[r] > hi[r]*den[s]}
        require(len(better)+1 == full[slot])
        if first:
            require(len(better & boxes[r])+1 == first[slot])
            require(first[slot] >= 57)
        else:
            require(full[slot] <= 10)
    print(model, "all possible rank-22 keys lie outside ranks 11 through 56")


def check():
    require(M == 65536 and N == M//4+1)
    for m in range(3, 17):
        saturation(m)
    print("All", M//4, "keys represented at", N)
    boxes = small_boxes()
    for model, rows in ROWS.items():
        lo, _ = masses(12, model)
        hi, _ = masses(16, model)
        den = {r: lo[key(r, 1, 4096)] for r in hi}
        require(set(hi) == set(range(1, M//2, 2)) and min(den.values()) > 0)
        common = {r: gcd(hi[r], den[r]) for r in hi}
        require(len({(hi[r]//common[r], den[r]//common[r]) for r in hi}) == M//4)
        projection(model, hi, den, boxes)
        # Independently rank each key by integer cross multiplication.
        # The omitted normalization factor is common to the model.
        for rank, (r, t, a, b, delay) in enumerate(rows, 22):
            differences = [hi[s]*den[r] - hi[r]*den[s] for s in hi]
            require(differences.count(0) == 1)
            require(sum(d > 0 for d in differences) == rank-1)
            bound = orientations(r, t, a, b, delay)
            print(model, rank, r, (a, b), "center", t, "delay", delay or ">=16 or exact",
                  "finite cap in millionths", bound)


if __name__ == "__main__":
    check()
