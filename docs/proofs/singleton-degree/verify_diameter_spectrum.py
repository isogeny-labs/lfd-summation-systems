"""Exact checks for Full spectrum of phase diameters."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def remainders():
    # L=1. Compare squares with (3 sqrt(3)/8)^2.
    cap = Q(27, 64)
    for i in range(1025):
        u = Q(i, 1024)
        left2 = u**3
        right2 = u*(Q(3, 2)-u)**2
        assert min(left2, right2) <= cap
        assert (min(left2, right2) == cap) == (u == Q(3, 4))
    # Parametrize sqrt(u) and sqrt(u-1) by rational numbers.
    for i in range(1, 1025):
        v = Q(i, 1024)
        t, s = (1/v+v)/2, (1/v-v)/2
        assert t*t-s*s == 1 and 0 <= s < t
        left = t**3-s**3-3*s/2
        right = s**3-t**3+3*t/2
        assert 0 < right <= Q(1, 2) and left >= right
        assert (right == Q(1, 2)) == (v == 1)
    print("tangent comparisons", 1025+1024)


def tie(b, s, t):
    # For b <= 0, s=0. Otherwise b=s^2.
    assert s >= 0 and max(b, 0) == s*s
    gap = t*t-b
    alpha = t*t-3*t/2
    derivative = alpha-b+3*s/2
    assert t > Q(3, 4) and alpha < 0 and gap > 0
    assert alpha*b-b*b/2+s**3 == alpha*t*t-t**4/2+t**3
    assert derivative <= 0
    assert (derivative == 0) == (gap == Q(27, 16))
    if derivative == 0:
        assert b == Q(-27, 64) and t*t == Q(81, 64)
    for x, y, ratio in product((Q(1, 3), Q(7, 2)), (Q(1, 7), Q(4)),
                               (Q(1, 8), Q(1, 2), Q(9, 10))):
        d = y*ratio
        h0 = x*b/d
        initial = alpha-y*b/d
        assert (y*gap-d*derivative)/x > 0
        for shift in (-Q(1, 19), Q(0), Q(1, 11)):
            h = h0+shift
            assert initial+y*h/x == alpha+y*shift/x
            assert d*h/x == b+d*shift/x
    return gap


def families():
    gaps = []
    for i in range(129):
        q = Q(i, 128)
        t = (9-q*q)/8
        gap = t*(3-q)/2
        b = t*t-gap
        assert b <= 0 and gap**2-3*t*gap+2*t**3 == 0
        assert tie(b, Q(0), t) == gap
        gaps.append(gap)
    assert gaps[-1] == 1
    for i in range(1, 128):
        v = 1+Q(i, 256)
        s, t = v*v-v, 2*v-v*v
        assert 0 < s < t and (s+t)**2 == t+2*s
        gap = tie(s*s, s, t)
        assert gap == v*v*(3-2*v)
        gaps.append(gap)
    assert gaps[0] == Q(27, 16) and gaps[-1] > 0
    assert all(a > b for a, b in zip(gaps, gaps[1:]))
    print("nonpositive and positive boundary ties", 129, 127)
    print("crossing signs", len(gaps)*12)
    print("slope and boundary translations", len(gaps)*36)


if __name__ == "__main__":
    remainders()
    families()
