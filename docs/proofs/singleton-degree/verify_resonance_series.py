"""Directed nonvanishing checks for resonance-series.md. Python 3.10+."""
from math import gcd
from fractions import Fraction as Q

from verify_comparison import rate
from verify_constants import jet
from verify_density import PRICES
from verify_maximizer import as_interval as iv
from verify_minima import DATA, box
from verify_switches import small_log


# b, stationary scale, frequencies in increasing order of rate,
# then root and endpoints of the excluded x interval for each rate.
RESONANCES = [
    (2, "1.22274180701175504318873064", 28555, 39876,
     ("1.09931723410629952040538", ".299803045586306", ".329577669748376"),
     ("1.14137090473092818108563", ".288900852692913", ".329742402167343")),
    (4, "3.18648390023623386094103693", 24865, 48521,
     ("1.07992039248511846528114", ".304032655391493", ".328330144017878"),
     ("1.16187629801630464493774", ".284616723150059", ".330688827631391")),
]


def root(u, power, r, radius):
    assert rate(r-radius).hi*power < iv(u).lo
    assert rate(r+radius).lo*power > iv(u).hi
    return box(r, radius)


def phase(b, rho, data, prices, level, n):
    q = rho*Q(1, 2)
    q.inside(".54290" if b == 2 else ".535",
             ".58696" if b == 2 else ".595")
    l, r = map(Q, data[1:])
    eps = Q("1e-12")
    # Outside the two brackets even an outward derivative cannot reach level.
    for edge, sign in [(l-eps, -1), (r+eps, 1)]:
        for h in PRICES:
            v, _, vx, *_ = jet(q, iv(edge), h)
            assert v.hi < level.lo
            if (sign*vx).hi > 0:
                assert (v+vx*vx).hi < level.lo
    # The two inner chords cover the interval.
    mid = (l+r)/2
    for h, inner in zip(prices, [l+eps, r-eps], strict=True):
        for x in (inner, mid):
            assert jet(q, iv(x), h)[0].lo > level.hi
    # Check connectedness across the brackets with the winning price.
    for x, sign, h in [(l, 1, prices[0]), (r, -1, prices[1])]:
        X = box(x, eps)
        assert (jet(q, X, h)[2]*sign).lo > 0
        for j in PRICES:
            if j != h:
                assert jet(q, X, j)[0].hi < level.lo
    length = 1-small_log(box(r, eps)*box(l, eps).inv())*small_log(rho).inv()
    (n*length).inside(".05", ".95")


def verify(b, center, a, d, left, right):
    i, _, height, L, R = DATA[b]
    assert gcd(a, d) == 1
    u = Q(center)
    delta = Q("1e-13")
    box(u, delta).inside(1, b)
    r, s = Q(left[0]), Q(right[0])
    # Verify sign change of d log(rho_i) - a log(rho_{i-1}).
    def velocity_test(t):
        def enclosing(j, p):
            low, high = p-Q("1e-12"), p+Q("1e-12")
            for _ in range(28):
                mid = (low+high)/2
                if rate(mid).hi*b**j < iv(t).lo:
                    low = mid
                else:
                    high = mid
            return root(t, b**j, (low+high)/2, Q("1e-19"))
        lo, hi = enclosing(i, r), enclosing(i-1, s)
        return d*small_log(lo)-a*small_log(hi)

    assert velocity_test(u-delta).hi < 0 < velocity_test(u+delta).lo
    level = iv(height+Q("1e-8"))
    for j, p, data, row, n in [(i, r, left, L, a), (i-1, s, right, R, d)]:
        radius = Q("1e-14")
        root(u-delta, b**j, p, radius)
        rho = root(u+delta, b**j, p, radius)
        phase(b, rho, data, row[2:4], level, n)
    print("ratio", b, "scale", center, "radius 1e-13", "mode", d, -a)
    print("both products of absolute frequency and phase length in (0.05, 0.95)")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for row in RESONANCES:
        verify(*row)
