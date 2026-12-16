"""Rational margins and small exact examples for the sixteenth value."""
from fractions import Fraction as F
from itertools import product

from check_fine_constants import log_interval
from check_kappa_constants import D, base, parent, radius, residual
from check_kappa_examples import direct
from check_row_products import data, correlation, require


CENTERS = (1, 3, 5, 7, 9, 11, 15, 17, 21, 31, 33, 43, 63, 65, 85)


def margins():
    eta, lower, delta = F("24.81726"), F(9927, 400), F("1.00000001")
    require(F(".60")-parent > F(".48") and F("1.21")+parent < F("1.33"))
    require(residual < F(".00321"))
    require(base**2 * (F("1.0022")+F(".00321")/F(".48")) < eta**2)
    require(F(133, 48)*F(102, 97)**2*D**2 < 42**2)
    require(42*8*28**4*25**3 < 2**42)
    # These sharpened tests refer to the smaller list of nonendpoint twists.
    require(F(".78")-(parent-F(".014")*radius**2) > F(".683"))
    for a, lo, cap in (("1.0056", ".683", "24.8104"),
                       ("1.0045", ".61", "24.804"),
                       ("1.0022", ".48", "24.7931")):
        require(base**2*(F(a)+F(".00321")/F(lo)) < F(cap)**2)
    require(F("24.8104")*F("24.8212") < F("24.8166")**2)
    M, middle, cutoff = 12288, 8_000_000, 1_000_000_000
    require(M % 8 == middle % 8 == cutoff % 8 == 0)
    cost = 165 * F("6.655")**6
    require(cost < 2**24 and 87**2*34*cost < 2**42)
    require(192**2 < 34**3 and 2*256 < 32**2)
    require(F("4.839")**6*F("18146.362") < F("24.8059")**6)
    bits = log_interval(F(2))[1]
    x = log_interval(lower / (delta*F("24.8059")))[0]
    y = log_interval(lower / (delta**2*eta))[0]
    require(6*M*x > 42*bits)
    require(6*middle*x > (2*(M+7)+24)*bits)
    require(cutoff*y > (M+7+42)*bits)
    require(184000*log_interval(lower/(delta*F("24.81722")))[0]
            > log_interval(F("7.88"))[1])
    require(len({s*p % 256 for s in (-1, 1) for p in CENTERS}) == 30)
    print("trace, separation, exact and nonexact cutoffs passed")


def traces():
    digits = paths = 0
    for u in (31, 33, 85, 255, 257):
        for a, x, y, e, i in product(range(-u, u), range(2), range(2), range(2), range(2)):
            b, t = divmod(a+u*(x-y), 2)
            f, j = divmod(e+t+1-i, 2)
            require(-u <= b < u and 0 <= f <= 1)
            require(2*(b+f) == a+e+1+u*(x-y)-i-j)
            digits += 1
        paths += sum(direct(m, u) for m in range(1, 5))
    require((digits, paths) == (21152, 349520))
    print(digits, "trace transitions,", paths, "paths")


def rows():
    # Test the row carry and the second Gram factor with integer
    # word weights. Omitting the exterior weights does not affect
    # the comparison of row sums with a cyclic correlation.
    branches = blocks = 0
    for m in range(1, 4):
        q = 1 << m
        W = data(m)[2]
        C = correlation(m, True)
        unc = {t: sum(W[i]*W[i-t] for i in range(q) if 0 <= i-t < q)
               for t in range(1-q, q)}
        for p, (a, b) in product(CENTERS, ((1, 1), (-1, 1), (3, 5), (-5, 3))):
            carries = range(min(a, 0)-b+1, max(a, 0)+(p+1)*b)
            for x, y in product(range(q), repeat=2):
                for s in (carries.start, 0, carries.stop-1):
                    for i, j in product(range(q), repeat=2):
                        value = a*x+s+b*(p*y-i+j)
                        u, rem = divmod(value, q)
                        if rem == 0:
                            require(u in carries)
                            require(a*x+s-(q*u-b*p*y) == b*(i-j))
                            branches += 1
                # For carry differences b*k in the second Gram,
                # even the full periodization is just the cyclic sum.
                t = p*(x-y)
                k = t//q
                require(sum(unc.get(t-q*r, 0) for r in (k, k+1)) == C[t % q])
                blocks += 1
    print(branches, "accepted sample transitions,", blocks, "periodizations")


if __name__ == "__main__":
    margins()
    traces()
    rows()
