"""Rational interval checks for Global phase multiplicity and nested scales."""
from fractions import Fraction as Q
from math import isqrt

LEFT, RIGHT = -Q(27, 64), Q(81, 64)


def roots(x):
    # Absolute width 2**-2048, even for large translated arguments.
    assert x >= 0
    unit = 1 << 2048
    n = isqrt((x.numerator * unit**2) // x.denominator)
    lo, hi = Q(n, unit), Q(n+1, unit)
    assert lo**2 <= x < hi**2
    return lo, hi


def smooth_test(v, root, contacts, scale, alpha, error):
    # Subtract each negative fractional term's value and tangent at 0.
    # 'root' is the exact square root of the positive part of v.
    assert root >= 0 and root**2 == max(v, 0)
    value = alpha*v-v*v/(2*scale)+root**3
    slope = alpha-v/scale+3*root/2
    low_value = high_value = value
    low_slope = high_slope = slope
    for weight, center_root in contacts:
        # center_root = scale * sqrt(original contact location)
        center = center_root**2
        assert center > v
        lo, hi = roots(center-v)
        low_slope += 3*weight*(lo-center_root)/2
        high_slope += 3*weight*(hi-center_root)/2
        tangent = center_root**3-3*center_root*v/2
        low_value += weight*(tangent-(center-v)*hi)
        high_value += weight*(tangent-(center-v)*lo)
    target = alpha*v-v*v/2+root**3
    assert alpha-v+3*root/2 == 0
    assert target-error < low_value <= high_value < target+error
    assert -error < low_slope <= high_slope < error


def nested_grid():
    count = 0
    for i in (3, 4, 6, 9, 15, 32, 64, 128):
        for j in (3, 5, 7, 11, 19, 31, 67, 128):
            big, small = Q(2**i), Q(2**j)
            beta = 1/(9*big**2)
            k = 9*big**2/4
            chi = 1/(9*small**2*k**2)
            h = 9*small**2*k/4
            assert 16*k**2*beta == 9*big**2
            assert 16*h**2*chi == 9*small**2
            u1, u2, u3, u4 = LEFT/h**2, RIGHT/h**2, 1/k**2, Q(1)
            assert u1 < 0 < u2 < chi < u3 < beta < u4
            assert (u2-u1)*h**2 == Q(27, 16)
            assert 1-(u3-u2)*k**2 == RIGHT*(k/h)**2
            assert 1-(u4-u3) == 1/k**2
            # At v=1 the earlier contact has switched off.
            smooth_test(Q(1), Q(1), [(big, k/(3*big))],
                        k, -Q(1, 2), 4/k)
            # Its unadjusted penalty magnitude at v=0.
            assert small*(1/(3*small))**3 == 1/(27*small**2)
            pair = [(big, h/(3*big)), (small, h/(3*small*k))]
            for v, root in ((LEFT, Q(0)), (RIGHT, Q(9, 8))):
                smooth_test(v, root, pair, h, LEFT, 8*k/h)
            count += 1
    print("independent weight pairs", count)
    print("value and slope enclosures", 3*count)


def weak_exclusion():
    def objective(x, root):
        return LEFT*x-x*x/2+root**3
    target = objective(LEFT, Q(0))
    assert target == objective(RIGHT, Q(9, 8)) > 0
    # On [0,9/16] convexity bounds the maximum by the endpoint values.
    best = max(objective(Q(0), Q(0)), objective(Q(9, 16), Q(3, 4)))
    assert best == Q(27, 1024) < target
    print("weak contact exclusion deficit", target-best)


if __name__ == "__main__":
    weak_exclusion()
    nested_grid()
