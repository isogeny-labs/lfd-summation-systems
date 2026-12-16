"""Exact error and cutoff checks for the comparison with 129/128."""
from fractions import Fraction as F

from check_center_states import require
from check_fine_constants import S, log_interval, modes, quadratic, radius, rows, sizes, word_norm

ALPHA = F(1016511693, 10**9)
BASE = F(3104004580798059, 10**15)**2*quadratic/2
ETA = F("24.815759")
FRAME = F("7.58")
DELTA = F("1.00000001")
LOWER = F(9703, 391)


def check():
    require(3*208*209//2 == 162+4229+3456+57361 == 65208)
    require((31*1024*F(62, 1000)*S)**2 < 2**127)
    require(31 < 6**2 and 1024*radius < 1025)
    pair = F("0.0456")+F(6, 1024)*F(".062")
    triple = F("0.0208")+F(6, 1024)*F(".031")
    loss = (3*pair*radius+triple*radius**2
            + (1+radius)**3*modes(3, 400, [941]*3)+rows(3))
    require(loss < F(".159"))
    lower = F(".700")-F(".159")
    require(lower == F(".541"))

    require(2**21*radius < 2**21+21)
    require((2**21*radius*F(300, 10**6)*S)**2 < 2**121)
    require((2**21*S)**2 == 2**144)
    require(288*311**2+100*289*(196+120) < 2**31)
    require(2*288 == 289*F(24, 17)**2 and 24**2 < 2*17**2)
    require(128 < 12**2)
    # Full mode norms, independent of the earlier tightened local budgets.
    rounded = F(311, 10**7)+F(12, 2**21)*F(300, 10**6)
    error = (rounded*radius**2
             + (F(7600, S)+ALPHA*modes(3, 135, sizes)
                + 8*modes(word_norm, 135, sizes))*radius**3
             + ALPHA*rows(3)+8*rows(word_norm))
    require(error < F(".000033203"))
    require(BASE**3*(ALPHA+F(".000033203")/lower) < ETA**3)
    require(275*F(".482")*F("1.21")**3 < lower*FRAME**3)
    require(ETA*DELTA < LOWER)
    print("parent > .541, residual < .000033203, limit <", ETA)


def cutoff(target, c):
    a, b = log_interval(target/(ETA*DELTA))
    lo, hi = log_interval(FRAME)
    require((c-1)*b < lo < hi < c*a)
    print("both signs below", target, "with margin from", c)


if __name__ == "__main__":
    check()
    cutoff(LOWER, 515381)
