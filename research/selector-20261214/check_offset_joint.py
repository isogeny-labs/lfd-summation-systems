"""Joint comparison for the two linear columns and one quadratic column."""
from fractions import Fraction
from itertools import product
import sys

from check_offset_linear import BOUNDS, RETUNED_BOUNDS, RETUNED_R, RETUNED_S, UNIT
from check_quadratic_row import certify, mul, row_forms, sub


def check(beta=Fraction("0.57361"), ratio=Fraction("1.2029")**2, bounds=BOUNDS):
    assert Fraction(1, 2) < beta < 1 and ratio > 1
    a, b = ratio.numerator, ratio.denominator
    p, q = beta.numerator, beta.denominator
    forms = [(mul(x, x), mul(y, y), mul(x, y)) for x, y in row_forms()]
    assert len(bounds) == 64 and max(bounds) <= UNIT
    caps = [u+bounds[-i] for i, u in enumerate(bounds)]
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
    if sys.argv[1:] == ["--retuned208"]:
        # The weight is a product of C and f_j, with separate ratio bounds.
        check(Fraction(".568"), Fraction(RETUNED_R, UNIT)*Fraction(RETUNED_S, 1000),
              RETUNED_BOUNDS)
    elif len(sys.argv) == 1:
        check()
    else:
        raise SystemExit("usage: check_offset_joint.py [--retuned208]")
