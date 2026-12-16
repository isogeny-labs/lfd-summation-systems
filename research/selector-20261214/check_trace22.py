"""Exact joint cell bounds and tail estimates for the twenty-second minimum."""
from fractions import Fraction as F
from math import isqrt
import sys

from check_affine_cells import verify
from check_affine_rates import cell_bounds
from check_affine_sample import LAMBDA, check
from check_center_states import require
from check_quartic_grid import bounds as gram_bounds
from check_rowwise_grid import S, evaluation, log_interval, margins, radius
from check_third_constants import quadratic

WITNESS = F("24.8152219")
DELTA = F("1.00000001")
# linear numerator, alpha numerator, raw cyclic maximum, subdivided ceiling,
# rate cap, sufficient cutoff for both signs and sufficient general cutoff.
TESTS = {
    352: (3103989364184835, 1016513889, -1358136, -1380447,
          F("24.81521712"), 11303723, 2**36),
    384: (3103988163184336, 1016514082, -1375269, -1396151,
          F("24.815198478"), 2210541, 2**34),
}
SAMPLES = {
    352: {
        (6, 25, 7): (95023, F(-2291111411, 4608)),
        (25, 7, 6): (133708, F(-45165481, 112)),
        (7, 6, 25): (133708, F(-14762665087, 32256)),
    },
    384: {
        (6, 25, 7): (112422, F(-16092773411, 32256)),
        (25, 7, 6): (159164, F(-6676782043, 16128)),
        (7, 6, 25): (159164, F(-14914412341, 32256)),
    },
}


def late(eta, cutoff):
    m, p = 16384, 1025
    h = 165*F("6.655")**6
    require(eta*DELTA**2 < WITNESS and eta > F("24.812434"))
    require(cutoff % m == m % 8 == 0)
    require((eta/F("24.8059"))**(6*m) > 2**52 > 34*h*(p+4)**2)
    require(h < 2**24 and p+7 < 2**11)
    require(52*(cutoff//m) > 24+2*(m+11))
    # A guard at p and an unwrapped correlation for the other coefficient.
    require(4*(2*p+1)*2**13 < 2**32)
    require(8*28**4*25**3 * 56**4*25**32 < 2**210)
    budget = m+11+210
    x = WITNESS/(DELTA**2*eta)
    require(cutoff*log_interval(x)[0] > budget*log_interval(F(2))[1])


def rates(n):
    linear, a, _, cap, eta, exact, general = TESTS[n]
    alpha = F(a, 10**9)
    base = F(linear, 10**15)**2*quadratic/2
    gram_bounds()
    cell_bounds()
    margins()
    require(7000-3*456-208-14 == 5410)
    require((F(24)+F(6, S))*F("1.02") < F("24.5"))
    require(5804+8*F("24.5")/F(".97") < 6007 and F(6007, S) < F(".001"))
    b = -F(cap, 3)-8
    require(b > 0)
    squared = F(LAMBDA**2, 4*17**6*2**26)/b
    bound = F(isqrt(int(squared*10**30))+1, 10**15)
    require(bound**2 > squared)
    error = (F(300, 10**6)*F(12, 2**20)*radius**2
             + (F(7600, 2**38)+F(7600, S))*radius**3
             + alpha*evaluation(F("2.191"), F("24.001"), 5804)
             + 8*evaluation(F(".787"), F("24.001"), 6007))
    require(error < F(".000000306164"))
    require(base**3*(alpha+bound+error/F(".541")) < eta**3)
    require(275*F("1.21")**3 < F("7.88")**3)
    low, high = log_interval(F("7.88"))
    left, right = log_interval(WITNESS/(DELTA*eta))
    require((exact-1)*right < low < high < exact*left)
    late(eta, general)
    print(n, "rays, root below", eta, "exact and general cutoffs", exact, general)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 5:
        raise SystemExit("run with assertions and arguments RAYS MESH RESIDUAL CELLS")
    n = int(sys.argv[1])
    states = 3*n*(n+1)//2
    require(states*32**3 == {352: 6107430912, 384: 7266631680}[n])
    raw, cap = TESTS[n][2:4]
    verify(sys.argv[4], cap, SAMPLES[n], raw, midpoint=True, states=states)
    check(sys.argv[2], sys.argv[3], SAMPLES[n], raw, n)
    rates(n)
