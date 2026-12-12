"""Directed certificates for lower-recurrence.md. Python 3.10+."""
from fractions import Fraction as F

from verify_finite_lower_edge import anchor, level
from verify_maximizer import B, hull
from verify_minima import DATA, HALF, TINY, box


def coefficients(b, l, row):
    d, p, slope, C, tie = level(b, l, row)
    rho, y, left, right, _ = row
    r, x = box(rho, TINY), box(y, TINY)
    a = anchor(HALF*r, x, left)[0]
    c = -anchor(HALF*r, r*x, right)[0]
    t0, tp, tm = (tie(n)[0] for n in (0, 1, -1))
    linear = (tp-tm)*HALF
    quad = (tp+tm)*HALF-t0
    assert quad.lo > 0

    def time(n):
        return t0+n*(linear+quad*n)
    return d, p, slope, C, a, c, time


def cover(b, eta, low, high, chain=1, count=256):
    i, _, _, first, second = DATA[b]
    di, pi, alpha, Ci, ai, ci, ti = coefficients(b, i, first)
    dj, pj, neg, Cj, aj, cj, tj = coefficients(b, i-1, second)
    gamma = -neg
    z = (Cj-Ci)*(alpha+gamma).inv()
    assert 0 < low and high < b**(2*chain)*low
    for k in range(count):
        t = hull(F(k, count), F(k+1, count))
        dz = eta*(t*alpha.inv()-(1-t)*gamma.inv())
        ni = (z+dz-pi)*di.inv()
        nj = (z+dz-pj)*dj.inv()
        ei, ej = eta-alpha*dz, eta+gamma*dz
        center = tj(nj)-ti(ni)
        lo = center-ej*cj.inv()-ei*ai.inv()
        hi = center+ej*aj.inv()+ei*ci.inv()
        if not k:
            m, M = lo.lo, hi.hi
        m, M = min(m, lo.lo), max(M, hi.hi)
    assert low*B < m <= M < high*B
    print("ratio", b, "eta", eta, "range", low, high, "boxes", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cover(2, F(".0002"), F(".09"), F(".34"))
    cover(4, F(".00025"), F(".028"), F(".33"))
    for b in (2, 4):
        cover(b, F(".0003"), F(".008"), F(".40"), chain=3)
