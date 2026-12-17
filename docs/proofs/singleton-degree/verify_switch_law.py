"""Exact checks for the two-maximum model and the generic covering bound."""
from fractions import Fraction as F


def check_model(k, a):
    # k is the positive curvature magnitude, a the fractional coefficient.
    slope = -27*a*a/(64*k)
    left = slope/k
    root = 9*a/(8*k)
    right = root**2
    assert right-left == 27*a*a/(16*k*k)
    assert slope == k*right-3*a*root/2
    assert -k+3*a/(4*root) == -k/3
    value = slope*left-k*left**2/2
    assert value == slope*right-k*right**2/2+a*root**3
    # At the critical slope, the positive-side deficit factors exactly.
    for i in range(25):
        r = i*a/(8*k)
        deficit = value-(slope*r*r-k*r**4/2+a*r**3)
        quotient = k*r**2/2+a*r/8+9*a**2/(128*k)
        assert deficit == (r-root)**2 * quotient
        assert quotient > 0
        assert (deficit == 0) == (i == 9)


def check_coverage():
    count = 0
    # For the linear model T_j(r)=j*r on [0,1], intervals of radius j^(-M)
    # in the image pull back to disjoint intervals with two endpoint halves.
    for j in range(3, 100):
        for m in (1, 2, 4, 8, 16):
            radius = F(1, j**(m+1))
            assert 2*radius < F(1, j)
            mass = sum(min(1, F(i, j)+radius)-max(0, F(i, j)-radius)
                       for i in range(j+1))
            assert mass == F(2, j**m)
            count += 1
    print("linear covering checks", count)


def check_stationary():
    # Exact stationary aspect examples. Write sqrt(x0-1)=v, sqrt(x0-r)=w.
    # Set v/w=t and w^2=1/(2t+1), then r=(t^2+2t)/(2t+1).
    for t in range(2, 202):
        scale = F(1, 2*t+1)
        x = (t+1)**2*scale
        r = (t*t+2*t)*scale
        assert r > 1 and r < x < r+1
        assert x-1 == t*t*scale and x-r == scale
        assert x-r == 1/(scale*(2*t+1)**2)
        assert (x-r)*r < 1
    print("stationary rectangle checks", 200)


if __name__ == "__main__":
    for i in range(1, 25):
        for j in range(1, 25):
            check_model(F(i, 7), F(j, 11))
    print("maximizer pairs", 24*24)
    print("positive-side deficit checks", 25*24*24)
    check_stationary()
    check_coverage()
