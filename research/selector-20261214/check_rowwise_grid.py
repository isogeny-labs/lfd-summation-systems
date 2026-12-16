"""Exact bounds for the rowwise cyclic and terminal comparisons."""
from fractions import Fraction as F
from math import isqrt

from check_center_states import require
from check_fine_constants import S, log_interval, modes, radius, rows, sizes
from check_quartic_grid import directions
from check_third_constants import T, V, quadratic
from check_two_quadratics import ALPHA, BASE

ETA = F("24.8163719438")
FRAME = F("7.2948")
JOINT = 1443064
RATIO = F("0.000032149082")


def spectral(a, denom, cap):
    # Positive leading principal minors of cap^2 I - A A^T after scaling.
    (u, b, c), (_, v, e), (_, _, w) = [
        [(i == j)*(denom*cap)**2-sum(x*y for x, y in zip(r, s))
         for j, s in enumerate(a)] for i, r in enumerate(a)]
    require(u > 0 and u*v > b*b)
    require((u*v-b*b)*w+2*b*c*e > u*e*e+v*c*c)


def evaluation(t, b, delta):
    terms = sum((1+t)*F(n, S)*radius**j*(b*t)**(3-j)
                for j, n in enumerate(sizes, 1))
    return terms + 12*b**2*t**3*F(delta, S)


def margins():
    spectral(T, 3468, F("2.191"))
    for v in V:
        a = [[sum(x*y for x, y in zip(r, c)) for c in zip(*v)] for r in T]
        spectral(a, 3468*quadratic, F(".787"))
    require(32*1026**2 < 5804**2)
    require((F("18.5")+F(6, S))*F("1.02") < 19)
    require(5804+8*19/F(".97") < 5961 and F(5961, S) < F(".001"))
    pair = (radius-1)*F(".0456")+radius*F(6, 1024)*F(".062")
    triple = (radius**2-1)*F(".0208")+radius**2*F(6, 1024)*F(".031")
    loss = 3*pair+triple+(1+radius)**3*modes(3, 400, [941]*3)+rows(3)
    require(loss < F(14, 10000))
    require(7270-3*456-208-14 == 5680)
    require((radius*S)**2*10**6+S**2 < 2**123)
    require(radius**2*10**6 < 1000021)
    require(600328*1000021**2+10**12 < 2**60)
    require(600355*10**8+13000**2 < 2**63)
    require(F("120.774018")*F("1.2029")**3 < F(".541535")*FRAME**3)


def rates():
    margins()
    squared = F(JOINT, 17**6*2**26)*directions()
    bound = F(isqrt(int(squared*10**24))+1, 10**12)
    require(bound**2 > squared)
    error = (F(300, 10**6)*F(12, 2**20)*radius**2
             + (F(7600, 2**38)+F(7600, S))*radius**3
             + ALPHA*evaluation(F("2.191"), F("18.501"), 5804)
             + 8*evaluation(F(".787"), F("11.901"), 5961))
    worst = bound + error/F(".568")
    require(worst < RATIO and BASE**3*(ALPHA+RATIO) < ETA**3)
    print("joint ratio <", RATIO, "trace root <", ETA)
    low, high = log_interval(FRAME)
    for rate, c in ((F(9605, 387), 17939), (F(9927, 400), 43727),
                    (F(206006, 8301), 77320)):
        left, right = log_interval(rate/(F("1.00000001")*ETA))
        require((c-1)*right < low < high < c*left)
        print(rate, "from delay", c)
    require(25+F(9, 25)*77320 < 27861)


if __name__ == "__main__":
    rates()
