"""Exact logarithmic tests for rank 22 at the endpoint."""
from fractions import Fraction as F
from check_center_states import require
from check_rowwise_grid import log_interval

ETA = F("24.815198478")
DELTA = F("1.00000001")
M = 9104
START = 6000000
BUDGET = M - 3 + 70


def heights():
    h = 165*F("6.655")**6
    ratio = ETA/F("24.8059")
    require(M % 8 == START % 8 == 0)
    require(192 < 6**3 and 9*6*h < ratio**(6*M))
    require(ratio**(6*M) > 2**29 and h < 2**24)
    require(F(29*START, M) > 24+2*(M-2))
    require(8*28**8*25**6 < 2**70 and BUDGET == 9171)
    print(f"late multipliers have height below 2^{M-5}")


def cutoff(ratio, factor):
    """Least integer n with ratio^n > factor, certified by rational brackets."""
    bottom, top = log_interval(ratio)
    left, right = log_interval(factor)
    require(bottom > 0)
    n = right//bottom+1
    require((n-1)*top < left < right < n*bottom)
    return n


def ranges(t):
    require(DELTA**2*ETA < t)
    exact = cutoff(t/(DELTA*ETA), F("7.88"))
    general = t/(DELTA**2*ETA)
    lo, hi = log_interval(F(2))
    def threshold(ratio):
        a, b = log_interval(ratio)
        require(a > 0)
        n = (BUDGET*hi)//a+1
        require((n-1)*b < BUDGET*lo < BUDGET*hi < n*a)
        return n
    tier = [threshold(general*t/u) for u in (F("24.815"), F("24.815207"))]
    return (exact, *tier, threshold(general))


if __name__ == "__main__":
    heights()
    first = ranges(F("24.8152219"))
    require(first == (2210541, 644319895, 4170356832, 6880778651))
    print("511", first)
    second = ranges(F("24.8152561"))
    require(second == (892860, 503618425, 1485015078, 2761397400))
    require(all(x < y for x, y in zip(second, first)))
    print("4097", second)
