"""Exact finite checks for Full spectrum with two lower thresholds."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")

DELTA = Q(1, 2000)
LEFT, RIGHT = Q(1, 4), Q(3, 4)


def dist(x):
    return abs(x-round(x))


def uncovered(n):
    # Test H(x)=x^2 and q0=1/7. Thus JH(k/J)=7k^2/(7j+1).
    cuts = []
    for q in range(1, n//16):
        for a in range(q+1):
            point, radius = Q(a, q), Q(1, q*n)
            cuts.append((point-radius, point+radius))
    checked = bad = 0
    radius = Q(9, n*n)
    for j in range(n, 2*n+1):
        d = 7*j+1
        low = -(-((LEFT-radius)*d/7)//1)
        high = ((RIGHT+radius)*d/7)//1
        for k in range(low, high+1):
            checked += 1
            r = (7*k*k) % d
            if 2000*min(r, d-r) < d:
                point = Q(7*k, d)
                assert dist(Q(d, 7)*point**2) < DELTA
                cuts.append((point-radius, point+radius))
                bad += 1
    # Sweep sorted endpoints and measure the exact complement in V.
    edge, length = LEFT, Q(0)
    for lo, hi in sorted(cuts):
        if lo > RIGHT:
            break
        if lo > edge:
            length += lo-edge
        edge = max(edge, hi)
    length += max(Q(0), RIGHT-edge)
    assert (RIGHT-LEFT)/4 < length <= RIGHT-LEFT
    print("N", n, "tested", checked, "bad", bad,
          "surviving fraction per mille (floor)", length*2000//1)


def grid_seeds():
    count = 0
    for n in (128, 256, 512):
        for i in range(251, 750):
            x = Q(i, 1000)
            if any(dist(q*x) <= Q(1, n) for q in range(1, n//16)):
                continue
            m = next(m for m in range(1, n+1) if dist(m*x) <= Q(1, n))
            a = round(m*x)
            common = gcd(m, a)
            q, a = m//common, a//common
            assert n//16 <= q <= n and abs(q*x-a) <= Q(1, n)
            l = round(-q*(n+Q(1, 7))*x)*pow(a, -1, q) % q
            j = n+l
            J = j+Q(1, 7)
            k = round(J*x)
            assert n <= j <= 2*n and abs(J*x-k) <= Q(9, n)
            assert abs(x-k/J) <= Q(9, n*n)
            if dist(J*(k/J)**2) >= DELTA:
                count += 1
    assert count > 0
    print("Dirichlet witnesses passing both tests", count)


def perturbations():
    count = 0
    for j in (2**18, 2**19, 2**20):
        J = j+Q(1, 7)
        for i in range(251, 750):
            point = round(J*Q(i, 1000))/J
            base = J*point**2
            if dist(base) < DELTA:
                continue
            for sign, shift in product((-1, 1), repeat=2):
                perturbed = (J+Q(sign, j))*(point+Q(shift, j*j))**2
                assert abs(perturbed-base) <= Q(4, j)
                assert dist(perturbed) >= DELTA/2
                count += 1
    assert count > 0
    print("perturbed threshold tests", count)


if __name__ == "__main__":
    assert 54*DELTA < Q(1, 4)
    for size in (128, 256, 512, 1024):
        uncovered(size)
    grid_seeds()
    perturbations()
