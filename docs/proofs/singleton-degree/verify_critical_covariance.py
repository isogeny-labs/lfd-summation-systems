"""Directed cross-threshold checks for critical-covariance.md. Python 3.10+."""
from fractions import Fraction as F
from itertools import product

from verify_averaged_variance import DATA, TINY, box, pair, rate, refine, slopes
from verify_maximizer import I, as_interval
from verify_microscopic_edge import report
from verify_switches import small_log


def positive(x):
    return I(max(0, x.lo), max(0, x.hi))


def cube_average(a, b):
    # Average of the positive part cubed on the segment from a to b.
    if a.hi <= 0 and b.hi <= 0:
        return as_interval(0)
    if min(a.lo, b.lo) >= 0:
        return (a+b)*(a*a+b*b)*F(1, 4)
    if a.lo > b.hi:
        a, b = b, a
    if b.lo > a.hi:
        u, v = positive(a), positive(b)
        return (v*v*v*v-u*u*u*u)*(b-a).inv()*F(1, 4)
    c = positive(a)
    d = positive(b)
    return I(0, max((c*c*c).hi, (d*d*d).hi))


def ends(r, y, row):
    _, _, fy, _, _, gy = pair(r, y, row)
    factor = small_log(r)*y
    return -(-factor*gy).inv(), (factor*fy).inv()


def check(b):
    print("ratio", b)
    i, _, _, first, second = DATA[b]
    vec = [box(x, TINY) for row in (first, second) for x in row[:2]]
    for _ in range(3):
        vec = refine(b, vec)
    r, y, q, w = vec
    u = b**i*rate(r)
    sigma = small_log(r)*small_log(q).inv()
    omega = (u*(1 if b == 2 else 2)*small_log(as_interval(2))).inv()
    alpha, wi = slopes(b, i, r, y, first)
    neg, wj = slopes(b, i-1, q, w, second)
    gamma = -neg
    left, right = ends(r, y, first)
    low, high = ends(q, w, second)
    span = alpha.inv()+gamma.inv()
    pref = omega*omega*small_log(r)*(sigma*sigma).inv()

    def kernel(s, t):
        def intervals(z):
            a, c = s-alpha*z, s+gamma*z
            d, f = t-alpha*z, t+gamma*z
            return ((sigma*left*a, sigma*right*a), (-high*c, -low*c),
                    (-sigma*right*d, -sigma*left*d), (low*f, high*f))

        m = min(s, t)
        starts = intervals(-m*gamma.inv())
        stops = intervals(m*alpha.inv())
        value = as_interval(0)
        for choice in product(range(2), repeat=4):
            a = -sum(row[j] for row, j in zip(starts, choice))
            c = -sum(row[j] for row, j in zip(stops, choice))
            value += (-1)**sum(choice)*cube_average(a, c)
        return value*pref*m*span*F(1, 6)

    a, c, d = kernel(1, 1), kernel(1, 2), kernel(2, 2)
    U = sigma*wi*alpha*span
    W = wj*gamma*span
    diag = pref*span*U*U*W*W*(12*(U+W)).inv()
    for diff in (a-diag, d-16*diag, c-kernel(2, 1), 16*c-kernel(2, 4)):
        assert diff.lo <= 0 <= diff.hi and diff.magnitude() < as_interval(F("1e-10")).lo
    assert (a*d-c*c).lo > 0 and c.lo > 0
    report("continuum K(1,1)", a, 6)
    report("continuum K(1,2)", c, 6)
    report("continuum K(2,2)", d, 6)
    report("continuum correlation", c*(4*a).inv(), 12)
    report("balanced variance", 16*a-8*c+d, 6)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for b in (2, 4):
        check(b)
