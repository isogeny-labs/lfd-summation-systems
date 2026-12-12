"""Rational model and derivative checks for Positive gap profiles."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Enable assertions")

h = Q(9, 16)


def check_pair(s, t, d):
    # Signed square root s of the left endpoint. Both coordinates
    # are in the u variable before the curvature rescaling.
    left, right = s*abs(s), t*t
    assert d >= 0 and left < h < right
    alpha = right - 3*t/2
    gl = s**3 if s >= 0 else d*s**3
    dl = 3*(s if s >= 0 else -d*s)/2
    assert alpha-left+dl < 0
    assert gl-t**3-3*t*(left-right)/2 == (right-left)**2/2
    for K in (Q(1), Q(7, 5), Q(13), Q(100)):
        a = alpha/K
        x, y = left/K**2, right/K**2
        assert a-K*y+3*t/(2*K) == 0
        assert a-K*x+dl/K < 0
        assert a*x-K*x*x/2+gl/K**3 == a*y-K*y*y/2+(t/K)**3
        assert (y-x)*K*K == right-left
    return right-left


def active_ties():
    previous = Q(2)
    for i in range(75):
        root = 1+Q(i, 75)
        s = (root**2-1)/4
        t = (1-2*s+root)/2
        assert (t+s)**2 == t+2*s
        gap = check_pair(s, t, Q(0))
        assert 0 < gap < previous
        previous = gap
    print("nonnegative active ties", 75)
    count = 0
    for i in range(1, 33):
        s = Q(i, 256)
        for j in range(16, 25):
            t = 1+Q(j, 32)*s**2
            alpha = t**2-3*t/2
            d = (t**3-t**4-2*s*s*alpha-s**4)/(2*s**3)
            assert 1 < check_pair(-s, t, d) < Q(27, 16)
            count += 1
    print("negative active ties", count)
    print("curvature rescalings", 4*(75+count))


def derivative_changes():
    count = 0
    for j in range(1, 41):
        m = Q(2**j)
        b = m*m
        for eta in (1/m, Q(7, 3), m):
            weight = 4*m*eta/3
            for i in (-4, -1, 1, 4):
                # sqrt(b-x) is rational, with x bounded as b grows.
                r = m+Q(i, 4)/m
                x = b-r*r
                change = 3*weight*(r-m)/2
                assert x*change < 0
                assert abs(change+eta*x) == eta*(r-m)**2 <= eta/b
                count += 1
    print("escaping boundary derivative comparisons", count)


if __name__ == "__main__":
    active_ties()
    derivative_changes()
