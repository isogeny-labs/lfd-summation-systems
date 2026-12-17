"""Outward-rounded inputs and rational exclusions for translated-variance.md."""
from fractions import Fraction as F

from verify_distribution import slopes
from verify_maximizer import B, as_interval
from verify_microscopic_edge import report
from verify_minima import DATA, TINY, box
from verify_shrinking_lower_tail import curvature
from verify_switches import small_log


def exclude(sigma, limit):
    # No integer in any [q*lo,q*hi] in units of 2^(-240).
    gap = B
    for q in range(1, limit+1):
        p = (sigma.lo*q)//B
        gap = min(gap, sigma.lo*q-p*B, (p+1)*B-sigma.hi*q)
    assert gap > 0
    return gap


def check(b):
    i, u, _, first, second = DATA[b]
    U = box(u, F("1e-13"))
    r, s = box(first[0], TINY), box(second[0], TINY)
    di, dj = small_log(r), small_log(s)
    sigma = di*dj.inv()
    V = di.inv()
    K = V*V*curvature(r, s, U)
    K.inside(".01", ".1")
    logb = (1 if b == 2 else 2)*small_log(as_interval(2))
    weight = (U*logb).inv()
    alpha, Wi = slopes(b, i, first)
    neg, Wj = slopes(b, i-1, second)
    gamma = -neg
    assert alpha.lo > 0 and gamma.lo > 0
    factor = 2*weight*weight*K.inv()
    area = Wi*Wj
    peak = (gamma-alpha)*(2*alpha*gamma).inv()
    assert (1-alpha*peak).lo > 0 and (1+gamma*peak).lo > 0
    print("ratio", b)
    report("sigma", sigma, 11)
    report("K", K, 10)
    report("V_i/K", V*K.inv(), 6)
    report("2 omega^2/K", factor, 7)
    report("S(0)", area, 0)
    report("2 omega^2 S(0)^2 / (K 10^15)", factor*area*area*F(1, 10**15), 6)
    report("section maximizer", peak, 4)
    gap = exclude(sigma, 100000)
    assert gap*10**6 > 3*B
    print("lower margin in units of 10^(-9)", gap*10**9//B)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for b in (2, 4):
        check(b)
