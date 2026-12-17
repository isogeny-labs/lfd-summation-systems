"""Directed certificates for analyticity.md, Python 3.10+ with assertions."""
from fractions import Fraction as Q
from functools import lru_cache

from verify_comparison import rate
from verify_constants import RESULTS, active, jet, other_q, pair, reciprocal, width
from verify_corners import TABLE, absolute
from verify_density import PRICES
from verify_derivative_modulus import (BOTTOM, HI, LEFT, LO, NEW, RIGHT, TOP, endpoint,
                                       possible)
from verify_maximizer import B, as_interval as iv, hull
from verify_minima import DATA as MINIMA, box
from verify_switches import small_log


@lru_cache(None)
def ties(a, b, l, r, grid):
    return list(possible(hull(a, b), hull(l, r), grid))


def halves(a, b):
    c = (a+b)/2
    return [(a, c), (c, b)]


def cover(k):
    cutoff = B*Q(".217150" if k == 1 else ".216896")
    types = [(False, BOTTOM, TOP), (True, BOTTOM, Q(".3085"))]
    todo = [(LO, HI, *x, *y) for x in types for y in types]
    count = 0
    found = set()
    while todo:
        a, b, first, l, r, second, u, v = todo.pop()
        count += 1
        c = endpoint(a, k, False)
        d = endpoint(b, k, True)
        assert c <= d
        if c == d:
            assert c == HI
            continue
        split = False
        for h, j, f in ties(a, b, l, r, first):
            if f.hi < cutoff:
                continue
            for i, m, g in ties(c, d, u, v, second):
                if max(cutoff, f.lo, g.lo) > min(f.hi, g.hi):
                    continue
                key = (k, h, j, i, m)
                for index, (lab, q, x, _, y) in enumerate(ROOTS):
                    if lab != key:
                        continue
                    if max(abs(a-q), abs(b-q), abs(l-x), abs(r-x),
                           abs(u-y), abs(v-y)) < OUTER:
                        found.add(index)
                        break
                else:
                    assert b-a > Q("1e-10"), key
                    split = True
        if split:
            for s, t in halves(a, b):
                for x, y in halves(l, r):
                    for z, w in halves(u, v):
                        todo.append((s, t, first, x, y, second, z, w))
    print("rate ratio", 2**k, "boxes", count)
    assert found == {i for i, (key, *_) in enumerate(ROOTS) if key[0] == k}


OUTER = Q("1e-6")
# k, two price labels per tie (zero means exact fill), q, x, p, y.
DATA = [
    (1, 5, 0, 6, 0, "0.553713241255569016474610817", "0.313624295434672500168539938",
     "0.5764951934273620718240257203", "0.3151856970918282201754551515"),
    (1, 5, 0, 7, 6, "0.548024191290231339416878994", "0.3063943703019379076849148399",
     "0.5683450937218071729659093807", "0.2897622396177121545467162221"),
    (1, 6, 0, 7, 0, "0.5598080365132851140589219794", "0.2929371812044270467240205236",
     "0.5852384768587203320740517702", "0.3073587692873119505048297535"),
    (1, 6, 5, 6, 0, "0.5557668660435379162851600639", "0.2964118549261515358646205098",
     "0.5794398524194538164689684025", "0.319111276254741279020449104"),
    (1, 6, 5, 7, 0, "0.5511557334752022437082021689", "0.298921967380176031713646841",
     "0.5728299830161406206513163892", "0.2900574744618794333635967671"),
    (1, 6, 5, 7, 0, "0.5587040058180749753904794026", "0.2949362517204918417865698241",
     "0.583653785663023521661545217", "0.3051495597268659737810429081"),
    (1, 6, 5, 7, 6, "0.549658616518244903318343679", "0.2998025410541764314984275819",
     "0.5706854515993788168255583891", "0.2889005679992890799375025506"),
    (2, 5, 0, 7, 0, "0.5442314844631149579632340147", "0.3015758633142448664847802648",
     "0.5897041814307905144751875908", "0.313582431163573972407335074"),
    (2, 5, 0, 8, 0, "0.5444369368958820411893083282", "0.3018368389510898141620121079",
     "0.5901263666074785139226593855", "0.2997914555093314523033220938"),
    (2, 5, 5, 6, 0, "0.5414999054172950178841315034", "0.303650981153272003831941604",
     "0.5840956787707287845506473496", "0.3253156292588390637903987469"),
    (2, 5, 5, 7, 0, "0.5439778613309302059097905564", "0.3030264533529152493228261233",
     "0.5891830771054476706514963371", "0.3128563725995150843564215804"),
    (2, 5, 5, 8, 0, "0.5440443249535602864653051499", "0.3030095169177350747492901038",
     "0.5893196287810874550415460556", "0.2986203909878471471279249538"),
    (2, 5, 5, 9, 6, "0.5399601958838536328107679777", "0.3040322193326326917376399372",
     "0.5809381482728653548583868017", "0.2846164617896573432442017501"),
]
ROOTS = [((k, h, j, i, m), *map(Q, row)) for k, h, j, i, m, *row in DATA]


def slope(q, x, h, j):
    f, g = pair(q, x, h, j)
    return f[1]-f[2]*(f[1]-g[1])*(f[2]-g[2]).inv()


def bracket(u, v, du, dv, h, j):
    q, x = box(u, du), box(v, dv)
    f, g = pair(q, x, h, j)
    assert f[2].lo > g[2].hi
    for sign in (-1, 1):
        a, b = pair(iv(u), iv(v+sign*dv), h, j)
        assert (sign*(a[0]-b[0])).lo > (f[1]-g[1]).magnitude()*du
    return f[0]


def winner(q, x, h, j, z):
    if j:
        assert active(q, x, h) and active(q, 2*q*x, j)
    for n in range(-3, 4):
        if not n or (j and n == 1):
            continue
        y = x
        for _ in range(abs(n)):
            y *= 2*q if n > 0 else (2*q).inv()
        if y.lo > TOP*B or y.hi < BOTTOM*B:
            continue
        y.inside(BOTTOM, TOP)
        for price in PRICES:
            val = jet(q, y, price)[0]
            if val.lo > z.hi:
                return False
            assert val.hi < z.lo
    return True


def coefficient(q, x, h, j):
    f, g = pair(q, x, h, j)
    return (reciprocal(f[2])-reciprocal(g[2]))*(x*small_log(2*q)).inv()


def crossing(row):
    key, u, v, w, t = row
    k, h, j, i, m = key
    d = 2**k
    eps = Q("1e-17")
    for rad in (OUTER, eps):
        dx = rad if rad == OUTER else 20*rad
        q, x = box(u, rad), box(v, dx)
        p, y = box(w, 4*rad), box(t, dx)
        for sign in (-1, 1):
            assert (sign*(rate(2*(w+4*rad*sign))-d*rate(2*(u+rad*sign)))).lo > 0
        a = slope(q, x, h, j)
        b = slope(p, y, i, m)*d*small_log(2*q)*small_log(2*p).inv()
        assert absolute(a-b).lo > B//10000
    z = bracket(u, v, eps, dx, h, j)
    bracket(w, t, 4*eps, dx, i, m)
    tiny = Q("1e-23")
    for sign in (-1, 1):
        assert (sign*(rate(2*(w+tiny*sign))-d*rate(2*u))).lo > 0
    diff = bracket(u, v, 0, 10*tiny, h, j)-bracket(w, t, tiny, 10*tiny, i, m)
    assert diff.magnitude() < absolute(a-b).lo*eps
    if not (winner(q, x, h, j, z) and winner(p, y, i, m, z)):
        return z, None
    r = rate(2*q)
    for n in (-2, -1, 1, 2):
        if n != k and n % k == 0:
            width(("crossing", h, n), other_q(r*Q(2)**n), z)
    phase = coefficient(q, x, h, j)*coefficient(p, y, i, m)
    scale = 2*small_log(2*q)*(r*k*small_log(iv(2))).inv()
    gap = absolute(reciprocal(a)-reciprocal(b))
    return z, phase*scale*absolute(a*b)*gap*gap*gap


# Centers for the heights and for J. None means a translated point wins.
EXPECTED = [
    (".217355534634", -264231319549),
    (".217181840418", -139346514974),
    (".217189448933", None),
    (".217230542467", -121419726113),
    (".217178479328", -790456807),
    (".217238235356", -194295650711746),
    (".217150634138", 96364395007),
    (".216975593875", None),
    (".216988645015", None),
    (".216942612796", -5069122699),
    (".217006291714", -15510505830),
    (".217007819221", -6351512821),
    (".216896421820", 33452475060),
]


def label(h, j):
    return f"G{h}{j}" if j else f"P{h}"


def catalogue():
    events = {2: [], 4: []}
    heights = []

    def record(b, name, z, dz, power, side, coefficient, error):
        z, dz, coefficient, error = map(Q, (z, dz, coefficient, error))
        assert 2000*error < abs(coefficient)-error
        assert 2*dz < Q("1e-8")
        assert MINIMA[b][2]+Q("1e-14") < z-dz
        assert z+dz < Q(".217507")
        events[b].append((z, name, dz, power, side, coefficient, error))

    for (h, j), (z, _, _, a, c) in RESULTS.items():
        for b, value in [(2, a), (4, c)]:
            if Q(value):
                record(b, label(h, j), z, "1e-13", "1/2", "-", value, ".005")
    for name, (z, a, c) in TABLE.items():
        for b, value in [(2, a), (4, c)]:
            if value:
                record(b, name, z, "1e-11", "1", "+", value, 1)
    for key, (z, a, c) in NEW.items():
        h, j, k, m = key
        sign = 1 if key == (6, 5, 1, 7) else -1
        for b, value in [(2, a), (4, c)]:
            if value:
                record(b, f"{label(h,j)}/{k}/{m}", z, "1e-12", "3/2",
                       "+" if sign > 0 else "-", Q(2*sign*value, 3), Q(40, 3))

    for index, (root, expected) in enumerate(zip(ROOTS, EXPECTED, strict=True), 1):
        key, q, x, p, y = root
        k, h, j, i, m = key
        b = 2**k
        center, jump = expected
        z, value = crossing(root)
        eps = Q("1e-12")
        z.inside(Q(center)-eps, Q(center)+eps)
        if b == 4:
            assert z.hi < Q(".217150")*B
        heights.append(z)
        if jump is None:
            assert value is None
            print("hidden", key, center)
            continue
        err = 6000 if index == 6 else 2
        value.inside(jump-err, jump+err)
        if index in (7, 13):
            _, _, height, left, right = MINIMA[b]
            for row, r, s, a, c in [(left, q, x, h, j), (right, p, y, i, m)]:
                assert row[2:4] == (a, c)
                assert abs(row[0]/2-r)+Q("1e-14") < OUTER
                assert abs(row[1]-s)+Q("1e-14") < OUTER
            z.inside(height-Q("1e-14"), height+Q("1e-14"))
            assert value.lo > 0
            print("endpoint", b, center, jump, err)
        else:
            assert value.hi < 0
            record(b, f"{label(h,j)}:{label(i,m)}", center, eps, "2", "+",
                   Q(jump, 2), Q(err, 2))
    heights.sort(key=lambda t: t.lo)
    assert all(a.hi < c.lo for a, c in zip(heights, heights[1:]))
    for b, rows in events.items():
        rows.sort()
        assert len(rows) == (20 if b == 2 else 19)
        assert all(a[0]+a[2] < c[0]-c[2] for a, c in zip(rows, rows[1:]))
        print("ratio", b, "interior centers", len(rows))
        print("event height radius exponent side coefficient radius")
        for z, name, dz, power, side, coefficient, error in rows:
            assert (z*10**13).denominator == 1
            print(name, f"0.{int(z*10**13):013d}", dz, power, side, coefficient, error)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert RIGHT.hi < 8*LEFT.lo
    assert Q("1.07")**4*BOTTOM > TOP
    for k in (1, 2):
        cover(k)
    catalogue()
