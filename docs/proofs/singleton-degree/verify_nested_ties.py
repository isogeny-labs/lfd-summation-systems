"""Exact rational sign boxes for Sharp multiplicity for independently placed contacts."""
from fractions import Fraction as Q
from math import isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

UNIT = 1 << 320


class Box:
    """Dyadic outward rounding, with exact rational endpoint arithmetic."""

    def __init__(self, low, high=None):
        if high is None:
            high = low
        assert low <= high
        self.lo = Q((Q(low)*UNIT)//1, UNIT)
        self.hi = Q(-((-Q(high)*UNIT)//1), UNIT)

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __add__(self, other):
        other = box(other)
        return Box(self.lo+other.lo, self.hi+other.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-box(other))

    def __rsub__(self, other):
        return box(other) + (-self)

    def __mul__(self, other):
        other = box(other)
        ends = [x*y for x in (self.lo, self.hi) for y in (other.lo, other.hi)]
        return Box(min(ends), max(ends))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = box(other)
        assert other.lo > 0
        return self * Box(1/other.hi, 1/other.lo)

    def sqrt(self):
        assert self.lo >= 0
        a = isqrt((self.lo*UNIT**2)//1)
        b = isqrt((self.hi*UNIT**2)//1)+1
        return Box(Q(a, UNIT), Q(b, UNIT))


def box(x):
    return x if isinstance(x, Box) else Box(x)


def energy(i, v, s, t):
    # Evaluate U, U', U'' via (2), rationalizing the Taylor remainder.
    if i == 0:
        return v*v/2, v, Box(1)
    w = (1-Q(16, 9)*s[i]*v).sqrt()
    h = t[i]
    a, b, c = energy(i-1, h*h*v, s, t)
    return (a/(h*h*h)+Q(4, 3)*v*v*(w+Q(1, 2))/((1+w)*(1+w)),
            b/h+2*v/(1+w), h*c+Box(1)/w)


def critical(i, center, slopes, s, t):
    def evaluate(v):
        u, du, ddu = energy(i, v, s, t)
        value = slopes[i]*v-u
        slope = slopes[i]-du
        if v.lo > 0:
            q = v.sqrt()
            return value+v*q, slope+3*q/2, -ddu+Box(3)/(4*q)
        assert v.hi < 0
        return value, slope, -ddu

    radius = Q(1, 64)
    low, high = center-radius, center+radius
    assert evaluate(Box(low))[1].lo > 0
    assert evaluate(Box(high))[1].hi < 0
    value, slope, curvature = evaluate(Box(center))
    curve = evaluate(Box(low, high))[2]
    assert curvature.hi < 0 and curve.hi < 0
    # Taylor estimate, retaining the center value on a thin slope face.
    return value + slope*Box(-radius, radius) + curve*Box(0, radius**2)/2


def certify(weights):
    k = len(weights)
    s = [Q(0)]+[Q(1, w*w) for w in weights]
    anchors = [-Q(1, 2)]*k + [-Q(27, 64)]
    radius = Q(1, 1024)
    for i in range(k+1):
        for sign in (-1, 0, 1):
            slopes = [Box(a-radius, a+radius) for a in anchors]
            if sign:
                slopes[i] = Box(anchors[i]+sign*radius)
            q = [None]
            t = [None]
            for j in range(1, k+1):
                q.append(-slopes[j-1]/(Q(3, 2)-Q(4, 3)*s[j]*slopes[j]))
                t.append(Q(4, 3)*s[j]*q[j])
                assert 0 < q[j].lo <= q[j].hi < 1
                assert (s[j]*q[j]*q[j]).hi < Q(1, 2)
                assert Q(9, 16)/s[j] > 2
            def positive(j):
                return critical(j, Q(1) if j < k else Q(81, 64), slopes, s, t)
            if i < k:
                h, w = t[i+1], q[i+1]
                gap = positive(i)+s[i+1]*w*w*w-h*h*h*positive(i+1)
            else:
                gap = positive(k)-critical(k, -Q(27, 64), slopes, s, t)
            if sign:
                assert (sign*gap).lo > 0
    print("weights", *weights, "strict faces", 2*(k+1))


if __name__ == "__main__":
    for sample in ((128,), (128, 256), (2**16, 128), (128, 2**16),
                   (160, 192, 256, 144), (128,)*6):
        certify(sample)
