"""Independent exact margins for the rank-eighteen endpoint test."""
from fractions import Fraction as F

from check_center_states import require, transitions
from check_close_states import comparison, geometry
from check_counterexample import raw_mesh
from check_fine_constants import S, lo, log_interval, modes, quadratic, radius, rows, sizes, word_norm


def margins():
    require(3*208*209//2 == 65208)
    require(2*288 == 289*F(24, 17)**2)
    require((128*2**14*F(300, 10**6)*S)**2 < 2**121)
    require((2**14*S)**2 == 2**130)
    alpha = F(1016510127, 10**9)
    base = F(3104058614219190, 10**15)**2*quadratic/2
    error = F(43, 10**6) + F(12, 2**14)*F(300, 10**6)
    error = error*radius**2 + (F(7600, S)+alpha*modes(3, 135, sizes)
                                + 8*modes(word_norm, 135, sizes))*radius**3
    error += alpha*rows(3) + 8*rows(word_norm)
    eta, lower = F("24.816876"), F(1762, 71)
    require(error < F(45322, 10**9))
    require(base**3*(alpha+F(45322, 10**9)/lo) < eta**3)
    growth = log_interval(lower/(F("1.00000001")*eta))[0]
    require(5000000*growth > log_interval(F(66))[1])
    require(2040000*growth > log_interval(F("7.88"))[1])
    require(275*F("1.21")**3 < F("7.88")**3)
    # Sum the fitted-row tail costs and restore all rounding errors.
    require((31*1024*F(62, 1000)*S)**2 < 2**127)
    require(31 < 6**2 and 1024*radius < 1025)
    pair = F("0.0456") + F(6, 1024)*F("0.062")
    triple = F("0.0208") + F(6, 1024)*F("0.031")
    parent = modes(3, 400, [941]*3)
    loss = 3*pair*radius + triple*radius**2 + (1+radius)**3*parent + rows(3)
    require(loss < F("0.159"))
    floor = F("0.727") - F("0.159")
    eta = F("24.816760")
    require(base**3*(alpha+F(45322, 10**9)/floor) < eta**3)
    require(275*lo*F("1.21")**3 < floor*F("7.45")**3)

    for cap, threshold in ((21108, F(9605, 387)), (67372, F(9927, 400)),
                           (353057, lower), (263825, F(7321, 295))):
        left, right = log_interval(threshold/(F("1.00000001")*eta))
        low, high = log_interval(F("7.45"))
        require((cap-1)*right < low < high < cap*left)
    require(F("24.8169")*F("1.00000001") < lower < F(7321, 295))
    H = 165*F("6.655")**6
    for m, rate in ((7400, F("24.8175")), (7808, lower)):
        require(m % 8 == 0 and (rate/F("24.8059"))**(12*m) > 27*192*H**2)
    print("residual < 0.000045322, trace root < 24.816760, all tail cutoffs passed")


def lower_check(m, r, count, num, den, bits):
    scale = 5*10**9
    n, refined, edge = geometry(m, list(range(2*m+1)))
    mesh = raw_mesh(m)
    require(n == 4*m and len(refined) == r and set(refined) == set(mesh))
    require(64*r*(r+1)//2 == count)
    require((4*num+256*den)*m*m*scale < 2**bits)
    for x, y in mesh.values():
        for v, cap in (((x, y), 2*m), ((x, x-2*y), 4*m), ((y-2*x, y), 4*m)):
            require(sum(a for _, a in edge(v)) <= cap)
    branches = transitions(127)
    comparison(127, 2, list(range(5)))
    print(3*len(mesh), "projections,", branches, "branches")


if __name__ == "__main__":
    margins()
    lower_check(224, 2220, 157779840, 1762, 71, 63)
    lower_check(320, 3182, 324105792, 7321, 295, 66)
