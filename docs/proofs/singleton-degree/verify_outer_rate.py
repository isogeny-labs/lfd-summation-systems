"""Directed checks for outer-rate.md. Python 3.10+, assertions enabled."""
from fractions import Fraction as Q

from verify_comparison import rate
from verify_constants import jet
from verify_density import PRICES
from verify_maximizer import B, as_interval
from verify_minima import DATA


def strip():
    left, right = Q(".54290"), Q(".58696")
    assert rate(2*right).hi < 4*rate(2*left).lo
    assert rate("1.19").hi < 16*rate("1.07").lo
    assert DATA[2][2]-Q("1e-14") > Q(".217150")
    probes = [".3162", ".310", ".30723", ".3055",
              ".3046", ".3041", ".3039", ".3037"]
    for u, direction in [(left, 1), (right, -1)]:
        for h, y in zip(PRICES, probes, strict=True):
            f, fq, fx, *_ = jet(as_interval(u), as_interval(y), h)
            assert (direction*fq).lo > 0
            assert (f+fx*fx).hi < Q(".217137")*B
    print("16 tangent bounds below 0.217137")
    print("rate spans strictly below 4 and 16, respectively")


def minima():
    for b, (i, u, z, first, second) in DATA.items():
        eps = Q("1e-13")
        assert 1 < u-eps < u+eps < b
        assert 2 <= i <= 10
        for j, row in [(i, first), (i-1, second)]:
            r = row[0]
            assert Q("1.07") < r-eps < r+eps < Q("1.19")
            assert rate(r-eps).hi*b**j < u*B < rate(r+eps).lo*b**j
        print("interior scale and roots", b, i, i-1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    strip()
    minima()
