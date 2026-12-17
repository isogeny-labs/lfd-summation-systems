"""Checks for recursion.md. Python 3.10+, assertions enabled."""
from fractions import Fraction as Q
from math import ceil, exp, expm1, factorial, floor, log, pi


def bounds():
    # Lower price bound with exact rational Taylor polynomials.
    q, x = Q(1, 2), Q(1, 3)

    def low(z):
        return sum((-z)**i/factorial(i) for i in range(24))

    val = sum(q**i*(2**i-Q(1, 16))*low(x*2**i) for i in range(5))
    val -= sum((Q(1, 2**l)-Q(1, 16))*(1-low(x/2**l))/q**l for l in range(1, 4))
    assert (1-q)*x*val > Q("0.2146")
    assert 2*(Q(".217507622585885422732")-Q(".2175")) < Q(".004")**2

    def lower(v):
        return v*v/2-v**3/6

    assert 2*(lower(Q(".122"))/(Q(".131")**2/2))**2 > 1
    assert ((Q(".140")**2/2)/lower(Q(".130")))**2 < 2
    r = Q(5, 8)
    cap = r/(1-r)+Q(5, 2)*r/(1-r)**2
    assert cap < 13 and 5+4*(Q(5, 2)+4*cap) < 250
    print("rational comparisons passed")


def rate(rho):
    return 1-rho+rho*log(rho)


def root(y, sign):
    lo, hi = (0., 1.) if sign < 0 else (1., 2.)
    assert 0 < y < (1 if sign < 0 else rate(2))
    for _ in range(58):
        mid = (lo+hi)/2
        if sign*(rate(mid)-y) < 0:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def grids():
    # Reconstruct ln(x) from the log mass and backward Poisson ratios.
    # Use the Stirling term 1/(12m) so no factorial of a large m is needed.
    for scale in (10**5, 10**7):
        errors = []
        for b, i in [(2, 4), (2, 7), (4, 2), (4, 3)]:
            for u in (1.1, 1.4, 1.8):
                t = scale*u
                mean = scale*b**i
                for sign in (-1, 1):
                    rho = root(u/b**i, sign)
                    phase = mean*rho-(log(2*pi*mean*rho)/2+log(1-rho/2))/log(rho)
                    for l in (-2, 0, 3):
                        m = floor(phase)+l
                        p = z = 1.
                        for j in range(250):
                            p *= (m-j)/(2*mean)
                            z += p
                        actual = (t-mean*rate(m/mean)-log(2*pi*m)/2
                                  -1/(12*m)+log(z))
                        errors.append(abs(actual-(phase-m)*log(rho)))
        assert max(errors) < 300/scale
        print("scale", scale, "grid tests", len(errors), "max error", format(max(errors), ".6f"))


def gap(q, x):
    left = loss = 0.
    w = 1-q
    for i in range(13):
        v = x*2**i
        miss = w*exp(-v)
        left += miss
        loss += v*miss
        w *= q
    factor = 1-q
    for l in range(1, 25):
        factor /= q
        take = min(left, -factor*expm1(-x/2**l))
        loss -= x*take/2**l
        left -= take
        if not left:
            break
    return loss


def phase_min(rho):
    # Illustrative mesh only. A log translation changes the phase origin.
    step = abs(log(rho))
    radius = max(4, ceil(.7/step))
    return min(max(gap(rho/2, exp(-1.2+(l+v/64)*step))
                   for l in range(-radius, radius+1)) for v in range(64))


def sample():
    for b in (2, 4):
        values = []
        for k in range(17):
            u = b**(k/16)
            slow = [phase_min(root(u/b**i, sign)) for i in range(1, 14)
                    if .0005 < u/b**i < .05 for sign in (-1, 1)]
            values.append(max(slow))
        print("ratio", b, "sampled minimum", format(min(values), ".6f"))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    bounds()
    grids()
    sample()
