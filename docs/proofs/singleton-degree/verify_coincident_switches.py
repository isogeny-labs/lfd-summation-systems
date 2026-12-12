"""Exact checks for Coincident breakpoints and the switch constant."""
from fractions import Fraction as Q
from math import isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def polynomial(x):
    return 3*x**4 - 4*x**3 + 3*x**2 - 3


# Modulo 11 use low-degree-first coefficients and the monic quartic.
def remainder(a, b):
    a = a[:]
    while len(a) >= len(b):
        scale = a[-1] * pow(b[-1], -1, 11)
        for i, v in enumerate(reversed(b)):
            a[-1-i] = (a[-1-i] - v*scale) % 11
        while a and not a[-1]:
            a.pop()
    return a


quartic = [10, 0, 1, 6, 1]
assert [3*c % 11 for c in quartic] == [8, 0, 3, 7, 3]
a = quartic
b = remainder([0, 10] + [0]*119 + [1], a)
assert b == [9, 1, 3, 4]
while b:
    a, b = b, remainder(a, b)
assert len(a) == 1 and polynomial(-1) > 0 > polynomial(0)
print("mod 11 remainder (ascending) 9 1 3 4, gcd degree 0")


def root(x):
    """Outward bounds for sqrt(x)."""
    unit = 1 << 160
    k = isqrt(x.numerator * unit**2 // x.denominator)
    lo, hi = Q(k, unit), Q(k+1, unit)
    assert 0 <= lo and lo**2 <= x < hi**2
    return lo, hi


def show(label, lo, hi):
    unit = 10**12
    floor = lo * unit // 1
    ceil = -((-hi * unit) // 1)
    assert 0 < hi-lo < Q(1, unit) and ceil-floor == 1

    def decimal(n):
        sign = "-" if n < 0 else ""
        return f"{sign}{abs(n)//unit}.{abs(n)%unit:012d}"

    print(f"{label} in [{decimal(floor)}, {decimal(ceil)}]")


# P'(q) = 6q(2q^2-2q+1) > 0 for q > 0.
ql, qh = Q(1), Q(2)
for _ in range(144):
    mid = (ql+qh)/2
    if polynomial(mid) < 0:
        ql = mid
    else:
        qh = mid
assert polynomial(ql) < 0 < polynomial(qh)
show("r", ql**2, qh**2)
cl = 1 + ql - root(1+qh**2)[1]
ch = 1 + qh - root(1+ql**2)[0]
assert 0 < cl < ch < 1
dl, dh = root(cl**5)[0], root(ch**5)[1]
show("D/A", dl, dh)


def slope(t):
    return t*t - 3*t/2


def left(tl, th):
    # S^2 + 3dS/2 = -alpha(T), alpha increasing on [1,9/8].
    low = root((3*dl/4)**2 - slope(th))[0] - 3*dh/4
    high = root((3*dh/4)**2 - slope(tl))[1] - 3*dl/4
    assert 0 < low < high
    return low, high


def difference(t):
    sl, sh = left(t, t)
    right = t**4-t**3
    return right-sh**4-dh*sh**3, right-sl**4-dl*sl**3


tl, th = Q(1), Q(9, 8)
for _ in range(72):
    mid = (tl+th)/2
    low, high = difference(mid)
    if high < 0:
        tl = mid
    else:
        assert low > 0
        th = mid
assert difference(tl)[1] < 0 < difference(th)[0]
sl, sh = left(tl, th)
gl, gh = sl**2+tl**2, sh**2+th**2
assert gh < Q(27, 16)
show("alpha", slope(tl), slope(th))
show("S", sl, sh)
show("T", tl, th)
show("gap", gl, gh)
show("ratio to generic gap", gl*16/27, gh*16/27)
