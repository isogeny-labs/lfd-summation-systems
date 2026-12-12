"""Exact model checks for Adaptive scaling of collapsing phase gaps."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Enable assertions")

H = Q(9, 16)


def active_penalty_ties():
    """Produce exact global ties with a finite penalty below a positive boundary."""
    count = 0
    for extra in (16, 32, 64):
        last_gap = Q(2)
        for k in range(1, 65):
            a = 2 - Q(1, 2**k)
            s = (a*a-1)/4
            t0 = (1-2*s+a)/2
            # Lower the right position a little from its hard-boundary value.
            t = t0 - Q(1, 2**(8*k+extra))
            left, right = s*s, t*t
            alpha = right - 3*t/2
            force = left - 3*s/2 - alpha
            value = (alpha*(left-right) - (left**2-right**2)/2
                     + s**3-t**3)
            assert 0 < s < Q(3, 4) < t < t0 and force > 0 and value > 0
            distance = 3*value/(2*force)
            boundary = left + distance
            weight_sq = 4*force**2/(9*distance)
            assert weight_sq > 4**k
            assert left < boundary < H < right
            # Both sides of each squared equation are positive.
            assert weight_sq*distance**3 == value**2
            assert 9*weight_sq*distance == 4*force**2
            assert alpha < 0 and 9*weight_sq*boundary > 4*alpha**2
            assert -1 + 3/(4*s) - force/(2*distance) < 0
            assert alpha-boundary+3*s/2+3*distance/(4*s) < 0
            assert 0 < right-left < last_gap
            last_gap = right-left
            count += 1
    print("finite penalty ties near the inflection", count)


def check_curvature():
    """Test the exact derivative and value changes after removal of the affine part."""
    count = 0
    for k in range(1, 81):
        for D in (1+Q(1, 2**k), Q(2**k), Q(2**(10*k))):
            for share in (Q(1), Q(1, 3), Q(2, 3)):
                m = Q(2**(k+2))
                gamma = m*m
                b = gamma/D**2
                rate = (1-1/D)*share
                weight = 4*m*rate/3
                assert gamma >= H*weight**2
                assert 3*weight/(4*(m/D)) == share*(D-1)
                for i in (-4, -1, 1, 4):
                    root = m + Q(i, 4)/m
                    u = gamma-root**2
                    x = u/D**2
                    assert b > x and (root/D)**2 == b-x and abs(u) < 3
                    diff = 3*weight*(root-m)/2
                    assert diff == D*(3*weight*(root/D-m/D)/2)
                    assert abs(diff+rate*u) <= rate/gamma
                    residual = -weight*(root**3-m**3) - 3*weight*m*u/2
                    assert abs(residual+rate*u*u/2) <= 2*rate/gamma
                    count += 1
    print("adaptive curvature derivative and value comparisons", count)


if __name__ == "__main__":
    active_penalty_ties()
    check_curvature()
