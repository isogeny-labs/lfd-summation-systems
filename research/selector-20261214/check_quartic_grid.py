"""Exact angular, arithmetic and rate bounds for the three-slot grid."""
from fractions import Fraction as F
from math import isqrt

from check_center_states import require
from check_endpoint208 import lower_check
from check_fine_constants import S, log_interval, radius, word_norm
from check_two_quadratics import ALPHA, BASE, TIERS, evaluation

ETA = F("24.8164055")
PEAKS = (501790, 579403, 587160, 600326)


def directions():
    first = [(1, 0), (5, 1), (5, 2), (3, 2), (1, 1)]
    half = first + [(y, x) for x, y in first[1:-1][::-1]]
    grid = half + [(-y, x) for x, y in half]
    require(len(grid) == 16 and len(grid)**3*65208 == 267091968)
    gaps = []
    for (x, y), (a, b) in zip(grid, grid[1:]+[(-1, 0)]):
        cross, dot = x*b-y*a, x*a+y*b
        require(cross > 0 and dot > 0)
        gaps.append(F(cross, dot))
        u, v = abs(x), abs(y)
        total = sum(u**(4-i)*v**i for i in range(5))
        require(total <= 1031 and u*u+v*v <= 29)
        require(4*total == 5*(u*u+v*v)**2-(u-v)**4)
    require(max(gaps) == F(4, 19))
    return (1+max(gaps)**2)**3


def bounds():
    small = F(300, 10**6)*2**38
    require(small < 83000000 and small**2 < 2**53)
    require(2*24**6 < 2**29 and 2*24**6*small**2 < 2**82)
    require(radius*2**20 < 2**20+11)
    require(24**6*(radius*2**20*small)**2 < 2**121)
    require(2*(38+20)-90 == 26)
    require(F(5, 4)**3 < 2)
    require(2**31*1031**3+29**6 < 2**63 and 2**32*29**6 < 2**62)
    require(128*1048587*83000000 < 2**63)
    require(384**3 < 7600**2 and 128 < 12**2)


def rates():
    angular = directions()
    worst = 0
    for (p, _, _), peak in zip(TIERS, PEAKS):
        squared = F(peak+2, 17**6*2**26)*angular
        bound = F(isqrt(int(squared*10**24))+1, 10**12)
        require(bound**2 > squared)
        core = (bound + F(300, 10**6)*F(12, 2**20))*radius**2
        error = (core + (F(7600, 2**38)+F(7600, S))*radius**3
                 + ALPHA*evaluation(3, 19) + 8*evaluation(word_norm, 12))
        worst = max(worst, error/F(p-159, 1000))
    require(worst < F("0.0000362634"))
    require(BASE**3*(ALPHA+F("0.0000362634")) < ETA**3)
    print("triple ratio < 0.0000362634, trace root < 24.8164055")
    low, high = log_interval(F("7.45"))
    for rate, c in ((F(9605, 387), 18353), (F(9927, 400), 45546),
                    (F(206006, 8301), 82478)):
        left, right = log_interval(rate/(F("1.00000001")*ETA))
        require((c-1)*right < low < high < c*left)
        print(rate, "from delay", c)
    require(F(7321, 295) < F(206006, 8301) < F(165058, 6651))
    require(25+F(9, 25)*82478 < 29718)


if __name__ == "__main__":
    bounds()
    rates()
    scale = 5*10**9
    require(1284*448**2*scale < 2**61 and 257*448**2*scale**2 < 2**91)
    lower_check(448, 4460, 636673920, 206006, 8301, 72)
