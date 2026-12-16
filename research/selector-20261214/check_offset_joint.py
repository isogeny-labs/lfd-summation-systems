"""Joint comparison for the two linear columns and one quadratic column."""
from fractions import Fraction
from itertools import product

from check_offset_linear import BOUNDS, UNIT
from check_quadratic_row import certify, mul, row_forms, sub


def check(beta=Fraction("0.57361"), ratio=Fraction("1.2029")**2):
    assert Fraction(1, 2) < beta < 1 and ratio > 1
    a, b = ratio.numerator, ratio.denominator
    p, q = beta.numerator, beta.denominator
    forms = [(mul(x, x), mul(y, y), mul(x, y)) for x, y in row_forms()]
    assert len(BOUNDS) == 64 and max(BOUNDS) <= UNIT
    caps = [u+BOUNDS[-i] for i, u in enumerate(BOUNDS)]
    count = 0
    for signs in product((-1, 1), repeat=7):
        g = [a**(7+sum(signs[:i]))*b**(7-sum(signs[:i])) for i in range(8)]
        trace = [2*UNIT*p*sum(w*(h[0][k]+h[1][k]) for w,h in zip(g,forms))
                 for k in range(3)]
        for d in range(64):
            weights = [q*caps[(d+i)%64]*w for i,w in enumerate(g)]
            A, B, C = [[sum(w*h[j][k] for w,h in zip(weights,forms))
                        for k in range(3)] for j in range(3)]
            det = sub(mul(sub(trace, A), sub(trace, B)), mul(C, C))
            for v in (1, -1):
                count += certify(det, (1, 0), (0, v))
    print("8192 offset and weight choices, positive on", count, "cones, beta =", beta)


if __name__ == "__main__":
    check()
