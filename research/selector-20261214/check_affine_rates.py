"""Exact restoration of angular errors and the joint finite-delay bound."""
from fractions import Fraction as F
from math import isqrt

from check_affine_cells import CAP
from check_affine_sample import LAMBDA
from check_center_states import require
from check_rowwise_grid import ALPHA, BASE, S, evaluation, log_interval, margins, radius

ETA = F("24.8162930378")
FRAME = F("4.132525")
RATIO = F(".000022452535")
CUTOFFS = ((F(9605, 387), 12452), (F(9927, 400), 29181), (F(206006, 8301), 49130))


def cell_bounds():
    require(LAMBDA == 1200000)
    require(65208*32**3 == 2136735744)
    require(2**31*1000021**2 < 2**72)
    require(2**30*LAMBDA*24**3 < 2**65)
    require(64*LAMBDA*F(24, 17)**3 < 2**28)
    require(2**31*750**3+1500**3+120*1590 < 2**60)
    trunc = (1+F(1000021, 10**6)**2)*F(5, 4)**3
    trunc += F(LAMBDA, 2**24)*F(29, 17)**3 + F(3, 2)**3
    require(trunc < 8)


def bounds():
    margins()
    cell_bounds()
    require(CAP == -1358118)
    require(F("3.26")+1/F("3.26") > F(57, 16))
    require(F("3.26")*F("1.188") < 4 and F("1.188") < F("1.2029"))
    require(F("120.774018")*(F("1.188")*F(".57361"))**3 < F(".541535")*FRAME**3)


def rates():
    bounds()
    b = -F(CAP, 3)-8
    require(b > 0)
    squared = F(LAMBDA**2, 4*17**6*2**26)/b
    bound = F(isqrt(int(squared*10**24))+1, 10**12)
    require(bound**2 > squared)
    error = (F(300, 10**6)*F(12, 2**20)*radius**2
             + (F(7600, 2**38)+F(7600, S))*radius**3
             + ALPHA*evaluation(F("2.191"), F("18.501"), 5804)
             + 8*evaluation(F(".787"), F("11.901"), 5961))
    require(bound + error/F(".568") < RATIO)
    require(BASE**3*(ALPHA+RATIO) < ETA**3)
    print("cyclic ratio <", RATIO, "trace root <", ETA)
    low, high = log_interval(FRAME)
    for rate, c in CUTOFFS:
        left, right = log_interval(rate/(F("1.00000001")*ETA))
        require((c-1)*right < low < high < c*left)
        print(rate, "from delay", c)
    require(25+F(9, 25)*49130 < 17712)


if __name__ == "__main__":
    rates()
