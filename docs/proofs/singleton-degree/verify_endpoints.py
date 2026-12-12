"""Finite checks for endpoints.md, Python 3.10+ with assertions enabled."""
from fractions import Fraction as Q


BANDS = [(2, Q("1.0995"), Q("1.142")), (4, Q("1.08"), Q("1.1622"))]


def rate(rho, n):
    y = rho-1
    assert 0 < y < 1
    return sum((-y)**j/(j*(j-1)) for j in range(2, n+1))


def bands():
    for b, r, s in BANDS:
        assert rate(s, 15) > b*rate(r, 16) > 0
        print("ratio", b, "rate band certified")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    bands()
