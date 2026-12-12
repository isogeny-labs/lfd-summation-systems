"""Directed certificates for finite-lower-edge.md, Python 3.10+."""
from fractions import Fraction as F

from verify_distribution import slopes
from verify_maximizer import as_interval, branch
from verify_microscopic_edge import report
from verify_minima import DATA, HALF, TINY, active, box, rows_at
from verify_switches import atan_inv, small_log


def anchor(q, x, price):
    _, gq, gx = active(q, x, price)
    gqq = branch(q, x, rows_at(q, x), price)[3]
    H = -HALF*q*q*(gqq+2*gq*(1-q).inv())
    return x*gx, gq, H


def level(b, l, row):
    B = b**l
    rho, y, left, right, _ = row
    r, x = box(rho, TINY), box(y, TINY)
    q = HALF*r
    Z = (1-q).inv()
    a, fq, Hf = anchor(q, x, left)
    neg, gq, Hg = anchor(q, r*x, right)
    c = -neg
    assert a.lo > 0 and c.lo > 0
    log2 = small_log(as_interval(2))
    pi = 16*atan_inv(5)-4*atan_inv(239)
    d = small_log(r)
    p = (small_log(4*x)-2*log2+small_log(2*(1-q))-log2+
         HALF*(small_log(pi*r*F(1, 4))+(B.bit_length()+2)*log2))

    def E(n):
        return ((HALF*n*(n+1)+F(1, 12)+q*q*Z*Z)*r.inv()-HALF*n*Z)*F(1, B)

    def tie(n):
        f = (HALF*fq*n+Hf*r.inv())*F(1, B)-a*E(n)
        g = (HALF*gq*(n-1)+Hg*r.inv())*F(1, B)+c*E(n-1)
        time = (g-f)*(a+c).inv()
        height = (c*f+a*g)*(a+c).inv()
        return time, height

    T, D = tie(0)
    slope = (tie(1)[1]-D)*d.inv()
    diff = slope-slopes(b, l, row)[0]
    assert diff.lo <= 0 <= diff.hi
    intercept = D-slope*p
    print("level", l, "prices", left, right)
    for name, val in [("d", d), ("p", p), ("a", a), ("c", c), ("T(0)", T),
                      ("D(0)", D), ("slope", slope), ("intercept", intercept)]:
        report(name, val, 9)
    return d, p, slope, intercept, tie


def certify(b):
    print("ratio", b)
    i, _, _, first, second = DATA[b]
    di, pi, alpha, Ci, ti = level(b, i, first)
    dj, pj, neg, Cj, tj = level(b, i-1, second)
    gamma = -neg
    assert alpha.lo > 0 and gamma.lo > 0
    z = (Cj-Ci)*(alpha+gamma).inv()
    kappa = (gamma*Ci+alpha*Cj)*(alpha+gamma).inv()
    ni, nj = (z-pi)*di.inv(), (z-pj)*dj.inv()
    for name, val in [("z*", z), ("n_i*", ni), ("n_j*", nj),
                      ("T_i*-T_j*", ti(ni)[0]-tj(nj)[0])]:
        report(name, val, 6)
    report("kappa", kappa, 10)
    if b == 2:
        kappa.inside(".0016266355", ".0016266358")
        (ti(ni)[0]-tj(nj)[0]).inside("-.218811", "-.218808")
    else:
        kappa.inside(".0004624932", ".0004624935")
        (ti(ni)[0]-tj(nj)[0]).inside("-.132740", "-.132737")
    assert kappa.lo > 0
    for height in [ti(ni)[1], tj(nj)[1]]:
        assert (height-kappa).lo <= 0 <= (height-kappa).hi


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for b in (2, 4):
        certify(b)
