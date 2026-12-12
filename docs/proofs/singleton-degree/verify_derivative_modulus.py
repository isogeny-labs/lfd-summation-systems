"""Directed certificates for derivative-modulus.md. Use Python 3.10+."""
from fractions import Fraction as Q
from functools import lru_cache
from math import log

from verify_comparison import rate, sqrt_interval
from verify_constants import (CENTERS, PARTIAL, RESULTS, active, isolate, jet,
                              other_q, pair, reciprocal, width)
from verify_corners import absolute, enclosure, isolated_peak, peak
from verify_density import PRICES, rows_at
from verify_expansions import peaks
from verify_maximizer import B, I, as_interval as iv, hull, residual
from verify_minima import box
from verify_next_terms import ONE, ZERO, add, compose, inv, mul, table, weight
from verify_switches import small_log

LO, HI = Q(".535"), Q(".595")
BOTTOM, TOP = Q(".278"), Q(".345")
LEFT, RIGHT = rate(2*LO), rate(2*HI)
POWERS = (-2, -1, 1, 2)


@lru_cache(None)
def endpoint(q, k, upper):
    v = rate(2*q)*Q(2)**k
    if v.hi < LEFT.lo:
        return LO
    if v.lo > RIGHT.hi:
        return HI
    a, b = .535, .595
    for _ in range(45):
        mid = (a+b)/2
        if 1-2*mid+2*mid*log(2*mid) < v.lo/B:
            a = mid
        else:
            b = mid
    p = Q(a)+(1 if upper else -1)*Q("1e-12")
    if upper:
        assert rate(2*p).lo > v.hi
        return min(HI, p)
    assert rate(2*p).hi < v.lo
    return max(LO, p)


@lru_cache(None)
def partners(a, b, k):
    p, r = endpoint(a, k, False), endpoint(b, k, True)
    assert p <= r
    if p == r:
        assert p == LO or p == HI
        return []
    if r-p > Q(".001"):
        m = (a+b)/2
        return partners(a, m, k)+partners(m, b, k)
    return [(j, z) for j, z, _ in peaks(p, r)
            if z.hi > B*(Q(".217150") if abs(k) == 1 else Q(".216896"))]


def choices(q, x):
    rows = rows_at(q, x)
    for h in PRICES:
        if residual(rows, h-1).hi >= 0 and residual(rows, h).lo <= 0:
            yield h


def possible(q, x, grid):
    if not grid:
        rows = rows_at(q, x)
        for h in range(5, 9):
            r = residual(rows, h)
            if r.lo <= 0 <= r.hi:
                yield h, 0, enclosure(q, x, h)
        return
    y = 2*q*x
    if y.lo > TOP*B:
        return
    y = I(y.lo, min(y.hi, iv(TOP).hi))
    lower = [(h, enclosure(q, x, h)) for h in choices(q, x)]
    for j in choices(q, y):
        g = enclosure(q, y, j)
        for h, f in lower:
            if j <= h and max(g.lo, f.lo) <= min(g.hi, f.hi):
                yield h, j, I(max(g.lo, f.lo), min(g.hi, f.hi))


def cover():
    todo = [(grid, LO, HI, BOTTOM, TOP if not grid else Q(".3085"))
            for grid in (True, False)]
    count = 0
    found = set()
    while todo:
        grid, a, b, l, r = todo.pop()
        count += 1
        q, x = hull(a, b), hull(l, r)
        split = False
        for h, j, f in possible(q, x, grid):
            if f.hi < Q(".216896")*B:
                continue
            for k in POWERS:
                for m, z in partners(a, b, k):
                    if f.hi < z.lo or z.hi < f.lo:
                        continue
                    key = h, j, k, m
                    if key in ROOTS:
                        u, v, _, _ = ROOTS[key]
                        if max(abs(a-u), abs(b-u), abs(l-v), abs(r-v)) < OUTER:
                            found.add(key)
                            continue
                    assert b-a > Q("1e-9"), key
                    split = True
        if split:
            u, v = (a+b)/2, (l+r)/2
            for c, d in [(a, u), (u, b)]:
                for e, f in [(l, v), (v, r)]:
                    todo.append((grid, c, d, e, f))
    print("boxes", count)
    assert found == set(ROOTS)


OUTER = Q("1e-5")
# Switch indices, rate exponent, peak index, q, x, partner coordinate and peak.
DATA = [
    (5, 0, -1, 5, "0.5652854533302628901204408047", "0.3283300623876215069429782206",
     "0.5458864934738638194524819574", "0.3162974611671130915284701554"),
    (5, 0, 1, 7, "0.5551469936750942318898346127", "0.3154465514496989753835875642",
     "0.5785508805593857548629058805", "0.3072533092090199962308190817"),
    (5, 0, 2, 8, "0.5446254485940825843936771402", "0.302076300726629266385256186",
     "0.5905137829275011592999120345", "0.3053861467080179706211656391"),
    (5, 5, 2, 8, "0.5444360667957582390173540907", "0.3029094962736783068382680139",
     "0.5901245785321555501115293459", "0.3054002138391002620888619042"),
    (6, 0, -2, 5, "0.582402606571109352350608635", "0.3230598536284458193549121353",
     "0.5406744784460933751295597969", "0.3161201711516968396038066229"),
    (6, 0, -1, 5, "0.5763272928721687642097733679", "0.3149618397916056229646880253",
     "0.5535961169169550989975675444", "0.3164153266744434245849013209"),
    (6, 0, -1, 6, "0.5762734047028101873339354824", "0.3148899916409307249175737238",
     "0.5535585248478106306799588145", "0.3101352668139057280057500409"),
    (6, 0, 1, 8, "0.5598375799085843797037006695", "0.2929765489552943170379681893",
     "0.5852808879942294607548409076", "0.3055367965146359400340804014"),
    (6, 5, 1, 7, "0.5587842625789606135297059704", "0.294897013530839274258963038",
     "0.5837689702831590540245221236", "0.3071493600881780260261492284"),
    (7, 0, -2, 5, "0.5867002507837190942029488013", "0.3093963385766218690652987463",
     "0.5427689654602519885051860402", "0.3162009159085041987936429837"),
    (7, 5, -1, 5, "0.5647860817068679937434328789", "0.2913225690982453373420440327",
     "0.5455374916718990858510195471", "0.316288056332718700811084068"),
    (8, 6, -2, 5, "0.5782897984166783543069943286", "0.2857365804972931622144795542",
     "0.5386677370705281726238029543", "0.3160308043048143297192959587"),
]
ROOTS = {(h, j, k, m): tuple(map(Q, u)) for h, j, k, m, *u in DATA}


def derivatives(f, g, p, q, s, k):
    slope = p[1]*Q(2)**k*small_log(2*q)*small_log(2*s).inv()
    switch = f[1]-f[2]*(f[1]-g[1])*(f[2]-g[2]).inv()
    return switch, slope


def mixed(key):
    h, j, k, m = key
    u, v, w, y = ROOTS[key]
    d = Q(2)**k
    eps = Q("1e-17")
    # Uniqueness on the covering box, then a narrow existence bracket.
    for rad in (OUTER, eps):
        dx = rad if rad == OUTER else 20*rad
        q, x, s = box(u, rad), box(v, dx), box(w, 4*rad)
        assert rate(2*(w-4*rad)).hi < d*rate(2*(u-rad)).lo
        assert rate(2*(w+4*rad)).lo > d*rate(2*(u+rad)).hi
        p = peak(s, y, 10*rad, m)
        f, g = pair(q, x, h, j)
        a, b = derivatives(f, g, p, q, s, k)
        assert absolute(a-b).lo > B//10000
    for sign in (-1, 1):
        i, l = pair(iv(u), iv(v+sign*dx), h, j)
        assert (sign*(i[0]-l[0])).lo > (f[1]-g[1]).magnitude()*eps
    tiny = Q("1e-22")
    for sign in (-1, 1):
        i, l = pair(iv(u), iv(v+sign*tiny), h, j)
        assert (sign*(i[0]-l[0])).lo > 0
    assert rate(2*(w-tiny)).hi < d*rate(2*u).lo
    assert rate(2*(w+tiny)).lo > d*rate(2*u).hi
    r = peak(box(w, tiny), y, 10*tiny, m)
    diff = jet(iv(u), box(v, tiny), h)[0]-r[0]
    assert diff.magnitude() < absolute(a-b).lo*eps
    z = f[0]
    if j:
        assert active(q, x, h) and active(q, 2*q*x, j)
    isolated_peak(s, box(y, 10*eps), m, z)
    for n in range(-3, 4):
        if not n or (j and n == 1):
            continue
        other = x
        for _ in range(abs(n)):
            other *= 2*q if n > 0 else (2*q).inv()
        if other.lo > TOP*B or other.hi < BOTTOM*B:
            continue
        other.inside(BOTTOM, TOP)
        for price in PRICES:
            z2 = jet(q, other, price)[0]
            if z2.lo > z.hi:
                return z, None
            assert z2.hi < z.lo
    # With the known heights exactly one law can contribute.
    if abs(k) == 1:
        z.inside(".217151", ".217507")
        ratio = 2
    else:
        z.inside(".216897", ".217150")
        ratio = 4
    t = rate(2*q)
    for i in POWERS:
        if i != k and (ratio == 2 or abs(i) == 2):
            width(("mixed", h, i), other_q(t*Q(2)**i), z)
    # Simple switch meets the square root of the height loss.
    c = (reciprocal(f[2])-reciprocal(g[2]))*(x*small_log(2*q)).inv()
    phase = 2*sqrt_interval(2*(-p[5]).inv())*(box(y, 10*eps)*small_log(2*s)).inv()
    scale = 2*small_log(2*q)*(t*(ratio//2)*small_log(iv(2))).inv()
    assert a.lo > 0 or a.hi < 0
    shift = b*reciprocal(a)-1
    mag = absolute(shift)
    coeff = (-scale*c*phase*absolute(a)*reciprocal(b)*reciprocal(b)
             * mag*mag*sqrt_interval(mag))
    return z, (ratio, "-" if shift.hi < 0 else "+", coeff)


def partial(key, q, p, m2, value):
    # Expand the remaining conditional probability at (q, M(q)).
    l, r, prices = PARTIAL[key]
    d = Q(2)**key[2]
    lp = small_log(2*p)
    p1 = d*small_log(2*q)*lp.inv()
    p2 = (d*q.inv()-p1*p1*p.inv())*(2*lp).inv()
    logp = [lp, p1*p.inv(), (p2-p1*p1*p.inv()*Q(1, 2))*p.inv()]

    def end(t, h):
        x = box(Q(t), Q("1e-10"))
        _, a, b, c, e, f = jet(p, x, h)
        z = reciprocal(b)
        u = -a*p1*z
        v = (m2-a*p2-(c*p1*p1+2*e*u*p1+f*u*u)*Q(1, 2))*z
        return x, u*x.inv(), (v-u*u*x.inv()*Q(1, 2))*x.inv(), z*x.inv()

    x, a, b, s = end(l, prices[0])
    y, c, e, t = end(r, prices[-1])
    span = [small_log(y*x.inv()), c-a, e-b]
    _, first, second = mul(span, inv(logp))
    return [value, -first, -second], (s-t)*lp.inv()


def factors(h, j, q, z, m2, ratio):
    result = [ONE, ZERO, ZERO]
    slope = ZERO
    for k in POWERS:
        if ratio == 4 and abs(k) == 1:
            continue
        key = h, j, k
        p = other_q(rate(2*q)*Q(2)**k)
        value = width(key, p, z)
        if key in PARTIAL:
            series, dz = partial(key, q, p, m2, value)
        else:
            series, dz = [value, ZERO, ZERO], ZERO
        slope = slope*value+result[0]*dz
        result = mul(result, series)
    return result, slope


def tangent(h, j, u, v):
    q, x, z, *_ = isolate(h, j, Q(u), Q(v))
    f = table(q, x, 4, h)
    y = 2*q*x if j else x
    g = table(q, y, 4, j or h+1)
    factor = 2*q if j else ONE
    dq = [ZERO, ONE, ZERO, ZERO, ZERO]

    def translate(dx):
        if not j:
            return dx
        return [ZERO]+[2*(q*dx[i]+(dx[i-1] if i > 1 else x))
                       for i in range(1, len(dx))]

    dx = [ZERO]
    gap = f[0][1]-factor*g[0][1]
    for k in range(1, 5):
        change = dx+[ZERO]
        a = compose(f, dq[:k+1], change)[k]
        b = compose(g, dq[:k+1], translate(change))[k]
        dx.append((b-a)*gap.inv())
    _, first, m2, m3, m4 = compose(f, dq, dx)
    assert first.lo <= 0 <= first.hi
    d = sqrt_interval((-m2).inv())
    e = m3*d*d*(-2*m2).inv()
    ell = (m2*e*e+3*m3*d*d*e+m4*d*d*d*d)*(-2*m2*d).inv()
    dq, dx = dq[:3], dx[:3]
    a = inv(compose(f, dq, dx, 0, 1))
    b = inv(mul([factor, 2*ONE if j else ZERO, ZERO],
                compose(g, dq, translate(dx), 0, 1)))
    w = weight(q, x, dq, dx)
    local = mul(w, add(b, a, -1))

    def second(c, u):
        return -w[0]*u*u*(c*u+x.inv()*Q(1, 2))

    bs = second(f[0][2], a[0])-second(g[0][2]*factor*factor, b[0])
    values = []
    for ratio in (2, 4):
        mult = 4//ratio
        prob, dz = factors(h, j, q, z, m2, ratio)
        b0, b1, b2 = mul(local, prob)
        prev = 2*d*b0*mult
        ref = Q(RESULTS[h, j][3 if ratio == 2 else 4])
        prev.inside(ref-Q(".005"), ref+Q(".005"))
        linear = bs*prob[0]-local[0]*dz
        values.append(-mult*(3*ell*b0+3*d*e*b1+d*d*d*b2+4*d*linear))
    return z, values


# Height, ratio-two and ratio-four coefficients. Upper side only at G65/1/7.
OLD = {
    (5, 0): (70319516567, 35159758283),
    (6, 0): (264439396622, 132219698311),
    (7, 0): (160559199, 89221805),
    (8, 0): (0, 19116657),
    (6, 5): (13233417197, -228274310),
    (7, 5): (-461222344, -230611172),
}
NEW = {
    (5, 0, -1, 5): (".217222148271", 440769368, 0),
    (5, 0, 1, 7): (".217374035246", -18809919339, 0),
    (5, 0, 2, 8): (".217000429793", 0, 0),
    (5, 5, 2, 8): (".217016631326", 0, -643399203),
    (6, 0, -2, 5): (".217059973681", 0, 101780908),
    (6, 0, -1, 5): (".217361308145", 2911053167, 0),
    (6, 0, -1, 6): (".217363130034", 886900565, 0),
    (6, 0, 1, 8): (".217191102383", 0, 0),
    (6, 5, 1, 7): (".217238174698", -39970299281, 0),
    (7, 0, -2, 5): (".217131779864", 0, 999877689),
    (7, 5, -1, 5): (".217213011293", -2791914051, 0),
    (8, 6, -2, 5): (".216982784082", 0, -537102201),
}


def verify():
    assert OLD.keys() == RESULTS.keys()
    assert ROOTS.keys() == NEW.keys()
    assert RIGHT.hi < 8*LEFT.lo
    cover()
    heights = []
    counts = [0, 0]

    def record(key, z, side, values, center, a, b):
        eps = Q("1e-12")
        z.inside(Q(center)-eps, Q(center)+eps)
        assert all(abs(Q(center)-v) > 2*eps for v in heights)
        heights.append(Q(center))
        for i, (x, n) in enumerate(zip(values, (a, b))):
            if not n:
                assert x.magnitude() == 0
                continue
            counts[i] += 1
            rad = 10000 if (key, i) == ((6, 5), 0) else 20
            x.inside(n-rad, n+rad)
            assert 2000*rad < abs(n)-rad
            if key != (6, 0):
                assert abs(n)+rad < OLD[6, 0][i]-20
        print(key, center, side, a, b)

    for h, j, u, v in CENTERS:
        if (h, j) in OLD:
            z, values = tangent(h, j, u, v)
            record((h, j), z, "-", values, RESULTS[h, j][0], *OLD[h, j])
    for key in ROOTS:
        z, result = mixed(key)
        values = [ZERO, ZERO]
        side = "hidden"
        if result:
            ratio, side, coeff = result
            assert side == ("+" if key == (6, 5, 1, 7) else "-")
            values[ratio//2-1] = coeff
        record(key, z, side, values, *NEW[key])
    assert counts == [11, 10]
    print("nonzero centers", *counts, "unique maximum P6 on the lower side")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify()
