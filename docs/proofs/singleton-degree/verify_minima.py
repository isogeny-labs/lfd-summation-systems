"""Directed certificates for minima.md. Python 3.10+ with assertions enabled."""
from fractions import Fraction as Q
from functools import lru_cache

from verify_endpoints import PRICES, exterior, rate
from verify_large_pool import S, upper
from verify_maximizer import B, as_interval, branch, hull, residual, terms
from verify_switches import small_log

# Rational centers (root, left anchor, price indices, phase modulo one).
DATA = {
    2: (8, Q("1.22274178107907726"), Q(".21715063413839743758"),
        (Q("1.0993172330364898066367"), Q(".2998025410541764314984"), 6, 5, Q(".278062604598")),
        (Q("1.1413709031987576336511"), Q(".2889005679992890799375"), 7, 6, Q(".609756543015"))),
    4: (5, Q("3.18648384375256814"), Q(".21689642181962552176"),
        (Q("1.0799203917677072656215"), Q(".3040322193326326917376"), 5, 5, Q(".514722470413")),
        (Q("1.1618762965457307097168"), Q(".2846164617896573432442"), 9, 6, Q(".624602651426"))),
}
EPS = Q("5e-6")
TINY = Q("1e-14")
HALF = Q(1, 2)


def box(a, radius):
    return hull(a-radius, a+radius)


def rows_at(q, x):
    q.inside(".539", ".582")
    x.inside(".26", ".38")
    rows = terms(q, x)
    # One further capacity for the strictly partial ninth group.
    t, e, p = terms(q, x*HALF)[-8]
    rows[-9] = (t*HALF, e, p*q.inv())
    return rows


def active(q, x, h):
    rows = rows_at(q, x)
    assert residual(rows, h-1).lo > 0 and residual(rows, h).hi < 0
    return branch(q, x, rows, h)[:3]


def interval_grid(lo, hi, ylo, yhi, bound, tied):
    # In the tied case omit just exponents zero and one.
    assert 1 < lo <= hi and 0 < ylo <= yhi
    a, d = lo*S//2, -(-hi*S//2)
    start, end = ylo*S//1, -(-yhi*S//1)
    total = 0
    for step in (1, -1):
        x, y, n = start, end, 0
        while x <= 4*S and y >= S >> 15:
            if (step > 0 or n != 0) and not (tied and n in (0, 1)):
                v = upper(a, d, max(x, S >> 15), min(y, 4*S))
                assert v < bound*S, (float(lo), n, v/S, float(bound))
                total += 1
            if step == 1:
                x, y = x*lo//1, -(-y*hi//1)
            else:
                x, y = x//hi, -(-y//lo)
            n += step
            assert abs(n) < 400 and 0 < x <= y
    return total


def neighborhood(data, sign, value):
    r, y, j, k, _ = data
    R, Y = box(r, EPS), box(y, EPS)
    q = R*HALF
    f, fq, fx = active(q, Y, j)
    g, gq, gx = active(q, R*Y, k)
    fy, gy = fx, gx*R
    fr, gr = fq*HALF, gq*HALF+gx*Y
    assert fy.lo > 0 > gy.hi
    den = fy-gy
    assert den.lo*100 > 3*B
    assert 2*(fr-gr).magnitude() < den.lo
    slope = (fy*gr-gy*fr)*den.inv()
    (sign*slope).inside(".005", ".025")
    # An interior point supports both chords.
    z = as_interval(y*(1+r)*HALF)
    assert Y.hi < z.lo and z.hi < (R*Y).lo
    for h in {j, k}:
        assert branch(q, z, rows_at(q, z), h)[0].lo > f.hi
    # Constant point at center, before adjusting y to the tie.
    a, c = as_interval(r), as_interval(y)
    left = active(a*HALF, c, j)[0]
    right = active(a*HALF, a*c, k)[0]
    assert (left-right).magnitude() < Q("1e-21")*B
    assert (left-value).magnitude() < Q("1e-20")*B
    assert fx.magnitude() < B
    assert f.lo > (value-Q(".00005"))*B
    return interval_grid(r-EPS, r+EPS, y-EPS, y+EPS, value-Q(".00005"), True)


def curvature():
    for a, b in [(539, 561), (561, 582)]:
        for c, d in [(260, 320), (320, 380)]:
            q = hull(Q(a, 1000), Q(b, 1000))
            x = hull(Q(c, 1000), Q(d, 1000))
            rows = terms(q, x)
            for h in PRICES:
                _, _, _, qq, _, xx = branch(q, x, rows, h)
                assert qq.hi < 0 and xx.hi < 0
    print("enlarged curvature boxes", 4*len(PRICES))


@lru_cache(maxsize=16384)
def prices(rho, x):
    q, z = as_interval(rho/2), as_interval(x)
    rows = terms(q, z)
    return [branch(q, z, rows, h)[0].lo for h in PRICES]


def passes(r, s, a, d, bound):
    assert Q(".539") <= r/2 <= s/2 <= Q(".582")
    for lo, hi in [(a, d), (a/s, d/r), (a*r, d*s)]:
        if lo < Q(".26") or hi > Q(".38"):
            continue
        common = set(range(len(PRICES)))
        for rho, x in [(r, lo), (s, hi), (r, hi), (s, lo)]:
            vals = prices(rho, x)
            common = {i for i in common if vals[i] > bound*B}
            if not common:
                break
        if common:
            return True
    return False


def interior(r, s, value):
    lo, hi = r+EPS, s-EPS
    todo = [(lo, hi, Q(".30"), Q(".30")*hi, 0)]
    tested = depth = 0
    while todo:
        lo, hi, a, d, level = todo.pop()
        tested += 1
        depth = max(depth, level)
        if passes(lo, hi, a, d, value+TINY):
            continue
        assert level < 26, (lo, hi, a, d)
        mid, half = (lo+hi)/2, (a+d)/2
        for p, q in [(lo, mid), (mid, hi)]:
            for c, e in [(a, half), (half, d)]:
                todo.append((p, q, c, e, level+1))
    print("interior boxes", tested, "depth", depth)


def locate(b, i, u, data):
    r, y, _, _, phase = data
    step, inner = Q("1e-13"), Q("1e-16")
    assert 1 < u-step < u+step < b
    # Exact rational bounds from the alternating series at degree 39/40.
    assert rate(r-TINY, 40) < (u-step)/b**i < rate(r-inner, 39)
    assert rate(r+inner, 40) < (u+step)/b**i < rate(r+TINY, 39)
    R, Y = box(r, TINY), box(y, TINY)
    log_y = small_log(4*Y)-2*small_log(as_interval(2))
    v = log_y*small_log(R).inv()
    lift = v.lo//B
    (v-lift-phase).inside("-1e-11", "1e-11")
    print("level", i, "partial groups", data[2], data[3], "phase lift", lift)


def competitors(b, u, value):
    step = Q("1e-13")
    lo, hi = u-step, u+step
    first, last = (6, 9) if b == 2 else (4, 5)
    assert lo/b**(first-1) > rate(Q("1.22"), 40)
    assert hi/b**(last+1) < rate(Q("1.05"), 39)
    assert value-TINY > Q(".21688")
    if b == 2:
        for i, r, anchor in [(6, Q("1.20174528792928"), Q(".33265")),
                             (9, Q("1.06990258806158"), Q(".30522"))]:
            a, d = r-Q("1e-10"), r+Q("1e-10")
            assert rate(a, 40) < lo/b**i and rate(d, 39) > hi/b**i
            n = interval_grid(a, d, anchor, anchor, value-TINY, False)
            print("inactive level", i, "grid points", n)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    curvature()
    exterior()
    for b, (i, u, value, r, s) in DATA.items():
        print("ratio", b, "u center", u, "endpoint center", value)
        locate(b, i, u, r)
        locate(b, i-1, u, s)
        assert r[0]+EPS < s[0]-EPS
        print("other points on active grids",
              neighborhood(r, 1, value), neighborhood(s, -1, value))
        competitors(b, u, value)
        interior(r[0], s[0], value)
