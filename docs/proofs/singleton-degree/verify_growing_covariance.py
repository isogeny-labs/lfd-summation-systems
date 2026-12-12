"""Directed bounds and exact chain rule checks for growing-covariance.md."""
from fractions import Fraction as F
from math import comb, factorial

from verify_averaged_variance import DATA, TINY, box, rate, refine, slopes
from verify_maximizer import as_interval
from verify_microscopic_edge import report
from verify_prescribed_covariance import derivatives
from verify_switches import small_log


def chain(order):
    # Differentiate powers of r'(t) and u/x(t) with r(t) linear fractional.
    row = {1: 1}
    for j in range(1, order+1):
        for l in range(1, j+1):
            closed = (-1)**(j-l)*comb(j-1, l-1)*factorial(j)//factorial(l)
            assert row[l] == closed
        row = {l: row.get(l-1, 0)-(j+l)*row.get(l, 0)
               for l in range(1, j+2)}
    print("integer chain coefficients checked through order", order)


def check(b):
    i, _, _, first, second = DATA[b]
    vec = [box(x, TINY) for row in (first, second) for x in row[:2]]
    for _ in range(3):
        vec = refine(b, vec)
    r, y, s, z = vec
    v, f2, f3 = derivatives(b, i, r)
    w, g2, g3 = derivatives(b, i-1, s)
    sigma = w*v.inv()
    K = g2-sigma*f2
    A = K*(v*v).inv()
    B = (g3-sigma*f3-3*A*v*f2)*(v*v*v).inv()
    c = -B*(24*A*A*A).inv()
    D = v*K.inv()
    alpha, wi = slopes(b, i, r, y, first)
    neg, wj = slopes(b, i-1, s, z, second)
    gamma = -neg
    assert alpha.lo > gamma.hi or gamma.lo > alpha.hi
    Z = alpha.inv() if alpha.lo > gamma.hi else gamma.inv()
    reciprocal = 2*Z*D.inv()
    u = b**i*rate(r)
    omega = (u*(1 if b == 2 else 2)*small_log(as_interval(2))).inv()
    B0 = 2*omega*omega*K.inv()
    # Use 3 as a lower bound for pi and 4/3 for the zeta sums.
    p0 = (81*sigma*sigma).inv()
    p1 = 2*(sigma*wi+wj)*(27*sigma*sigma).inv()
    estimate = B0*F(8, 3)*(p0*reciprocal+p1)*reciprocal*(12*c).inv()
    print("ratio", b)
    report("absolute cubic coefficient", c, 7)
    report("majorant for Q mu |I| / r^2", estimate, 8)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    chain(64)
    for b in (2, 4):
        check(b)
