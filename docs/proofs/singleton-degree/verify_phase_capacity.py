"""Exact lower bounds for both parity sums and finite placement checks."""
from fractions import Fraction as F
from math import isqrt

DEN = 10**8


def lower_factor(b):
    # Find the lower bracket for b^(-27/80) by integer powers.
    lo, hi = 0, DEN
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**80 * b**27 <= DEN**80:
            lo = mid
        else:
            hi = mid
    assert lo**80 * b**27 <= DEN**80 < hi**80 * b**27
    return F(lo, DEN)


def parity(b, bound, margin):
    log2_lower = sum(F(2, (2*j + 1)*3**(2*j + 1)) for j in range(6))
    ell = (b//2) * log2_lower / 3
    factor = lower_factor(b)
    assert 4*bound**2 > margin
    assert factor**2 > F(1, 10)
    # exp(x) - 1 <= x/(1-x) for 0 <= x < 1.
    x = 2 * margin / 54
    assert x < 1 and x/(1-x) < factor**2
    for first in [1, 2]:
        total = F(0)
        for j in range(first, 13, 2):
            value = j * ell
            root = isqrt(DEN**2 * value.numerator // value.denominator)
            assert F(root, DEN)**2 <= value
            total += factor**j * F(root, DEN)
        assert total > bound
        print("base", b, "first", first, "lower millionths", int(total*10**6))


def check_placement(widths):
    # Use the full smaller parity sum as each margin, allowing equality.
    lo = hi = 0
    segments = []
    for i, length in enumerate(widths):
        if i % 2:
            segments.append((hi, hi + length))
            hi += length
        else:
            segments.append((lo - length, lo))
            lo -= length
    assert hi-lo == sum(widths)
    for i, (a, b) in enumerate(segments[:-12]):
        margin = min(sum(widths[i+1:i+13:2]), sum(widths[i+2:i+13:2]))
        assert lo <= a-margin <= b+margin <= hi
    return max(0, len(widths)-12)


if __name__ == "__main__":
    parity(2, F(154, 100), F(222, 100))
    parity(4, F(75, 100), F(159, 100))
    count = 0
    for n in range(1, 100):
        count += check_placement([1 + (13*j**2 + 7*n) % 31 for j in range(n)])
        count += check_placement([2**(n-i) for i in range(n)])
    print("covered finite margins (pairs)", count)
