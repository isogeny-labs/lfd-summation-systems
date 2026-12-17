"""Integer enclosures of the limiting branches and derivatives."""
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache

S = 10**36
N = 260
STEPS = 64
PARTS = 16


def ceildiv(a, b):
    return -(-a // b)


@lru_cache(None)
def exponential(x):
    # Input and both outputs scaled by S. Enclose exp(-x/S).
    base = S << STEPS
    assert 0 <= x < base
    lo = (base-x) * S // base
    hi = ceildiv(base * S, base+x)
    for _ in range(STEPS):
        lo, hi = lo*lo // S, ceildiv(hi*hi, S)
    return lo, hi


def spacing(mult, endpoint):
    # ln 2 = 2 atanh(1/3), upper bound from a geometric remainder.
    n = 40
    low = sum(F(2, (2*j+1)*3**(2*j+1)) for j in range(n))
    high = low + F(18, 8*(2*n+1)*3**(2*n+1))
    factor = mult * endpoint * S
    return int(low * factor), -int(-(high * factor) // 1)


def bounds(l, r, i):
    assert 23*S//100 < l <= r < S and i < -1
    # For j >= N, both moments cost at most j^2 (4/5)^j per term.
    assert 1 + F(23, 100) + F(23, 100)**2/2 > F(5, 4)
    assert F(4, 5)*F(N+1, N)**2 < F(6, 7)
    tail = ceildiv(7*N*N * 4**N * S, 5**N)
    lo, hi, first_low = 0, tail, 0
    for j in range(1, N):
        # Independent monotone bounds for the exponential and square root.
        low = exponential(j*r)[0] * isqrt(j*l*S) // S
        high = ceildiv(exponential(j*l)[1] * (isqrt(j*r*S)+1), S)
        lo += low
        hi += high
        first_low += j*low

    def term(k):
        # x_k = exp(2*k*ell)*R_0^2, k negative.
        return (F(exponential(-2*k*r)[0]*lo**2, S**3),
                F(exponential(-2*k*l)[1]*hi**2, S**3))

    xlo, xhi = term(i)
    gap = min(term(k)[0] - k*F(l, S) for k in (i-1, i+1)) - (xhi-i*F(r, S))
    assert gap > F(1, 100)
    upper = i + F(S, 2*l) - F(first_low, hi)
    assert upper < 0
    derivative = 2*xlo*upper-i
    assert derivative < -2
    return xlo-i*F(l, S), xhi-i*F(r, S), gap, derivative


def check(mult, i, floor_value):
    l = spacing(mult, F(1, 3))[0]
    end = spacing(mult, F(27, 80))
    grid = [l + (end[1]-l)*k//PARTS for k in range(PARTS+1)]
    rows = [bounds(a, b, i) for a, b in zip(grid, grid[1:])]
    lo, hi, _, _ = bounds(*end, i)
    scale = 10**10
    assert F(floor_value, scale) < lo <= hi < F(floor_value+1, scale)
    print("base", 2**mult, "index", i, "boxes", len(rows))
    print("gap lower thousandths", int(1000*min(x[2] for x in rows)),
          "derivative upper thousandths", int(1000*max(x[3] for x in rows)))
    print("minimum times 10^10 between", floor_value, "and", floor_value+1)


if __name__ == "__main__":
    check(1, -7, 21526271344)
    check(2, -2, 14128253936)
