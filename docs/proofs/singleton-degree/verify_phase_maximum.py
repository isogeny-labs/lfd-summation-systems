"""Rational certificate for the two limiting maxima. Run with assertions on."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt

from verify_phase_minimum import S, ceildiv, exponential, spacing

N = 260


class Box:
    """Closed rational interval. Scalars are integers or fractions."""

    def __init__(self, lo, hi=None):
        self.lo = F(lo)
        self.hi = F(lo if hi is None else hi)
        assert self.lo <= self.hi

    def __add__(self, other):
        b = box(other)
        return Box(self.lo+b.lo, self.hi+b.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        b = box(other)
        vals = [x*y for x in (self.lo, self.hi) for y in (b.lo, b.hi)]
        return Box(min(vals), max(vals))

    __rmul__ = __mul__

    def __truediv__(self, other):
        b = box(other)
        assert b.lo > 0
        return self * Box(1/b.hi, 1/b.lo)

    def grid(self):
        return int((self.lo*S)//1), -int((-self.hi*S)//1)


def box(x):
    return x if isinstance(x, Box) else Box(x)


def scaled(a, b):
    return Box(F(a, S), F(b, S))


@lru_cache(None)
def sums(l, r, u, v):
    assert 23*S//100 < l <= r <= S//2 and 0 < u <= v < l
    assert 1 + F(23, 100) + F(23, 100)**2/2 > F(5, 4)
    assert F(4, 5)*F(N+1, N)**2 < F(6, 7)
    tail = ceildiv(7*N*N * 4**N * S, 5**N)
    a, b, c, d, g, h, m, n = 0, tail, 0, tail, -tail, 0, 0, tail
    for j in range(N):
        low, high = u+j*l, v+j*r
        x, y = isqrt(low*S), isqrt(high*S)+1
        el, er = exponential(j*r)[0], exponential(j*l)[1]
        al, ar = el*x//S, ceildiv(er*y, S)
        cl, cr = el*S//(2*y), ceildiv(er*S, 2*x)
        a += al
        b += ar
        c += cl
        d += cr
        g += j*(cl-ar)
        h += j*(cr-al)
        m += low*al//S
        n += ceildiv(high*ar, S)
    return scaled(a, b), scaled(c, d), scaled(g, h), scaled(m, n)


def branch(i, ell, offset):
    assert i < 0
    l, r = ell.grid()
    s, sy, sl, moment = sums(l, r, *offset.grid())
    factor = scaled(exponential(-2*i*r)[0], exponential(-2*i*l)[1])
    x = factor*s*s
    value = x-i*ell-offset
    dy = 2*factor*s*sy-1
    dl = 2*factor*s*(i*s+sl)-i
    correction = 2*x*(moment/s-x)
    return value, dy, dl, correction


def enclose(label, value, digits):
    scale = 10**digits
    floor = int(value.lo*scale // 1)
    assert floor < scale*value.lo <= scale*value.hi < floor+1
    print(label, "times", scale, "between", floor, "and", floor+1)


def split(lo, hi, count):
    return [Box(lo+(hi-lo)*j/count, lo+(hi-lo)*(j+1)/count)
            for j in range(count)]


def check(mult, offset, limits):
    ell = scaled(*spacing(mult, F(1, 3)))
    end = scaled(*spacing(mult, F(27, 80)))
    left, right = F(offset, 10**14), F(offset+1, 10**14)
    y = Box(left, right)
    print("base", 2**mult, "offset times 10^14 between", offset, "and", offset+1)
    if mult == 1:
        i, k = -8, -8
        assert branch(i, ell, Box(left))[1].lo > 0
        assert branch(i, ell, Box(right))[1].hi < 0
        weight = Box(1)
    else:
        i, k = -2, -3
        def diff(z):
            return branch(i, ell, z)[0]-branch(k, ell, z)[0]
        assert diff(Box(left)).hi < 0 and diff(Box(right)).lo > 0
        a, b = branch(i, ell, y)[1], branch(k, ell, y)[1]
        assert a.lo > 0 and b.hi < 0
        weight = -b/(a-b)
        enclose("weight", weight, 10)
    first, second = branch(i, ell, y), branch(k, ell, y)
    assert max(first[2].hi, second[2].hi) < F(-8, 100)
    assert min(branch(j, ell, y)[0].lo for j in (k-1, i+1)) > first[0].hi+F(1, 1000)
    enclose("maximum", first[0], 11)
    moving = (weight*first[2]+(1-weight)*second[2])*ell*F(2, 3)
    shape = weight*first[3]+(1-weight)*second[3]
    enclose("moving spacing", moving, 9)
    enclose("shape multiplier", shape, 9)
    assert moving.hi < 0 < shape.lo
    start, stop = [F(endpoint, 100) for endpoint in limits]
    assert start < left < right < stop < ell.lo
    for interval in split(ell.lo, end.hi, 8):
        def support(z, component):
            return (weight*branch(i, interval, z)[component]
                    +(1-weight)*branch(k, interval, z)[component])
        assert support(Box(start), 1).lo > 0
        assert support(Box(stop), 1).hi < 0
        for sub in split(start, stop, 4):
            assert support(sub, 2).hi < 0
    print("support derivative boxes", 8*4)


if __name__ == "__main__":
    check(1, 3272418363763, (2, 4))
    check(2, 10673101309925, (8, 12))
