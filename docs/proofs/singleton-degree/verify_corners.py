"""Directed bounds for corners.md, Python 3.10+ with assertions enabled."""
from fractions import Fraction as Q

from verify_comparison import rate, sqrt_interval
from verify_constants import CENTERS, RESULTS, jet, other_q, reciprocal, active
from verify_expansions import peaks
from verify_density import A, PRICES, rows_at
from verify_maximizer import B, I, TAIL, as_interval, branch, hull, residual
from verify_minima import box
from verify_switches import atan_inv, small_log


# Name, exact fill, other price, whether fill is at larger point,
# q and x at the exact fill.
TRIPLES = [
    ("L5", 5, 5, False, ".54513933142946744977833", ".30272909741120508715565"),
    ("L6", 6, 5, False, ".56061671503668677543261", ".2940148328562955343697"),
    ("L7", 7, 6, False, ".57172700396557158776696", ".28851985998132863431053"),
    ("L8", 8, 6, False, ".57997097746332668281868", ".2850445188680696345301"),
    ("U5", 5, 7, True, ".5657867988321757975679", ".32896692519806376895474"),
]
OUTER = Q(".0001")
EPS = Q("1e-15")


def other(q, x, upper):
    return x*(2*q).inv() if upper else 2*q*x


def move(q, x, j, upper):
    y = other(q, x, upper)
    f, a, b, *_ = jet(q, y, j)
    return f, a+(-1 if upper else 1)*b*y*q.inv(), b*y*x.inv()


def jets(q, x, h, j, upper):
    return jet(q, x, h)[:3], jet(q, x, h+1)[:3], move(q, x, j, upper)


def enclosure(q, x, h):
    # Mean-value bound for one price.
    c, d = (q.lo+q.hi)//2, (x.lo+x.hi)//2
    a, b = I(c, c), I(d, d)
    v = jet(a, b, h)[0]
    _, u, w, *_ = jet(q, x, h)
    return v+u*(q-a)+w*(x-b)


def cover():
    todo = []
    for upper, l, r in [(False, ".278", ".3085"), (True, ".317", ".345")]:
        todo.append((upper, Q(".535"), Q(".595"), Q(l), Q(r)))
    total = 0
    while todo:
        upper, a, b, c, d = todo.pop()
        total += 1
        q, x = hull(a, b), hull(c, d)
        y = other(q, x, upper)
        if y.hi < Q(".278")*B or y.lo > Q(".345")*B:
            continue
        rows = rows_at(q, x)
        fills = []
        for h in range(5, 12):
            r = residual(rows, h)
            if r.lo <= 0 <= r.hi:
                fills.append(h)
        if not fills:
            continue
        y = I(max(y.lo, as_interval(".278").lo), min(y.hi, as_interval(".345").hi))
        other_rows = rows_at(q, y)
        still = False
        for h in fills:
            if any(up == upper and k == h and abs(a-Q(u)) <= OUTER
                   and abs(b-Q(u)) <= OUTER and abs(c-Q(v)) <= OUTER
                   and abs(d-Q(v)) <= OUTER for _, k, _, up, u, v in TRIPLES):
                continue
            f = enclosure(q, x, h)
            if f.hi < A*B:
                continue
            for j in PRICES:
                if (residual(other_rows, j-1).hi < 0 or
                        residual(other_rows, j).lo > 0):
                    continue
                g = enclosure(q, y, j)
                if g.hi >= max(f.lo, A*B) and f.hi >= g.lo:
                    still = True
                    break
            if still:
                break
        if still:
            assert b-a > Q("1e-10"), (upper, float(a), float(c))
            m, n = (a+b)/2, (c+d)/2
            for i, j in [(a, m), (m, b)]:
                for k, l in [(c, n), (n, d)]:
                    todo.append((upper, i, j, k, l))
    print("triple cover boxes", total)


def graph_slope(q, x, h):
    rq = rx = TAIL
    for i, (t, e, p) in rows_at(q, x).items():
        if i >= -h:
            rq += p*i*q.inv()*(e-int(i < 0))
            rx -= p*t*e
    return rq*(-rx).inv()


def absolute(x):
    assert x.lo > 0 or x.hi < 0
    return x if x.lo > 0 else -x


def jump(rows):
    total = as_interval(0)
    for i, (_, p, r) in enumerate(rows):
        slopes, signs = [], []
        for j, (_, a, b) in enumerate(rows):
            if i == j:
                continue
            d = a-b*p*reciprocal(r)
            signs.append(1 if d.lo > 0 else -1)
            slopes.append((1-b*reciprocal(r))*reciprocal(d))
        total -= signs[0]*signs[1]*absolute(slopes[0]-slopes[1])*absolute(r).inv()
    return total


def triple(h, j, upper, u, v):
    q, x = box(u, OUTER), box(v, OUTER)
    assert active(q, other(q, x, upper), j)
    f, _, g = jets(q, x, h, j, upper)
    p = graph_slope(q, x, h)
    along = f[1]-g[1]+p*(f[2]-g[2])
    assert absolute(along).lo > B//100
    for dq, dx in [(0, Q("1e-20")), (EPS, 5*EPS)]:
        q, x = box(u, dq), box(v, dx)
        for sign in [-1, 1]:
            r = residual(rows_at(q, as_interval(v+sign*dx)), h)
            assert (sign*r).hi < 0
        f, _, g = jets(q, x, h, j, upper)
        if not dq:
            assert (f[0]-g[0]).magnitude() < absolute(along).lo*EPS
    z = f[0]
    for k in range(-3, 4):
        if k == 0 or k == (-1 if upper else 1):
            continue
        y = x
        for _ in range(abs(k)):
            y *= 2*q if k > 0 else (2*q).inv()
        if y.hi < Q(".278")*B or y.lo > Q(".345")*B:
            continue
        y.inside(".278", ".345")
        assert all(jet(q, y, m)[0].hi < z.lo for m in PRICES)
    v = jump(jets(q, x, h, j, upper))
    return q, z, v*(x*rate(2*q)*small_log(as_interval(2))).inv()


# Rate ratio, prices, coordinates of both vertical maxima.
PAIRS = [
    ("M57", 2, 5, 7, ".555124050860932177521153", ".578517980228515713099553",
     ".316418329971912837331885", ".307253705098919896133814"),
    ("M67", 2, 6, 7, ".554634403517064485231808", ".57781586028595985214913",
     ".310178383317144644852418", ".30726137684758813981597"),
    ("M58", 4, 5, 8, ".542900276978771760351725", ".586969856202887006976531",
     ".31620555244840129950403", ".305497271354201851996774"),
]


def peak(q, x, dx, h):
    for sign in [-1, 1]:
        assert (sign*jet(q, as_interval(x+sign*dx), h)[2]).hi < 0
    return jet(q, box(x, dx), h)


def isolated_peak(q, x, h, z):
    assert active(q, x, h)
    for k in (-1, 1):
        w = x*2*q if k == 1 else x*(2*q).inv()
        if w.hi < Q(".278")*B or w.lo > Q(".345")*B:
            continue
        w.inside(".278", ".345")
        assert all(jet(q, w, j)[0].hi < z.lo for j in PRICES)
    assert x.lo*107**2 > Q(".345")*B*100**2
    assert x.hi*100**2 < Q(".278")*B*107**2


def simultaneous(d, h, j, u, v, x, y):
    # Check slope signs on the hulls of the cells from Expansions.
    left = [542] if d == 4 else [554, 555] if h == 5 else [554]
    right = [586, 587] if d == 4 else [578] if h == 5 else [577, 578]
    for group, w, indices, sign in [(h, u, left, 1), (j, v, right, -1)]:
        assert min(indices) < 1000*(w-100*EPS) < 1000*(w+100*EPS) < max(indices)+1
        for i in indices:
            slopes = {k: s for k, _, s in peaks(Q(i, 1000), Q(i+1, 1000))}
            assert (sign*slopes[group]).lo*200 > B
    for dq, ds, dx in [(0, Q("1e-22"), Q("1e-20")), (EPS, 100*EPS, 1000*EPS)]:
        q, s = box(u, dq), box(v, ds)
        assert rate(2*(v-ds)).hi < d*rate(2*q).lo
        assert rate(2*(v+ds)).lo > d*rate(2*q).hi
        f = peak(q, x, dx, h)
        g = peak(s, y, dx, j)
        if not dq:
            assert (f[0]-g[0]).magnitude()*200 < EPS*B
    z = f[0]
    X, Y = box(x, dx), box(y, dx)
    isolated_peak(q, X, h, z)
    isolated_peak(s, Y, j, z)
    l, r = small_log(2*q), small_log(2*s)
    a, b = f[1]*(2*l).inv(), -d*g[1]*(2*r).inv()
    assert a.lo > 0 and b.lo > 0
    k = -f[5]*X*X*l*l
    m = -g[5]*Y*Y*r*r
    pi = 16*atan_inv(5)-4*atan_inv(239)
    t = rate(2*q)
    den = t*(d//2)*small_log(as_interval(2))*a*b*sqrt_interval(a*b*k*m)
    return q, z, -2*pi*(a+b)*(a+b)*den.inv()


def weight(name, q, z, ratio, pair=False):
    t = rate(2*q)
    result = as_interval(1)
    for k in [-2, -1, 1, 2] if ratio == 2 else [-1, 1]:
        if pair and k == 1:
            continue
        target = t*Q(ratio)**k
        lo = other_q(I(target.lo, target.lo))
        hi = other_q(I(target.hi, target.hi))
        assert (lo is None) == (hi is None)
        p = None if lo is None else I(lo.lo, hi.hi)
        if p is None:
            continue
        partial = (name, ratio, k)
        if partial == ("L8", 4, -1):
            l, r = Q(".306484397155"), Q(".325768543371")
        elif partial == ("U5", 2, -1):
            l, r = Q(".310680017658"), Q(".321973180861")
        else:
            l = r = None
        for h, w in zip(PRICES, [".316", ".310", ".307", ".305",
                                ".305", ".304", ".304", ".304"]):
            if l and h == 5:
                continue
            val, _, fx, *_ = jet(p, as_interval(w), h)
            assert B*val.hi+fx.magnitude()**2 < B*z.lo, (name, ratio, k, h)
        if l:
            eps = Q("1e-9")
            for anchor, sign in [(l, 1), (r, -1)]:
                assert jet(p, as_interval(anchor-sign*eps), 5)[0].hi < z.lo
                assert jet(p, as_interval(anchor+sign*eps), 5)[0].lo > z.hi
            span = small_log(box(r, eps)*box(l, eps).inv())
            result *= 1-span*small_log(2*p).inv()
            result.inside(0, 1)
    return result


def old_contacts():
    # For the three partial weights in Constants require a unique
    # simple active price at each end of the covered interval.
    from verify_constants import PARTIAL
    for (h, j, k), (l, r, prices) in PARTIAL.items():
        u = next(Q(w) for a, b, w, _ in CENTERS if (a, b) == (h, j))
        q = other_q(rate(2*box(u, Q("1e-19")))*Q(2)**k)
        for x, m, sign in [(l, prices[0], 1), (r, prices[-1], -1)]:
            X = box(Q(x), Q("1e-10"))
            assert active(q, X, m)
            assert (sign*jet(q, X, m)[2]).lo > 0
    print("six simple phase endpoints at partial contact weights")


# Height error < 1e-11. Signed derivative jump error < 1.
TABLE = {
    "L5": (".217031631765", None, -1073745),
    "L6": (".217232920830", 300750687, 150375343),
    "L7": (".217132861398", None, -376364),
    "L8": (".216928914911", None, -9775),
    "U5": (".217202030550", -4266818, -3577723),
    "M57": (".217374708303", -52704578, None),
    "M67": (".217388522030", -20247330, None),
    "M58": (".217135984261", None, -8882858),
}


def record(name, z, values):
    t, *jumps = TABLE[name]
    z.inside(Q(t)-Q("1e-11"), Q(t)+Q("1e-11"))
    z.inside(".216897", ".217507")
    for b, val in zip((2, 4), jumps):
        if val is None:
            assert b not in values
            continue
        values[b].inside(val-1, val+1)
        assert abs(val) > 2001
    print(name, t, *[v if v is not None else "-" for v in jumps])


def verify():
    assert rate("1.19").hi < 8*rate("1.07").lo
    assert Q("1.07")**4*Q(".278") > Q(".345")
    old_contacts()
    heights = [box(Q(r[0]), Q("1e-13")) for r in RESULTS.values()]
    for name, h, j, upper, u, v in TRIPLES:
        q, z, w = triple(h, j, upper, Q(u), Q(v))
        heights.append(z)
        values = {}
        for b in (2, 4):
            if b == 2 and z.hi < Q(".217150")*B:
                continue
            if b == 2:
                z.inside(".217151", ".217507")
            p = weight(name, q, z, b)
            if (name, b) == ("U5", 2):
                p.inside(".5963035", ".5963037")
            elif (name, b) == ("L8", 4):
                p.inside(".1972387", ".1972389")
            else:
                assert p.lo == p.hi == B
            values[b] = (4//b)*p*w
        record(name, z, values)
    for name, d, h, j, *data in PAIRS:
        q, z, w = simultaneous(d, h, j, *map(Q, data))
        heights.append(z)
        if d == 4:
            assert z.hi < Q(".217150")*B
        else:
            assert z.lo > Q(".217151")*B
        p = weight(name, q, z, d, True)
        assert p.lo == p.hi == B
        record(name, z, {d: w})
        if name == "M67":
            assert w.lo < -Q("20247329.62328")*B < -Q("20247329.62324")*B < w.hi
            assert z.lo < Q(".2173885220300798")*B < Q(".2173885220300800")*B < z.hi
    heights.sort(key=lambda t: t.lo)
    assert all(s.hi < t.lo for s, t in zip(heights, heights[1:]))
    print("eight event heights and six earlier contact heights separated")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify()
    cover()
