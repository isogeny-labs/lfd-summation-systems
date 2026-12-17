"""Directed certificates for shrinking-lower-tail.md, Python 3.10+."""
from fractions import Fraction as F

from verify_distribution import lower_constant, slopes
from verify_endpoints import rate
from verify_maximizer import as_interval
from verify_microscopic_edge import report
from verify_minima import DATA, HALF, TINY, active, box, neighborhood
from verify_switches import small_log


def tie(b, level, row):
    rho, y, left, right, _ = row
    r, a = box(rho, TINY), box(y, TINY)
    log_r = small_log(r)
    A = log_r*a*active(HALF*r, a, left)[2]
    B = -log_r*r*a*active(HALF*r, r*a, right)[2]
    slope, width = slopes(b, level, row)
    assert A.lo > 0 and B.lo > 0
    difference = A.inv()+B.inv()-width
    assert difference.lo <= 0 <= difference.hi
    print("level", level, "partial groups", left, right)
    report("A", A, 10)
    report("B", B, 10)
    report("scale derivative", slope, 10)
    return slope, A.inv()+B.inv()


def curvature(r, s, u):
    def D(x):
        t = small_log(x)
        return (x.inv()-1+t)*(t*t).inv()
    return small_log(r)*small_log(r)*(D(r)-D(s))*(u*small_log(s)).inv()


def check(b, lo, hi):
    i, u, value, first, second = DATA[b]
    print("ratio", b)
    # Levels just outside the pair miss the entire active strip.
    step = F("1e-8")
    assert (u-step)/b**(i-2) > rate(F("1.20"), 40)
    assert (u+step)/b**(i+1) < rate(F("1.07"), 39)
    assert value-TINY > F(".21688")
    print("other tied-grid candidates excluded",
          neighborhood(first, 1, value), neighborhood(second, -1, value))
    r, s = first[0], second[0]
    for a, level in [(r, i), (s, i-1)]:
        assert rate(a-step, 40) < (u-step)/b**level
        assert rate(a+step, 39) > (u+step)/b**level
    curve = curvature(box(r, step), box(s, step), box(u, step))
    assert curve.lo > 0
    report("curvature on scale box", curve, 6)
    alpha, wi = tie(b, i, first)
    neg, wj = tie(b, i-1, second)
    gamma = -neg
    assert alpha.lo > 0 and gamma.lo > 0
    span = alpha.inv()+gamma.inv()
    volume = wi*wj*alpha*gamma*span*span*span*F(1, 6)
    log_b = (1 if b == 2 else 2)*small_log(as_interval(2))
    constant = volume*(box(u, F("1e-13"))*log_b).inv()
    constant.inside(lo, hi)
    delta = lower_constant(b)-constant
    assert delta.lo <= 0 <= delta.hi
    print(lo, "< c <", hi)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check(2, 16060732499, 16060732503)
    check(4, 5575412509, 5575412511)
