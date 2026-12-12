"""Integer certificates for the linked mesh test. Run with assertions enabled."""
from fractions import Fraction
from functools import lru_cache
from math import isqrt

GRID = 10**6
UNIT = GRID**2
SCALE = 10**30
STEPS = 40
N = 200


def ceil_ratio(num, den):
    return -(-num // den)


@lru_cache(None)
def exponential(x):
    # Bounds on SCALE * exp(-x / UNIT) by repeated squaring.
    assert 0 <= x <= 100 * UNIT
    base = UNIT * 2**STEPS
    lo = SCALE * (base - x) // base
    hi = ceil_ratio(SCALE * base, base + x)
    for _ in range(STEPS):
        lo = lo * lo // SCALE
        hi = ceil_ratio(hi * hi, SCALE)
    return lo, hi


@lru_cache(None)
def term(x, d):
    # Integer bounds on SCALE * exp(-x) sqrt((x-d)_+), inputs in units 1/UNIT.
    if x <= d:
        return 0, 0
    a, b = exponential(x)
    root = isqrt((x - d) * SCALE**2 // UNIT)
    return a * root // SCALE, ceil_ratio(b * (root + 1), SCALE)


def log_bounds():
    # log(2) = 2 atanh(1/3). Bound remaining denominators by the first.
    n = 12
    lo = sum(Fraction(2, (2*j + 1)*3**(2*j + 1)) for j in range(n))
    hi = lo + Fraction(2*9, 8*(2*n + 1)*3**(2*n + 1))
    assert 231049 * 3 < GRID * lo < GRID * hi
    assert GRID * hi * 27 < 233938 * 80
    return lo, hi


def certify(mult, limit):
    d = limit * UNIT // 1000
    left, right = 231049 * mult, 233938 * mult
    # For j >= N, sqrt(x) <= exp(x/2) and ell > 0.23.
    ratio = exponential(115 * UNIT // 1000)[1]
    tail = ceil_ratio(SCALE * exponential(N * 115 * UNIT // 1000)[1],
                      SCALE - ratio)
    assert tail * 10**8 < SCALE
    todo = [(0, GRID, left, right)]
    passed = 0
    while todo:
        a, b, l, r = todo.pop()
        def bounds(j):
            return (j*GRID + a)*l, (j*GRID + b)*r
        # The maximum on the left dominates each of the first five terms.
        low = max(min(term(x, 0)[0] for x in bounds(j)) for j in range(5))
        high = tail
        for j in range(N):
            u, v = bounds(j)
            arg = min(v, max(u, d + UNIT//2))
            high += term(arg, d)[1]
            if high >= low:
                break
        if high < low:
            passed += 1
            continue
        # Bisect in either t or ell, retaining both closed halves.
        if (b-a)*r > 12*GRID*(r-l) or l+1 == r:
            mid = (a+b)//2
            assert a < mid < b, (a, b, l, r)
            todo.extend([(a, mid, l, r), (mid, b, l, r)])
        else:
            mid = (l+r)//2
            assert l < mid < r
            todo.extend([(a, b, l, mid), (a, b, mid, r)])
    print("base", 2**mult, "upper", Fraction(limit, 1000), "boxes", passed)


def witness(mult, phase, limit):
    # Witness for the numerical inequality only, at an interior mesh spacing.
    lo, hi = log_bounds()
    ell = 231050 * mult
    assert mult * hi / 3 < Fraction(ell, GRID) < mult * lo * 27 / 80
    t = phase * GRID // 1000
    d = limit * UNIT // 1000
    samples = [(j*GRID+t)*ell for j in range(N)]
    assert samples[-1] > UNIT//2  # all later left terms are smaller
    upper = max(term(x, 0)[1] for x in samples)
    lower = sum(term(x, d)[0] for x in samples)
    assert lower - upper > SCALE//10000
    print("base", 2**mult, "mesh witness", Fraction(limit, 1000),
          "phase", Fraction(phase, 1000))


if __name__ == "__main__":
    log_bounds()
    certify(1, 2212)
    certify(2, 1584)
    witness(1, 713, 2211)
    witness(2, 657, 1583)
