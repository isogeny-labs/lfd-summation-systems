"""Directed interval checks for distribution.md. Python 3.10+."""
from fractions import Fraction as Q
from math import isqrt

from verify_endpoints import rate
from verify_maximizer import B, I, as_interval, branch, terms
from verify_minima import DATA, active, box, TINY, HALF
from verify_switches import atan_inv, small_log
from verify_large_pool import S, upper


def exterior():
    todo = [(0, S, S*2 >> i, S*4 >> i) for i in range(17)]
    tested = 0
    while todo:
        a, b, c, d = todo.pop()
        tested += 1
        if 107*S < 200*a and 200*b < 120*S:
            continue
        if 100000*upper(a, b, c, d) < 21688*S:
            continue
        mid, half = (a+b)//2, (c+d)//2
        assert a < mid < b and c < half < d, (a/S,c/S)
        for q1, q2 in [(a, mid), (mid, b)]:
            for x1, x2 in [(c, half), (half, d)]:
                todo.append((q1, q2, x1, x2))
    print("exterior boxes", tested)


def geometry():
    a, b = Q("1.07"), Q("1.2")
    assert rate(b, 40) < 8*rate(a, 39)
    assert rate(b, 40) < Q(1, 32)
    assert rate(a, 39) > Q(2, 1024)
    for ratio, (i, u, *_rest) in DATA.items():
        assert (u-Q("1e-13"))/ratio**(i-2) > rate(b, 40)
        assert (u+Q("1e-13"))/ratio**(i+1) < rate(a, 39)
    print("at most three phases, only two near both minima")


def slopes(b, i, row):
    r, y, j, k, _ = row
    rho, anchor = box(r, TINY), box(y, TINY)
    q = rho*HALF
    _, fq, fx = active(q, anchor, j)
    _, gq, gx = active(q, rho*anchor, k)
    fy, gy = fx, gx*rho
    fr, gr = fq*HALF, gq*HALF+gx*anchor
    dh = (fy*gr-gy*fr)*(fy-gy).inv()
    lr = small_log(rho)
    slope = dh*(b**i*lr).inv()
    scale = lr*anchor
    width = (scale*fy).inv()+(-scale*gy).inv()
    return slope, width


def lower_constant(b):
    i, u, _, r, s = DATA[b]
    alpha, w1 = slopes(b, i, r)
    neg, w2 = slopes(b, i-1, s)
    gamma = -neg
    assert alpha.lo > 0 and gamma.lo > 0
    logb = (1 if b == 2 else 2)*small_log(as_interval(2))
    density = (box(u, Q("1e-13"))*logb).inv()
    v = alpha+gamma
    return density*w1*w2*v*v*v*(6*alpha*alpha*gamma*gamma).inv()


def upper_constant(b):
    q = box(Q(".5652701122979951216818"), Q("1e-20"))
    x = box(Q(".3104185332488143611920"), Q("1e-20"))
    rho = 2*q
    rate_star = 1-rho+rho*small_log(rho)
    i = 7 if b == 2 else 4
    (b**i*rate_star).inside(1, b)
    _, _, _, qq, qx, xx = branch(q, x, terms(q, x), 6)
    det = qq*xx-qx*qx
    root = I(isqrt(det.lo*B), isqrt(det.hi*B)+1)
    pi = 16*atan_inv(5)-4*atan_inv(239)
    logb = (1 if b == 2 else 2)*small_log(as_interval(2))
    return 4*pi*(x*rate_star*logb*root).inv()


def check_constants():
    for b, lo, hi, d0, d1 in [
        (2, 16060732499, 16060732503, "3659.205072509", "3659.205072510"),
        (4, 5575412509, 5575412511, "1829.602536254", "1829.602536255"),
    ]:
        lower_constant(b).inside(lo, hi)
        upper_constant(b).inside(d0, d1)
        print("ratio", b, lo, "< c <", hi, "and", d0, "< d <", d1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    exterior()
    geometry()
    check_constants()
