"""Finite checks for endpoints.md, Python 3.10+ with assertions enabled."""
from functools import lru_cache
from fractions import Fraction as Q

from verify_large_pool import S, upper
from verify_maximizer import as_interval, branch, hull, terms, B


BANDS = [(2, Q("1.0995"), Q("1.142")), (4, Q("1.08"), Q("1.1622"))]


def rate(rho, n):
    y = rho-1
    assert 0 < y < 1
    return sum((-y)**j/(j*(j-1)) for j in range(2, n+1))


def bands():
    for b, r, s in BANDS:
        assert rate(s, 15) > b*rate(r, 16) > 0
        print("ratio", b, "rate band certified")


PRICES = range(4, 10)
LOW = {2: 21713, 4: 21688}
HIGH = {2: 21717, 4: 21692}


def curvature():
    for a, b in [(540, 561), (561, 582)]:
        for c, d in [(260, 320), (320, 380)]:
            q = hull(Q(a, 1000), Q(b, 1000))
            x = hull(Q(c, 1000), Q(d, 1000))
            rows = terms(q, x)
            for h in PRICES:
                _, _, _, qq, _, xx = branch(q, x, rows, h)
                assert qq.hi < 0 and xx.hi < 0
    print("separate concavity on 4 boxes for 6 prices")


@lru_cache(maxsize=8192)
def prices(rho, x):
    assert Q(".54") <= rho/2 <= Q(".582")
    assert Q(".26") <= x <= Q(".38")
    q, z = as_interval(rho/2), as_interval(x)
    rows = terms(q, z)
    return [branch(q, z, rows, h)[0].lo for h in PRICES]


def passes(b, r, s, a, d):
    # Three grid representatives, with a common price on all four corners.
    for lo, hi in [(a, d), (a/s, d/r), (a*r, d*s)]:
        if lo < Q(".26") or hi > Q(".38"):
            continue
        choices = set(range(len(PRICES)))
        for rho, x in [(r, lo), (s, hi), (r, hi), (s, lo)]:
            vals = prices(rho, x)
            choices = {i for i in choices if 100000*vals[i] > LOW[b]*B}
            if not choices:
                break
        if choices:
            return True
    return False


def lower():
    for b, r, s in BANDS:
        todo = [(r, s, Q(".30"), Q(".30")*s, 0)]
        tested = depth = 0
        while todo:
            lo, hi, a, d, level = todo.pop()
            tested += 1
            depth = max(depth, level)
            if passes(b, lo, hi, a, d):
                continue
            assert level < 18, (lo, hi, a, d)
            mid, half = (lo+hi)/2, (a+d)/2
            for p, q in [(lo, mid), (mid, hi)]:
                for c, e in [(a, half), (half, d)]:
                    todo.append((p, q, c, e, level+1))
        print("ratio", b, "lower boxes", tested, "max depth", depth)


def exterior():
    todo = [(0, S, S*2 >> i, S*4 >> i) for i in range(17)]
    tested = 0
    while todo:
        a, b, c, d = todo.pop()
        tested += 1
        if 105*S < 200*a and 200*b < 122*S:
            continue
        if 100000*upper(a, b, c, d) < 21688*S:
            continue
        mid, half = (a+b)//2, (c+d)//2
        assert a < mid < b and c < half < d
        for q1, q2 in [(a, mid), (mid, b)]:
            for x1, x2 in [(c, half), (half, d)]:
                todo.append((q1, q2, x1, x2))
    print("exterior boxes", tested)


# Values are (level, lower endpoint of a 10^-9 root interval, grid anchor).
WITNESSES = [
    (2, Q("1.228"), [(6, "1.202191903", ".33265"),
                     (7, "1.141681253", ".329768"),
                     (8, "1.099533926", ".329572"),
                     (9, "1.070054423", ".30522")]),
    (4, Q("3.221"), [(4, "1.162772634", ".330712"),
                     (5, "1.080357637", ".303977")]),
]


def certify_grid(b, lo, hi, anchor):
    # Work in units 1/S and round each geometric step outwards.
    left, right = lo.numerator, lo.denominator
    top, bottom = hi.numerator, hi.denominator
    a, d = lo*S//2, -(-hi*S//2)
    start, end = anchor*S//1, -(-anchor*S//1)
    steps = 0
    for sign in (1, -1):
        x, y = start, end
        while x <= 4*S and y >= S >> 15:
            if sign == 1 or x != start:
                value = upper(a, d, max(x, S >> 15), min(y, 4*S))
                assert value*100000 < HIGH[b]*S, (b, lo, x/S, value/S)
                steps += 1
            if sign == 1:
                x, y = x*left//right, -(-y*top//bottom)
            else:
                x, y = x*bottom//top, -(-y*right//left)
            assert 0 < x <= y and steps < 400
    return steps


def witnesses():
    for b, u, rows in WITNESSES:
        indices = [row[0] for row in rows]
        assert 1 <= u <= b
        assert indices == list(range(indices[0], indices[-1]+1))
        assert u/b**(indices[0]-1) > rate(Q("1.22"), 16)
        assert u/b**(indices[-1]+1) < rate(Q("1.05"), 15)
        for i, start, anchor in rows:
            lo = Q(start)
            hi = lo+Q("1e-9")
            assert Q("1.05") < lo < hi < Q("1.22")
            assert rate(lo, 16) < u/b**i < rate(hi, 15)
            count = certify_grid(b, lo, hi, Q(anchor))
            print("ratio", b, "level", i, "grid points", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    bands()
    curvature()
    lower()
    exterior()
    witnesses()
