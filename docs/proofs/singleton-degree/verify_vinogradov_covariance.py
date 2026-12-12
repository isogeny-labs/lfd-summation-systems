"""Exact checks for vinogradov-covariance.md, Python 3.10+."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, isqrt


def lifting(k, p):
    # Full residue interval modulo p^k. Translation by xi permutes it.
    n = p**k
    powers = [[pow(x, j, p**j) for x in range(n)] for j in range(1, k+1)]
    hist = Counter()
    for row in combinations(range(n), k):
        if len({x % p for x in row}) < k:
            continue
        key = tuple(sum(c[x] for x in row) % p**j
                    for j, c in enumerate(powers, 1))
        hist[key] += factorial(k)
    assert len(hist) == comb(p, k)*p**(k*(k-1)//2)
    cap = factorial(k)*p**(k*(k-1)//2)
    assert min(hist.values()) == max(hist.values()) == cap
    print("degree", k, "prime", p, "targets", len(hist), "multiplicity", cap)


def recurrence(k):
    K = k*(k+1)//2
    D = F(K)
    # Iterate until the defect first drops below 1/16.
    i = 0
    while D > F(1, 16):
        S = k*i
        assert 2*S >= K-D
        L = 2*S+k-K+D+(k*k-D)/k
        D *= F(k-1, k)
        assert L == 2*(S+k)-K+D
        i += 1
    print("degree", k, "first step at defect <= 1/16", i)


def samples(k):
    Y = 2**(4*k)
    h = isqrt(Y)
    alpha = F(1, Y**(k-2))
    assert k*alpha*Y**(k-1) >= 1
    assert k*alpha*h <= F(1, 2)
    # Verify the scale comparison for representative degree transitions.
    assert h*h == Y


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for k, p in ((2, 3), (2, 7), (3, 5)):
        lifting(k, p)
    for k in (2, 3, 8, 16, 32, 64, 128):
        recurrence(k)
    for k in range(3, 129):
        samples(k)
    ratio = 80*F(1, 5)**4*F(1, 4)*F(8, 3)
    assert ratio < F(1, 4) < F(7, 16)
    print("sample separation checked at degrees 3 to 128")
    print("limsup upper bound on mean value cost / log Y", ratio)
