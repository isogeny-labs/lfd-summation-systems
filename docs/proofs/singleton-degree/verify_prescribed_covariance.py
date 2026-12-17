"""Directed phase and mirror estimates for prescribed-covariance.md. Python 3.10+."""
from fractions import Fraction as F

from verify_averaged_variance import DATA, TINY, box, bracket, rate, refine, slopes
from verify_maximizer import as_interval
from verify_microscopic_edge import report
from verify_shrinking_lower_tail import curvature
from verify_switches import small_log


def derivatives(b, level, r):
    v = small_log(r).inv()
    w = (b**level*r).inv()
    v3 = v*v*v
    return v, -v3*w, v3*v*(1+3*v)*w*w


def check(b):
    print("ratio", b)
    i, _, _, first, second = DATA[b]
    vec = [box(x, TINY) for row in (first, second) for x in row[:2]]
    for _ in range(3):
        vec = refine(b, vec)
    r, y, s, z = vec
    u = b**i*rate(r)
    v, f2, f3 = derivatives(b, i, r)
    w, g2, g3 = derivatives(b, i-1, s)
    sigma = w*v.inv()
    bracket(sigma, 10**16)
    K = g2-sigma*f2
    A = K*(v*v).inv()
    B = (g3-sigma*f3-3*A*v*f2)*(v*v*v).inv()
    delta = A-curvature(r, s, u)
    assert delta.lo <= 0 <= delta.hi
    D = v*K.inv()
    alpha = slopes(b, i, r, y, first)[0]
    gamma = -slopes(b, i-1, s, z, second)[0]
    width = alpha.inv() if alpha.lo > gamma.hi else gamma.inv()
    assert alpha.lo > gamma.hi or gamma.lo > alpha.hi
    omega = (u*(1 if b == 2 else 2)*small_log(as_interval(2))).inv()
    B0 = 2*omega*omega*K.inv()
    a = 2*width*D.inv()
    # Factor 2 for signs and sum of k^(-4) at most 4/3. Use pi > 3.
    bound = B0*a*a*a*a*(sigma*sigma).inv()*F(2, 3**5)
    assert B.hi < 0
    bound.inside(0, 57520 if b == 2 else 606)
    report("A", A, 13)
    report("B", B, 15)
    report("B/(24 A^3)", B*(24*A*A*A).inv(), 8)
    report("mirror majorant before dividing by Q", bound, 4)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for b in (2, 4):
        check(b)
