"""Exact checks for Sharp limsup at the coincident aspect."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def coefficient(v):
    return v*(v*v-3)/(3*v*v-1)


def positions(v):
    s = 3*v/(3*v*v-1)
    t = v*s
    return -s*s, t*t


def check_tangents():
    ties = tests = 0
    previous_d, previous_gap = Q(0), Q(27, 16)
    for i in range(68, 0, -1):
        # Make both v and sqrt(1+v^2) rational.
        z = Q(i, 256)
        v = (1-z*z)/(2*z)
        hyp = (1+z*z)/(2*z)
        assert v*v > 3 and 1+v*v == hyp*hyp
        d = coefficient(v)
        m = 3*v*hyp/(2*(3*v*v-1))
        u_star = v*v/(1+v*v)
        a, b = positions(v)
        s, t = 3*v/(3*v*v-1), 3*v*v/(3*v*v-1)
        assert 1 < t < Q(9, 8) and s > 0
        alpha = t*t-3*t/2
        assert alpha == -s*s-3*d*s/2
        assert alpha*a-a*a/2-d*s**3 == alpha*b-b*b/2+t**3
        gap = b-a
        assert 4*m*m == gap and u_star*gap == b
        assert previous_d < d and 1 < gap < previous_gap
        previous_d, previous_gap = d, gap
        c = min(Q(1, 4), m-Q(1, 2))
        assert c > 0
        ties += 1
        # Rational square roots of u and 1-u along the quarter circle.
        for w in [Q(k, 64) for k in range(65)] + [z]:
            p, q = (1-w*w)/(1+w*w), 2*w/(1+w*w)
            u = p*p
            assert p*p+q*q == 1
            left = p**3-d*q*(Q(1, 2)+u)
            right = p*(Q(3, 2)-u)-d*q**3
            assert m-min(left, right) >= c*abs(u-u_star)
            if u == u_star:
                assert left == right == m
                derivative = Q(3, 4)/p-3*p/2+3*d*q/2
                assert derivative == -3/(8*p*(2*u-Q(1, 2)))
            tests += 1
    print("rational two-sided ties", ties)
    print("stability comparisons", tests)


def interval(label, low, high):
    unit = 10**12
    a, b = low*unit//1, -(-high*unit//1)
    assert low < high and b == a+1
    print(label, "times 10^12 between", a, "and", b)


def certify():
    # q=sqrt(r0), (1+q^2)^(3/2)=2+q^3.
    def quartic(q):
        return 3*q**4-4*q**3+3*q*q-3

    def d2(q):
        return ((q*q+q-1)/(1+q*q))**5

    lo, hi = Q(1), Q(2)
    for _ in range(144):
        mid = (lo+hi)/2
        if quartic(mid) < 0:
            lo = mid
        else:
            hi = mid
    assert quartic(lo) < 0 < quartic(hi)
    dl, dh = d2(lo), d2(hi)
    vl, vh = Q(7, 4), Q(4)
    assert 0 < coefficient(vl)**2 < dl < dh < coefficient(vh)**2
    for _ in range(80):
        mid = (vl+vh)/2
        candidate = coefficient(mid)**2
        if candidate < dl:
            vl = mid
        else:
            assert candidate > dh
            vh = mid
    assert coefficient(vl)**2 < dl < dh < coefficient(vh)**2
    al, bh = positions(vl)
    ah, bl = positions(vh)
    interval("v", vl, vh)
    interval("left offset", al, ah)
    interval("right offset", bl, bh)
    interval("limsup", bl-ah, bh-al)
    assert Q(1387204086059, 10**12) < bl-ah < bh-al < Q(1387204086060, 10**12)


if __name__ == "__main__":
    check_tangents()
    certify()
