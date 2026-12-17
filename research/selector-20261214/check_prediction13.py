"""Check the two-sided rate witness at 13."""
from fractions import Fraction as F
from pathlib import Path

from check_center_states import require, transitions
from check_close_states import comparison, geometry
from check_sixth_states import direct, recurse


def check():
    p, m, s = 13, 768, 5*10**9
    source = Path("check_close.cpp").read_text()
    data = source.split("vector<int> t={", 1)[1].split("};", 1)[0]
    n, refined, edge = geometry(m, [int(a) for a in data.split(",")])
    r = len(refined)
    require((n, r) == (1066, 2490))
    require(7*r*(r+1)//2 == 21709065)
    require(1284*m*m*s < 2**62 and 257*m*m*s*s < 2**93)
    require((4*248140+256*10000)*m*m*s < 2**74)
    require(F('24.812264') < F(191377,7713) < F(248140,10000))
    require(transitions(p) == 56)
    comparison(p, 2, [0,1,2,3,4])
    for depth in range(1,5):
        for t in range(p+1):
            args = (p, depth, t, (1,-3), (2,1), (-1,4))
            require(direct(*args) == recurse(*args))
    print("56 direct carry checks, 21709065 comparisons per side")


if __name__ == "__main__":
    check()
