"""Finite arithmetic checks for the coefficient identity and compact-set formula."""
from fractions import Fraction as F


def compare_cost(left, right, e, den):
    # Compare normalized costs q + sqrt((e-q)_+) on a common integer grid.
    # After multiplying by den, compare a+sqrt(A) and b+sqrt(B).
    if left > right:
        return -compare_cost(right, left, e, den)
    if left == right:
        return 0
    delta = right-left
    a = den * max(0, e-left)
    b = den * max(0, e-right)
    # Compare sqrt(a) with delta+sqrt(b), both nonnegative.
    residual = a - delta**2 - b
    if residual < 0:
        return -1
    value = residual**2 - 4*delta**2*b
    return (value > 0) - (value < 0)


def compact_sets():
    cases = 0
    den = 64
    for mask in range(1 << 12):
        points = [0] + [j+1 for j in range(12) if (mask >> j) & 1]
        for e in range(1, 16):
            assert 4*e < den
            a = max(q for q in points if q <= e)
            b = min((q for q in points if q >= e), default=None)
            choice = a if b is None or compare_cost(a, b, e, den) <= 0 else b
            assert all(compare_cost(choice, q, e, den) <= 0 for q in points)
            cases += 1
    print("finite sets and thresholds", cases)


def gap_models():
    # q_j=2^(-2*A) and q_(j-1)=2^(-B). At e=2*q_j, sqrt(q_j)=2^(-A).
    count = 0
    for a in range(3, 66):
        for b in range(1, 2*a-1):
            low = F(1, 2**(2*a))
            high = F(1, 2**b)
            root = F(1, 2**a)
            assert low < 2*low < high
            cost = 2*low + min(low+root, high)
            scale = F(1, 2**max(a, b))
            assert scale <= cost <= 2*scale
            count += 1
    print("dyadic gap tests", count)


if __name__ == "__main__":
    for j in range(2, 10002):
        assert (j-1)**2 - j*(j-2) == 1
    print("strict coefficient tests", 10000)
    compact_sets()
    gap_models()
