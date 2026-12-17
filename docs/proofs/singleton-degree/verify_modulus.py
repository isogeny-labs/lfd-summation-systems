"""Directed bounds for modulus.md. Run under Python 3.10+ with assertions."""
from fractions import Fraction as Q

from verify_density import PRICES, rows_at
from verify_maximizer import B, TAIL, as_interval, branch, hull, residual
from verify_minima import box


def value(q, x, h):
    x = as_interval(x)
    return branch(q, x, rows_at(q, x), h)


def grids():
    count = chords = 0
    for i in range(535, 595, 5):
        center, radius = Q(2*i+5, 2000), Q(1, 400)
        q, qc = box(center, radius), as_interval(center)
        top = as_interval(center+radius)
        rows = rows_at(top, as_interval(".278"))
        last = next(h for h in PRICES if residual(rows, h).hi < 0)
        lo = Q({6: ".3085", 7: ".305", 8: ".304", 9: ".303"}.get(last, ".300"))
        hi, r = Q(".317"), Q(i, 500)
        assert lo*r > hi
        for h in range(5, last+1):
            for sign, a, b in [(1, lo, r*lo), (-1, hi, hi/r)]:
                v, _, vx, *_ = value(qc, a, h)
                mixed = value(q, a, h)[4]
                assert (sign*vx).lo > radius*mixed.magnitude(), (i, h, a)
                count += 1
                if not Q(".278") <= b <= Q(".345"):
                    continue
                span = hull(min(a, b), max(a, b))
                mixed = branch(q, span, rows_at(q, span), h)[4]
                diff = v-value(qc, b, h)[0]
                assert diff.lo > radius*abs(b-a)*mixed.magnitude(), (i, h, a, b)
                chords += 1
    print("grid derivative tests", count, "chord tests", chords)


def log_curvature():
    count = 0
    for i in range(535, 595, 5):
        for j in range(278, 345, 5):
            q = hull(Q(i, 1000), Q(i+5, 1000))
            x = hull(Q(j, 1000), Q(min(j+5, 345), 1000))
            rows = rows_at(q, x)
            for h in PRICES:
                _, a, b, *_ = branch(q, x, rows, h)
                assert 2*a.hi < q.lo and 2*b.hi < x.lo, (i, j, h)
                count += 1
    print("logarithmic concavity tests", count)


def restriction(q, x, rows, h):
    # X solves R(q, X) = 0 for the residual R after h groups.
    iq = q.inv()
    rq = rx = rqq = rqx = rxx = TAIL
    for i, (t, e, p) in rows.items():
        if i < -h:
            continue
        v = e-int(i < 0)
        rq += p*i*iq*v
        rx -= p*t*e
        rqq += p*i*(i-1)*iq*iq*v
        rqx -= p*i*iq*t*e
        rxx += p*t*t*e
    slope = rq*(-rx).inv()
    second = (rqq+2*rqx*slope+rxx*slope*slope)*(-rx).inv()
    v, a, b, c, d, f = branch(q, x, rows, h)
    return v, a+b*slope, c+2*d*slope+f*slope*slope+b*second


def prices():
    count = [0]*7
    for i in range(535, 595, 2):
        for j in range(278, 345, 2):
            q = hull(Q(i, 1000), Q(i+2, 1000))
            x = hull(Q(j, 1000), Q(min(j+2, 345), 1000))
            rows = rows_at(q, x)
            for h in range(5, 12):
                r = residual(rows, h)
                if r.lo <= 0 <= r.hi:
                    v, d, dd = restriction(q, x, rows, h)
                    assert dd.hi < -B, (i, j, h, dd.hi/B)
                    count[h-5] += 1
    print("price tie boxes for groups 5 through 11", *count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    grids()
    log_curvature()
    prices()
