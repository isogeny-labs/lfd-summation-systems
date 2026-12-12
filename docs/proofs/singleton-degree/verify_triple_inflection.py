"""Exact checks for Three maximizing phases near the inflection."""
from fractions import Fraction as Q
from math import isqrt

ONE = Q(1)


def enclose(function):
    low, high = ONE, Q(2)
    assert function(low) < 0
    while function(high) <= 0:
        high *= 2
    for _ in range(160):
        mid = (low + high)/2
        if function(mid) < 0:
            low = mid
        else:
            high = mid
    assert function(low) < 0 <= function(high)
    return low, high


def check_profile(x):
    assert (1+x)**2 > 2 and 2*x < 1
    z = (1-2*x)*(1+x)/(2*(1-x))
    g = z-1
    a = x*x/2
    k = (1-x*x)/3  # L sqrt(z)
    assert 0 < 4*z < 1-x*x and 0 < k
    assert a-ONE/2+3*k/2 == 0
    target = a*x-x**3/6
    assert -a+ONE/6-k*z == target and a-x*x/2 == 0

    # Position g-z*w^2, with w >= 1.
    def value(w):
        y = g-z*w*w
        return a*y-y**3/6-k*z*w**3-target

    def derivative(w):
        return a-(g-z*w*w)**2/2+3*k*w/2

    def curvature(w):
        return z*w*w-g-3*k/(4*z*w)

    def polynomial(w):
        return (z*z*(w**4+2*w**3-2*w-1)
                + 3*z*(w+1)**2+(x*x-1)*(2*w+1))

    left, right = enclose(polynomial)
    mid1, mid2 = enclose(curvature)
    assert mid2 < left and derivative(left) < 0
    assert value(left) < 0 <= value(right)
    for w in (ONE, Q(5, 4), Q(2), left, right):
        assert 6*value(w) == z*(w-1)**2*polynomial(w)
    return z, k, left, right, mid1, mid2


def endpoint_tests():
    for n in range(12, 61, 4):
        unit = 2**n
        lower_x = Q(isqrt(2*unit**2)+1, unit)-1
        z, k, l, r, i, j = check_profile(lower_x)
        # Enclose the ratio (-1-B)/(a2-B) at the lower endpoint.
        low = (l*l-1)/(r*r-i*i)
        high = (r*r-1)/(l*l-j*j)
        assert Q(3, 2)-Q(40, unit) < low <= high < Q(3, 2)+Q(40, unit)
        z, k, l, r, i, j = check_profile(ONE/2-Q(1, unit))
        # The cube of (-B)/L^(2/3) tends to 36.
        low = (1+z*(l*l-1))**3*z/k**2
        high = (1+z*(r*r-1))**3*z/k**2
        assert 36-Q(500, 2**(n//3)) < low <= high < 36+Q(500, 2**(n//3))
        assert abs(16*k*k-1) < Q(4, unit)
    print("endpoint profile pairs", 13)


if __name__ == "__main__":
    samples = [Q(i, 1000) for i in range(415, 500)]
    for point in samples:
        check_profile(point)
    print("interior profile enclosures", len(samples))
    endpoint_tests()
    print("factored crossing identities", 5*(len(samples)+26))
