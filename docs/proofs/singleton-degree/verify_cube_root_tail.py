"""Directed constants for cube-root-tail.md, Python 3.10+."""
from math import isqrt
from fractions import Fraction as F

from verify_averaged_variance import DATA, TINY, box, bracket, rate, refine, slopes
from verify_critical_covariance import ends
from verify_maximizer import B, I, as_interval
from verify_microscopic_edge import report
from verify_prescribed_covariance import derivatives
from verify_switches import small_log


def sqrt_interval(v):
    assert v.lo >= 0
    return I(isqrt(v.lo*B), isqrt(v.hi*B)+1)


def power(v):
    if v.hi <= 0:
        return as_interval(0)
    assert v.lo > 0
    return v*sqrt_interval(v)


def check(b):
    print("ratio", b)
    i, _, _, first, second = DATA[b]
    vec = [box(x, TINY) for row in (first, second) for x in row[:2]]
    for _ in range(3):
        vec = refine(b, vec)
    r, y, s, z = vec
    u = b**i*rate(r)
    v, f2, _ = derivatives(b, i, r)
    w, g2, _ = derivatives(b, i-1, s)
    sigma = w*v.inv()
    bracket(sigma, 10**16)
    K = g2-sigma*f2
    alpha, wi = slopes(b, i, r, y, first)
    neg, wj = slopes(b, i-1, s, z, second)
    gamma = -neg
    a, c = ends(r, y, first)
    d, f = ends(s, z, second)
    for diff in (c-a-wi, f-d-wj):
        assert diff.lo <= 0 <= diff.hi
    omega = (u*(1 if b == 2 else 2)*small_log(as_interval(2))).inv()
    volume = omega*wi*wj*(alpha+gamma)*(alpha+gamma)*(alpha+gamma)
    volume *= (6*alpha*alpha*gamma*gamma).inv()
    coeff = omega*sqrt_interval(2*K.inv())
    central = coeff*F(4, 3)*sigma.inv()*(
        power(f-sigma*a)-power(f-sigma*c)-power(d-sigma*a)+power(d-sigma*c))
    bound = 2*coeff*wi*sqrt_interval(wj)
    assert central.lo > 0 and central.hi < bound.lo
    report("c_b", volume, 6)
    report("Q times center correction", central, 7)
    report("Q times uniform majorant", bound, 7)
    report("upper support endpoint", f-sigma*a, 8)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for b in (2, 4):
        check(b)
