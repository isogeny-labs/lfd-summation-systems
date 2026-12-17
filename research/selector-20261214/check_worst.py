"""Exhaustive maxima and independent verification of cyclic witnesses."""

from collections import Counter

from check_stages import polys
from check_transfer import require
from stage_depth import DepthLaw
from stage_worst import witness, worst_onset


def verify(q, d, s):
    k = worst_onset(q, d, s)
    modulus, exponents = witness(q, d, s)
    roots = Counter(exponents)
    require(len(exponents) == d and all(0 <= x < modulus for x in roots), "degree")
    require(Counter(q * x % modulus for x in exponents) == roots, "Frobenius")
    ranks = []
    # At a collision, use the largest multiplicity, never their sum.
    for _ in range(k + 3):
        ranks.append(sum(roots.values()))
        nxt = Counter()
        for x, multiplicity in roots.items():
            y = 2 * x % modulus
            nxt[y] = max(nxt[y], multiplicity)
        roots = nxt
    if k == s + 1:
        return

    # Verify sharpness directly via prices. Each witness consists either
    # entirely of simple grid roots or has at most one distinct grid root here.
    def price(t):
        grid = [x for x in set(exponents) if (x << t) % modulus == 0]
        if len(grid) == d:
            return sum(min(1 << (t - i - 1), ranks[i]) for i in range(s + 1, t))
        # A single leftover 1 can be optional. A singleton cannot improve
        # the no-omission score by rank subadditivity (all caps >= 1).
        require(len(grid) <= 1, "unexpected grid split")
        return 1 + sum(min(1 << (t - i), ranks[i]) for i in range(s + 1, t))

    require(price(k + 1) - price(k) == ranks[-1], "slope")
    require(price(k) - price(k - 1) != ranks[-1], (q, d, s, k))


def main():
    pivots = maxima = examples = 0
    for q, limit in [(3, 8), (5, 6), (7, 5), (11, 3), (13, 3), (17, 3), (19, 2)]:
        for d in range(1, limit + 1):
            w = (d - 1).bit_length()
            actual = [0] * 6
            for f in polys(d, q):
                law = DepthLaw({**f, d: 1}, q)
                pivots += 1
                for i in range(6):
                    actual[i] = max(actual[i], law.onset(w + i))
            for i, value in enumerate(actual):
                require(value == worst_onset(q, d, w + i), (q, d, w + i, value))
                maxima += 1
    print("monic pivots", pivots, "maxima", maxima)
    for q in [
        3,
        5,
        7,
        9,
        11,
        13,
        17,
        19,
        23,
        25,
        27,
        31,
        41,
        49,
        73,
        81,
        97,
        127,
        193,
        257,
        7681,
    ]:
        for d in range(1, 101):
            for s in range((d - 1).bit_length(), (d - 1).bit_length() + 5):
                verify(q, d, s)
                examples += 1
    print("cyclic witnesses", examples)


if __name__ == "__main__":
    main()
