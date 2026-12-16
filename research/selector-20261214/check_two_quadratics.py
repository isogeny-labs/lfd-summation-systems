"""Exact margins for the paired parent and residual comparison."""
from fractions import Fraction as F

from check_center_states import require
from check_endpoint208 import margins
from check_fine_constants import S, log_interval, quadratic, radius, sizes, word_norm

ETA = F("24.8164918")
ALPHA = F(1016510127, 10**9)
BASE = F(3104058614219190, 10**15)**2*quadratic/2
TIERS = [(727, 255, 58), (733, 263, 2864), (765, 265, 2759), (779, 283, 59527)]


def evaluation(t, bound):
    # Finish evaluating each local truncation error on the remaining
    # fitted rows before charging the three row replacements.
    modes = sum((1+t)*F(size, S)*radius**j*(bound*t)**(3-j)
                for j, size in enumerate(sizes, 1))
    return modes + 3*bound**2*4*t**3*F(9600, S)


def residual(cap):
    rounded = F(cap, 10**7) + F(12, 2**21)*F(300, 10**6)
    return (rounded*radius**2 + F(7600, S)*radius**3
            + ALPHA*evaluation(3, 19) + 8*evaluation(word_norm, 12))


def arithmetic():
    require(2**21*radius < 2**21+21)
    require((2**21*radius*F(300, 10**6)*S)**2 < 2**121)
    require((S*2**21)**2 == 2**144)
    require(288*283**2 + 100*289*(196+120) < 2**31)
    require(2*288 == 289*F(24, 17)**2)
    require(128 < 12**2 and 24**2 < 2*17**2)
    require(F(185, 10) + F(9600, S) < 19)
    require(F(119, 10) + F(9600, S) < 12)
    require(sum(n for _, _, n in TIERS) == 65208)
    worst = 0
    for pivot, cap, _ in TIERS:
        lower = F(pivot-159, 1000)
        error = residual(cap)
        require(error < F(100*cap+603, 10**9))
        worst = max(worst, error/lower)
    require(worst < F(468677, 10**10))
    require(BASE**3*(ALPHA+F(468677, 10**10)) < ETA**3)
    print("paired ratio < 0.0000468677, trace root <", ETA)


def cutoff(rate, c):
    left, right = log_interval(rate/(F("1.00000001")*ETA))
    low, high = log_interval(F("7.45"))
    require((c-1)*right < low < high < c*left)
    print(rate, "from delay", c)


if __name__ == "__main__":
    margins()
    arithmetic()
    cutoff(F(9605, 387), 18955)
    cutoff(F(9927, 400), 49445)
    cutoff(F(7321, 295), 109029)
