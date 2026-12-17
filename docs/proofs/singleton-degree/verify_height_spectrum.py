"""Exact arithmetic examples for height-spectrum.md, Python 3.10+."""
from fractions import Fraction as F
from itertools import product


def scale():
    count = 0
    for a, h, t in product((54, 55, 100), (F(1, 2), F(1), F(3)), (1, 2, 7)):
        p = F(1, a)
        alpha = 1-2*p
        T = h**a * t**a
        assert h**-2 * T**-1 * (h*t)**2 == h**(-a) * F(t)**(2-a)
        assert 1-2*p/(1-p) >= F(51, 53)
        assert (a-1)*(a-2)-a >= 2702
        assert alpha > 0
        count += 1
    print("scale examples", count)


def truncation():
    # Rational geometric tails model the skipped lengths per profile.
    count = 0
    for ratio, d in product((F(1, 2), F(9, 10), F(19, 20)),
                            (F(1, 3), F(1, 20), F(1, 1000))):
        n = 1
        while ratio**n/(1-ratio) > d/(10000*n):
            n *= 2
        interval = d/(10*n)
        assert ratio**n/(1-ratio) <= interval/1000
        assert d/2 >= 2*n*interval
        count += 1
    print("geometric tail examples", count)


def tolerances():
    # Finite model of nonuniform candidate sets and successive cutoff choices.
    last = 0
    for j in range(1, 81):
        candidates = [last+j*k for k in range(1, j+2)]
        for q in candidates:
            assert last < q <= candidates[-1]
            assert F(1, 4*j) < F(1, 4*j-4) if j > 1 else True
        last = candidates[-1]
    assert F(99, 100)-F(3, 100) >= F(96, 100)
    assert 1-2*F(1, 1000) >= F(99, 100)
    print("successive cutoff examples", j)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    scale()
    truncation()
    tolerances()
