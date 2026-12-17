"""Exact moment and coefficient checks for bilinear-covariance.md. Python 3.10+."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil, floor, prod


def box_sum(M, a):
    def term(d):
        n = (d*a) % 4
        distance = min(n, 4-n)
        return F(2, distance) if distance else 2*M+1
    return sum(term(d) for d in range(-2*M, 2*M+1))


def moment(Y, s, k):
    points = range(1, Y+1)
    powers = {n: tuple(n**j for j in range(1, k+1)) for n in points}
    counts = Counter()
    for row in product(points, repeat=2*s):
        counts[tuple(sum(powers[n][j] for n in row[:s])
                     -sum(powers[n][j] for n in row[s:]) for j in range(k))] += 1
    zero = counts[(0,)*k]
    assert zero == max(counts.values())
    for coeff in product(range(4), repeat=k):
        def phase(v, w):
            return sum(a*x*y for a, x, y in zip(coeff, v, w)) % 4
        bins = Counter(phase(v, w) for v in powers.values() for w in powers.values())
        square = F((bins[0]-bins[2])**2+(bins[1]-bins[3])**2, Y**4)
        expanded = sum(cv*cw*(1, 0, -1, 0)[phase(v, w)]
                       for v, cv in counts.items() for w, cw in counts.items())
        middle = F(expanded, Y**(4*s))
        bound = F(zero, Y**(2*s))**2 * prod(
            box_sum(s*Y**j, a) for j, a in enumerate(coeff, 1))
        assert square**(2*s*s) <= middle and middle**2 <= bound
    print("Y, s, k", Y, s, k, "central count", zero, "phases", 4**k)


def interval():
    tests = 0
    for r in (100, F(403, 4), F(1001, 2), 1000):
        k = ceil(2*r)
        for j in range(49, 101):
            lo, hi = F(j, j-13)*r, F(j, j-17)*r
            assert r < lo < hi < 2*r and hi-lo >= F(r, 25)
            assert floor(hi)-ceil(lo)+1 >= F(k, 100)
            tests += 1
    gain = F(1, 50*100*3)
    defect = F(1, 5*2**16)
    assert gain-defect > F(1, 20000)
    assert 20000*8*16**2 == 40960000
    print("coefficient windows", tests)
    print("saving minus defect", gain-defect)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for args in ((4, 1, 2), (3, 2, 2), (3, 1, 3)):
        moment(*args)
    interval()
