"""Directed enclosures for comparison.md. Python 3.10+."""
from fractions import Fraction as Q
from math import isqrt

from verify_large_pool import S, upper
from verify_maximizer import B, I, as_interval, branch, hull, residual, terms
from verify_minima import box, HALF
from verify_switches import atan_inv, small_log


def exterior():
    todo = [(0, S, S*2 >> i, S*4 >> i) for i in range(17)]
    tested = 0
    while todo:
        a, b, c, d = todo.pop()
        tested += 1
        if (553*S < 1000*a and 1000*b < 579*S and
                290*S < 1000*c and 1000*d < 330*S):
            continue
        if 1000000*upper(a, b, c, d) < 217388*S:
            continue
        mid, half = (a+b)//2, (c+d)//2
        assert a < mid < b and c < half < d, (a/S,c/S)
        for q1, q2 in [(a, mid), (mid, b)]:
            for x1, x2 in [(c, half), (half, d)]:
                todo.append((q1, q2, x1, x2))
    print("exterior boxes", tested)


def curvature():
    q, x = hull(".553", ".579"), hull(".29", ".33")
    rows = terms(q, x)
    assert residual(rows, 4).lo > 0
    assert residual(rows, 8).hi < 0
    checks = 0
    for i in range(553, 579, 2):
        for j in range(290, 330, 2):
            q = hull(Q(i, 1000), Q(i+2, 1000))
            x = hull(Q(j, 1000), Q(j+2, 1000))
            rows = terms(q, x)
            for h in range(5, 9):
                _, _, _, qq, qx, xx = branch(q, x, rows, h)
                assert max(qq.hi, xx.hi)+qx.magnitude() < -B
                checks += 1
    print("curvature checks", checks)


U = Q("1.475468949487043883537621669")
DATA = [
    (8, 6, Q("1.109268807034128970463615506"), Q(".310178383317144644852418279"),
     {5: ".316418", 7: ".306673", 8: ".304725"}),
    (7, 7, Q("1.155631720571919704298259596"), Q(".307261376847588139815969607"),
     {5: ".315678", 6: ".310271", 8: ".305607"}),
]


def rate(r):
    t = as_interval(r)
    return 1-t+t*small_log(t)


def peak(data, eps):
    # All u within eps of U, including the much smaller central box.
    i, h, r, x, others = data
    sign = 1 if i == 8 else -1
    assert 2**i*rate(r-eps/10).hi < (U-eps)*B
    assert 2**i*rate(r+eps/10).lo > (U+eps)*B
    rho, X = box(r, eps/10), box(x, eps)
    q = rho*HALF
    for t, direction in [(x-eps, 1), (x+eps, -1)]:
        w = as_interval(t)
        assert (direction*branch(q, w, terms(q, w), h)[2]).lo > 0
    rows = terms(q, X)
    assert residual(rows, h-1).lo > 0 > residual(rows, h).hi
    f, fq, _, _, _, xx = branch(q, X, rows, h)
    assert f.lo > Q(".217388")*B
    for j, center in others.items():
        w = as_interval(center)
        v, vq, vx, *_ = branch(q, w, terms(q, w), j)
        assert (sign*vq).lo > 0
        assert 2*B*v.hi+vx.magnitude()**2 < 2*Q(".21738")*B**2
    lr = small_log(rho)
    slope = sign*fq*(2**(i+1)*lr).inv()
    k = -xx*(lr*X)*(lr*X)
    return f, slope, k


def sqrt_interval(x):
    assert x.lo > 0
    return I(isqrt(x.lo*B), isqrt(x.hi*B)+1)


def crossing():
    assert rate("1.158").hi < 4*rate("1.106").lo
    eps = Q("1e-17")
    box(U, eps).inside(1, 2)
    f, a, k = peak(DATA[0], eps)
    g, b, l = peak(DATA[1], eps)
    a.inside(".00042293", ".00042294")
    b.inside(".00051110", ".00051111")
    k.inside(".00194766", ".00194767")
    l.inside(".00356216", ".00356217")
    v, w = [peak(row, Q("1e-23"))[0] for row in DATA]
    assert (v-w).magnitude() < Q("1e-21")*B < (a+b).lo*eps
    for value in [f, g]:
        value.inside(".2173885220300798", ".2173885220300800")
    print("levels 8 and 7, strictly partial groups 6 and 7")
    print("scale center", "1.475468949487043883537621669", "radius 1e-17")
    print("0.2173885220300798 < threshold < 0.2173885220300800")
    pi = 16*atan_inv(5)-4*atan_inv(239)
    den = box(U, eps)*small_log(as_interval(2))*a*b*sqrt_interval(a*b*k*l)
    c = pi*(a+b)*(a+b)*den.inv()
    c.inside("10123664.81162", "10123664.81164")
    print("10123664.81162 < coefficient < 10123664.81164")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    crossing()
    curvature()
    exterior()
