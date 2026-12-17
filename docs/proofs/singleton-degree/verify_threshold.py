"""Exact checks of the pooled identities in threshold.md. Python 3.10+."""
from collections import Counter, defaultdict
from fractions import Fraction as Rat
from itertools import combinations_with_replacement, product
from math import comb, factorial, prod
from verify_abundance import Field
from verify_conditioned import labels
from verify_frobenius import powers
from verify_ordered import curves
from verify_two import complete


def reference(k, trace, b):
    # Keep each vector with total at most b. Collapse the tail to None.
    # A probability is a polynomial u + v*t with t = exp(-k/2).
    rates = {}
    for i in range(k):
        for x, y in combinations_with_replacement(range(4), 2):
            if (x ^ y) & 1 == trace:
                rates[(i, x, y)] = Rat(1 + (x != y), 16)
    assert sum(rates.values()) == Rat(k, 2)
    ref = {}
    for l in range(b+1):
        subtotal = 0
        for vec in combinations_with_replacement(rates, l):
            counts = Counter(vec)
            w = prod((rates[j]**r / factorial(r) for j, r in counts.items()), start=Rat(1))
            assert w <= Rat(1, 8)**l
            ref[vec] = (0, w)
            subtotal += w
        assert subtotal == Rat(k, 2)**l / factorial(l)
    assert len(ref) == comb(len(rates)+b, b) <= comb(k*10+b, b)
    ref[None] = (1, -sum(v for _, v in ref.values()))
    # At b=2 every denominator divides 2!*16^2. Keep integer coefficients.
    scale = factorial(b)*16**b
    assert all((w*scale).denominator == 1 for _, w in ref.values())
    coeff = {v: (u*scale, int(w*scale)) for v, (u, w) in ref.items()}
    norm = (sum(u*u for u, w in coeff.values()),
            sum(2*u*w for u, w in coeff.values()),
            sum(w*w for u, w in coeff.values()))
    return scale, coeff, norm


def pool(sample, model):
    # Compare the coefficients of 1,t,t^2 by the histogram and two-draw routes.
    scale, ref, norm = model
    L = len(sample)
    hist = Counter(sample)
    assert hist.keys() <= ref.keys()
    assert 1 <= len(hist) <= L
    # Scale both sides by (L*scale)^2 and sum the squared differences.
    left = [0, 0, 0]
    for v, (u, w) in ref.items():
        const, slope = hist[v]*scale-L*u, -L*w
        left[0] += const**2
        left[1] += 2*const*slope
        left[2] += slope**2
    matches = sum(x == y for x, y in product(sample, repeat=2))
    right = [L*L*t for t in norm]
    right[0] += matches*scale**2
    for j in (0, 1):
        right[j] -= 2*L*scale*sum(ref[v][j] for v in sample)
    assert left == right
    return matches, hist[None]


def empirical():
    F = Field(0x43)
    data = curves(F, 1, 0)
    H, T = labels(F, 16), labels(F, 2)
    powers2 = powers(F, 1)
    _, spaces = complete(F, [1])
    hits = {c for c, pts in data.items() if any(x in (0, 1) and y in (0, 1) for x, y in pts)}
    assert hits == {1}
    good = [c for c in data if len({row[c] for row in powers2}) == F.n]
    assert len(good) == 18
    b = 2
    for k in (1, 2, 3):
        shifts = {c: tuple(row[c] for row in powers2[:k]) for c in good}
        cells = defaultdict(list)
        for c, targets in shifts.items():
            assert hits.isdisjoint(targets) and len(set(targets)) == k
            cells[tuple(T[x] for x in targets)].append(c)
        refs = [reference(k, t, b) for t in (0, 1)]
        comparisons = overlaps = pooled = matches = tails = 0
        for pattern, starts in cells.items():
            assert len({z & 1 for z in pattern}) == 1
            ref = refs[pattern[0] & 1]
            pairs = len(starts)**2
            shared = sum(not set(shifts[c]).isdisjoint(shifts[d]) for c, d in product(starts, repeat=2))
            assert shared <= k*k*len(starts)
            comparisons += pairs
            overlaps += shared
            for U in spaces:
                sample = []
                for c in starts:
                    obs = [(i, min(H[x], H[y]), max(H[x], H[y]))
                           for i, target in enumerate(shifts[c]) for x, y in data[target]
                           if x < y and x in U and y in U]
                    sample.append(tuple(sorted(obs)) if len(obs) <= b else None)
                same, tail = pool(sample, ref)
                pooled += 1
                matches += same
                tails += tail
        print("shifts", k, "cells", len(cells), "pairs", comparisons, "overlap", overlaps,
              "histograms", pooled, "matches", matches, "tail entries", tails)


def exponent_checks():
    # Check sufficient elementary exponent inequalities with exact arithmetic.
    # These are illustrative numerical inputs, not assertions about tower levels.
    for power in (128, 192, 256):
        n = 1 << power
        a = 1 << (power//40)
        k = n//(4*a)
        h = n//16
        g = n//2-a*k-h
        ceiling = (4*a*k+g+8*a-1)//(8*a)
        assert ceiling == -(-(Rat(k, 2)+Rat(g, 8*a))//1)
        assert 2*ceiling >= k and Rat(k, 2)+Rat(g, 8*a) <= Rat(n, a)
        # e(1+kp/b) <= 3(1+2p) <= 2^(2a+5).
        p = (1 << (a+1))*((1 << (a+1))+1)//2
        assert 3*(1+2*p) <= 1 << (2*a+5)
        assert (2*a+5)*ceiling <= a*k+Rat(g, 4)+5*Rat(n, a)+2*a+5
        for delta in (Rat(1, 10), Rat(1, 4), Rat(49, 100)):
            for log_L in (0, n//2, n-h, n):
                threshold = -(-((log_L+delta*n)/a)//1)
                assert (1-delta/2)*a*threshold-log_L >= delta*n/4
    print("exponent examples", 3, "support comparisons", 36)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    empirical()
    exponent_checks()
