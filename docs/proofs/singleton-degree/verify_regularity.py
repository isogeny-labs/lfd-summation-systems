"""Directed bounds for regularity.md, Python 3.10+."""
from fractions import Fraction as Q

from verify_maximizer import B, TAIL, as_interval, branch, hull, residual, terms
from verify_comparison import DATA, U, rate, sqrt_interval
from verify_minima import box, HALF
from verify_switches import small_log


def single_hit():
    assert Q(".326") < Q("1.106")*Q(".296")
    for j, a in enumerate([".55875", ".56527", ".56900", ".57113"], 5):
        q = as_interval(a)
        for y, sign in [(".296", 1), (".326", -1)]:
            x = as_interval(y)
            v, vq, vx, *_ = branch(q, x, terms(q, x), j)
            assert (sign*vx).lo > 0
            assert 2*B*v.hi+vq.magnitude()**2 < 2*Q(".217388")*B**2
    print("single grid hit certified by eight tangent bounds")


T = Q(".217388")


def exclude():
    q, x = as_interval(".55875328"), as_interval(".31639858")
    v, vq, vx, *_ = branch(q, x, terms(q, x), 5)
    assert 2*B*v.hi+vq.magnitude()**2+vx.magnitude()**2 < 2*T*B**2
    for a, b in [(".577", ".296"), (".579", ".299")]:
        assert residual(terms(as_interval(a), as_interval(b)), 7).hi < 0
    q, x = as_interval(".577"), as_interval(".299")
    v, vq, vx, *_ = branch(q, x, terms(q, x), 8)
    assert vq.hi < 0 < vx.lo and v.hi < T*B
    print("prices 5 and 8 excluded")


def restriction(q, x, rows):
    # X solves R(q, X) = 0 for the residual R after six groups.
    iq = q.inv()
    rq = rx = rqq = rqx = rxx = TAIL
    for i, (t, e, p) in rows.items():
        if i < -6:
            continue
        v = e-int(i < 0)
        rq += p*i*iq*v
        rx -= p*t*e
        rqq += p*i*(i-1)*iq*iq*v
        rqx -= p*i*iq*t*e
        rxx += p*t*t*e
    slope = rq*(-rx).inv()
    second = (rqq+2*rqx*slope+rxx*slope*slope)*(-rx).inv()
    v, a, b, c, d, f = branch(q, x, rows, 6)
    return v, a+b*slope, c+2*d*slope+f*slope*slope+b*second


def concavity():
    checked = 0
    for i in range(553, 579, 2):
        for j in range(290, 330, 2):
            q = hull(Q(i, 1000), Q(i+2, 1000))
            x = hull(Q(j, 1000), Q(j+2, 1000))
            rows = terms(q, x)
            r = residual(rows, 6)
            if r.lo <= 0 <= r.hi:
                v, d, dd = restriction(q, x, rows)
                assert dd.hi < -B, (i, j, dd.hi/B)
                checked += 1
    print("tie boxes with strict concavity", checked)


def contact():
    qc = Q(".56992647597792125386467393")
    xc = Q(".30642670171959529201694729")
    eps = Q("1e-18")
    for radius in [Q("1e-23"), eps]:
        q = box(qc, radius)
        x = box(xc, 2*radius)
        for sign in (-1, 1):
            r = residual(terms(q, as_interval(xc+2*sign*radius)), 6)
            assert (sign*r).hi < 0
        rows = terms(q, x)
        v, d, dd = restriction(q, x, rows)
        if radius < eps:
            assert d.magnitude() < eps*B
    a = branch(q, x, rows, 6)[2]
    b = branch(q, x, rows, 7)[2]
    a.inside(".00722023", ".00722024")
    b.inside(".00151594", ".00151595")
    (-dd).inside("5.39609099", "5.39609100")
    v.inside(".2174705905134744", ".2174705905134745")
    den = x*rate(2*q)*small_log(as_interval(2))
    coeff = Q(4, 3)*sqrt_interval(2*(-dd).inv())*(b.inv()-a.inv())*den.inv()
    coeff.inside("212951.13752", "212951.13754")
    print("0.2174705905134744 < contact value < 0.2174705905134745")
    print("212951.13752 < ratio-four coefficient < 212951.13754")


def overlap():
    eps, dr, dx = Q(".002"), Q(".00012"), Q(".0006")
    box(U, eps).inside(1, 2)
    for i, h, r, x, others in DATA:
        sign = 1 if i == 8 else -1
        assert 2**i*rate(r-dr).hi < (U-eps)*B
        assert 2**i*rate(r+dr).lo > (U+eps)*B
        rho, X = box(r, dr), box(x, dx)
        q = rho*HALF
        for direction in (1, -1):
            w = as_interval(x-direction*dx)
            assert (direction*branch(q, w, terms(q, w), h)[2]).lo > 0
        fq = branch(q, X, terms(q, X), h)[1]
        slope = sign*fq*(2**(i+1)*small_log(rho)).inv()
        assert slope.lo > Q(".00030")*B, slope.lo/B
        center = as_interval(r/2)
        for j, y in others.items():
            w = as_interval(y)
            f, a, b, *_ = branch(center, w, terms(center, w), j)
            assert 2*B*f.hi+B*dr*a.magnitude()+b.magnitude()**2 < 2*T*B**2
    assert Q(".2173885220300800")-Q(".00030")*(eps-Q("1e-17")) < T
    print("overlap confined to scale radius 0.002, two monotone peaks")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    single_hit()
    exclude()
    concavity()
    contact()
    overlap()
