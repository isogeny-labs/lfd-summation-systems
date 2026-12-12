"""Exact sample checks for translation-gauges.md, Python 3.10+."""
from fractions import Fraction as F
from itertools import product


def exponents():
    checks = 0
    for tau in (F(1, 54), F(1, 100), F(1, 1000)):
        for beta in (0, tau/3, 9*tau/10):
            p = tau-beta
            # With R = T d^(1/p), radius = R^(-1+2p) d^-2.
            d_power = (-1+2*p)/p-2
            assert d_power == -1/p and 1+p*d_power == 0
            assert p*(1-2*p) > 0 and 1/p-1 > 1
            assert (1/p-1)*p == 1-p
            checks += 1
    print("exponent checks", checks)


def periodic_mass(a, b, q, shift, mass):
    # Periodic set with cells of length 1/q and occupied fraction mass.
    def primitive(t):
        t = (t-shift)*q
        return (t//1*mass+min(t % 1, mass))/q
    return primitive(b)-primitive(a)


def grids():
    checks = 0
    for m, n, u, v, x in product(
            (1, 2, 3, 5, 8, 13), (3, 5, 8, 13, 21, 34),
            (F(1, 13), F(2, 3), F(1)),
            (F(1, 7), F(3, 5), F(1)), (F(0), F(-7, 31), F(2, 5))):
        if m >= n:
            continue
        overlap = F(0)
        for k in range(m):
            a, b = F(k, m), (k+u)/m
            value = periodic_mass(a, b, n, x, v)
            assert 0 <= value <= b-a
            assert abs(value-(b-a)*v) <= 2*v/n
            overlap += value
        assert abs(overlap-u*v) <= 2*m*v/n
        checks += 1
    print("periodic overlap checks", checks)


def convergents():
    checks = 0
    for power, f in product((54, 100, 125), (1, 3, 17)):
        q, prev = 37, 11
        nxt = q**(power-1)*f+prev
        upper = F(q**(power-1), nxt)
        lower = F(q**(power-1), nxt+q)
        assert 1/(f+F(2, q**(power-2))) < lower < upper < F(1, f)
        checks += 1
    print("continued fraction checks", checks)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    exponents()
    grids()
    convergents()
