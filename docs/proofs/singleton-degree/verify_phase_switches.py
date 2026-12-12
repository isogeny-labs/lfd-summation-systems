"""Rational checks for the far edge, the integrated bound and the index expansion."""
from fractions import Fraction as F
from math import isqrt

GRID = 10**80


def root(x):
    assert x >= 0
    n = isqrt(x.numerator * GRID**2 // x.denominator)
    return F(n, GRID), F(n+1, GRID)


def height(a, b, w):
    # f(a+b+w) for w>=0
    lo = hi = F(0)
    for x, sign in ((a+b+w, 1), (a+w, -1), (b+w, -1), (w, 1)):
        l, r = root(x)
        lo += x*(l if sign > 0 else r)*sign
        hi += x*(r if sign > 0 else l)*sign
    return lo, hi


def inverse():
    count = 0
    a = F(1)
    for i in range(1, 65):
        b = F(i)
        fl, fr = height(a, b, F(0))
        sl = F(3, 2)*(1+root(b)[0]-root(a+b)[1])
        sr = F(3, 2)*(1+root(b)[1]-root(a+b)[0])
        assert fl > 0 and sl > 0
        al, ar = fl/sr, fr/sl
        kl, kr = al*root(al)[0]/sr, ar*root(ar)[1]/sl
        for power in (16, 20, 24):
            v = F(1, 10**(power//2))
            u = v*v
            low = al*u + F(999, 1000)*kl*v**3
            high = ar*u + F(1001, 1000)*kr*v**3
            # The target lies between f(c)*(1-u) and f(c)*(1-u+u^2/2).
            assert height(a, b, low)[0] > fr*(1-u+u*u/2)
            assert height(a, b, high)[1] < fl*(1-u)
            count += 1
    print("inverse brackets", count)


def curvature():
    # Cross the singularity or start strictly to its right, with square endpoints.
    count = 0
    for a in range(-32, 33):
        for b in range(max(a+1, 1), 65):
            u, v = a*abs(a), b*b
            integral = 2*(b-max(0, a))
            assert integral**2 <= 4*(v-u)
            if a > 0:
                assert integral*a <= v-u
            count += 1
    print("curvature integral tests", count)


def reversion():
    # D*p = t+C*p^2 with D=j+u0+lambda*t. Substitute p=t/D+C*t^2/D^3.
    count = 0
    for j in range(1, 81):
        for t in (F(1, 7), F(2), F(23, 8)):
            for c in (F(-3, 4), F(0), F(1, 5)):
                d = j+F(1, 8)+F(2, 3)*t
                p = t/d+c*t*t/d**3
                assert d*p-t-c*p*p == -2*c**2*t**3/d**4-c**3*t**4/d**6
                count += 1
    print("index reversion tests", count)


if __name__ == "__main__":
    inverse()
    curvature()
    reversion()
