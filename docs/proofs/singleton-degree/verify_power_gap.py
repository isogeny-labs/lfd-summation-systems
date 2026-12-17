"""Exact rational checks for the exponent estimates in power-gap.md."""
from fractions import Fraction as F
from math import gcd


def exponents():
    half = F(1, 2)
    tau, cut, margin = F(1, 1000), F(1, 100), F(3, 10)
    power = 1/(3-2*tau)
    assert power == F(500, 1499)
    assert power-F(1, 3) == F(1, 4497)
    print("power", power, "gain", power-F(1, 3))
    # B upper, N0^5 B lower and N0 lower on the retained pieces.
    for name, available in [
        ("B inverse", half+2*tau-4*cut),
        ("N0^5 B", half-2*tau-3*cut),
        ("N0", half-cut),
    ]:
        assert available > margin
        print(name, "margin", available-margin)

    count = 1+2*cut
    parameter = 2-2*tau-cut
    split = F(1, 10)
    # Positive exponents correspond to error decay. Log factors are separate.
    for name, saving in [
        ("thin lines", cut-tau),
        ("fifth derivative", margin/64-tau),
        ("outside", 2*(2-2*tau)-2),
        ("low tail", cut/2-tau),
        ("high tail", 5*cut/2-tau),
        ("stationary", parameter-count),
        ("amplitude", 1+parameter/2-cut-count),
        ("mesh", half-max(cut/2, split)-tau),
        ("oscillatory", split-cut/2-tau),
        ("transfer vs gap squared", 3-2*tau-2),
    ]:
        assert saving > F(3, 1000)
        if name in ("stationary", "amplitude"):
            assert saving > F(9, 10)
        if name in ("mesh", "oscillatory"):
            assert saving > F(9, 100)
        print(name, "saving", saving)


def lattice():
    # Test the determinant, central progression and signed phase folding.
    count = 0
    for d in range(1, 16):
        for m in range(d+1):
            if gcd(m, d) != 1:
                continue
            R = 4*d*d
            sigma = F(m, d) + F(1, R)
            theta = F(1, 2*d) + F(m-2, 3)
            folded = (d*theta+F(1, 2)) % 1 - F(1, 2)
            zeta = R*folded/d
            assert -F(1, 2) <= d*zeta/R < F(1, 2)
            for h in range(1, 4*d+1):
                for p in range(4*m+2):
                    det = (m-sigma*d)*F(h, R)-F(d, R)*(p-sigma*h)
                    assert R*det == m*h-d*p
                    assert (det == 0) == (h % d == 0 and p == m*(h//d))
                    if not det:
                        assert (h*theta-F(h, R)*zeta) % 1 == 0
                    count += 1
    print("lattice examples", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    exponents()
    lattice()
