"""Exact checks for Resonant switches and a second gap limit."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def model():
    count = 0
    for a, k, y, ratio in product((Q(1, 3), Q(1), Q(7, 4)),
                                  (Q(2, 5), Q(1), Q(5, 2)),
                                  (Q(1, 8), Q(1), Q(3)),
                                  (Q(1, 10), Q(1, 2), Q(9, 10))):
        z = y*ratio
        x_star = (a/k)**2
        for i in range(-2, 3):
            h = i*x_star/(4*y)
            slope = -a*a/(2*k) + k*y*h
            boundary = (y-z)*h
            if h < 0:
                assert slope-k*boundary < 0
                assert slope*boundary-k*boundary**2/2 > 0
            else:
                assert 0 <= boundary < x_star
            for j in range(25):
                t = j*a/(12*k)
                x = t*t
                val = slope*x - k*x*x/2 + a*t**3
                assert val == -k*x*(t-a/k)**2/2 + k*y*h*x
                if h == 0:
                    assert (val == 0) == (x in (0, x_star))
                if h < 0:
                    assert val <= 0
                if h > 0 and x < x_star:
                    assert val < k*y*h*x_star
                count += 1
    print("half-line identities", count)


def penalty():
    # A = kappa = Y = 1, Z = 1/2.  Check a uniform upper
    # bound on negative arguments x=-v^2 for h >= 0.
    count = 0
    for exponent in range(13):
        strength = 2**exponent
        cap = Q(1, 54*strength**2)
        v0 = Q(1, 3*strength)
        witness = v0**2/2 - strength*v0**3 - v0**4/2
        assert 0 < witness < cap
        for j in range(97):
            v = Q(j, 48*strength)
            upper = v**2/2-strength*v**3
            assert cap-upper == (v-v0)**2*(strength*v+Q(1, 6))
            if upper > 0:
                assert v < Q(1, 2*strength)
            count += 1
    print("finite penalty bounds", count)


def alignment():
    # Test exact identities for rational model levels and spacing
    # ell = 3 ell0 / (3-2p).  No assumption of rational log levels.
    count = 0
    for j, n, ell0, p0 in product(range(10, 26), range(1, 10),
                                   (Q(1, 5), Q(1, 4)),
                                   (Q(1, 256), Q(1, 512))):
        def ell(p):
            return 3*ell0/(3-2*p)

        center = ell(p0)/7
        y = p0*(j*ell(p0)+center)
        z = p0*(n*ell(p0)+center)
        assert p0*ell(p0) == (y-z)/(j-n)
        assert center == ell(p0)*((j-n)/(1-z/y)-j)
        for h in (-1, 1):
            scale = Q(1, 2**(10+j))
            p = p0+h*p0**2*scale
            far = y/p-j*ell(p)
            delta = z/p-n*ell(p)-far
            assert (far-center)/scale == -y*h*p0/p-j*(ell(p)-ell(p0))/scale
            assert delta/scale == (y-z)*h*p0/p+(j-n)*(ell(p)-ell(p0))/scale
            assert h*delta > 0 > h*(far-center)
            count += 1
    print("alignment and displacement checks", count)


if __name__ == "__main__":
    model()
    penalty()
    alignment()
