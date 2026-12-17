"""Reproduce the retuned joint angular estimate at 129/128."""
from fractions import Fraction as F
from math import isqrt
import sys

from check_affine_cells import verify
from check_affine_rates import cell_bounds
from check_affine_sample import LAMBDA, check
from check_center_states import require
from check_offset_linear import RETUNED_R, RETUNED_S, UNIT
from check_quartic_grid import bounds as gram_bounds
from check_retuned208 import ALPHA, BASE, DELTA
from check_rowwise_grid import S, evaluation, log_interval, margins, radius

RAW = -1323957
CAP = -1345766
EXPECTED = {
    (7, 26, 25): (46792, F(-7107297947, 16128)),
    (26, 25, 7): (46792, F(-12573935407, 32256)),
    (25, 7, 26): (33060, F(-3979277501, 8064)),
}
ETA = F("24.81544485")
FRAME = F("4.077747")
RATIO = F(".000022824336")
THRESHOLD = F(119837, 4829)
CUTOFF = 52380


def rates():
    gram_bounds()
    cell_bounds()
    # In particular the spectral bounds and the common loss of 14 units.
    margins()
    require(7000-3*456-208-14 == 5410)
    require((F(24)+F(6, S))*F("1.02") < F("24.5"))
    require(5804+8*F("24.5")/F(".97") < 6007 and F(6007, S) < F(".001"))
    b = -F(CAP, 3)-8
    require(b > 0)
    squared = F(LAMBDA**2, 4*17**6*2**26)/b
    bound = F(isqrt(int(squared*10**30))+1, 10**15)
    require(bound**2 > squared)
    error = (F(300, 10**6)*F(12, 2**20)*radius**2
             + (F(7600, 2**38)+F(7600, S))*radius**3
             + ALPHA*evaluation(F("2.191"), F("24.001"), 5804)
             + 8*evaluation(F(".787"), F("24.001"), 6007))
    require(error < F(".000000306163"))
    cyclic = BASE**3*(ALPHA + bound + error/F(".541"))
    require(cyclic < BASE**3*(ALPHA+RATIO))
    require(BASE**3*(ALPHA+RATIO) < ETA**3)
    r, s = F(RETUNED_R, UNIT), F(RETUNED_S, 1000)
    require(s == F("1.185") and r == F("1.2029"))
    require(F("3.26")+1/F("3.26") > F(57, 16) and F("3.26")*s < 4)
    require(F("120.809251")*(s*F(".568"))**3 < F(".543300")*FRAME**3)
    low, high = log_interval(FRAME)
    left, right = log_interval(THRESHOLD/(DELTA*ETA))
    require((CUTOFF-1)*right < low < high < CUTOFF*left)
    print("cyclic ratio <", RATIO, "trace root <", ETA)
    print("both signs below", THRESHOLD, "with margin from", CUTOFF)
    return cyclic


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 4:
        raise SystemExit("run with assertions and arguments MESH RESIDUAL CELLS")
    verify(sys.argv[3], CAP, EXPECTED, RAW, midpoint=True)
    check(sys.argv[1], sys.argv[2], EXPECTED, RAW)
    rates()
