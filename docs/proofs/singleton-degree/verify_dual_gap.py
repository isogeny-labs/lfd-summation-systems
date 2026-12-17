"""Rational exponent and dual derivative checks for dual-gap.md."""
from fractions import Fraction as F
from itertools import product


def check():
    end, eps = F(1, 54), F(1, 10000)
    cut, rho, thin = F(3, 50), F(1, 20), F(3, 100)
    half = F(1, 2)
    assert 1/(3-2*end) == F(27, 80)
    margins = []
    for q, tau in product((-cut, 0, cut), (0, end)):
        r = tau+eps+F(3, 25)*min(q, 0)
        n = half+q
        a = half+2*tau+4*q-14*r
        p = half-2*tau-2*thin+q
        row = n-16*r, p-16*r, F(1, 5)-8*r, a, (2*a+n)/7-8*r, (3*a+n)/8-8*r
        assert min(row) > 0
        margins.append(row)
    mins = [min(col) for col in zip(*margins)]
    assert mins[-2:] == [F(683, 472500), F(16301, 1080000)]
    print("line margins", *mins)
    # Check the derivative ratios of the leading inverse-linear phase.
    k = 5
    third, fourth = -(k+1), (k+1)*(k+2)
    dual = fourth-3*third**2
    assert dual == -66
    print("derivative ratios", third, fourth, dual)
    # Monomial powers of c, U_1, N_0 in the transformed bound.
    root = (half, 0, 0)
    length = (1, 0, 1)
    derivative = (-3, 2, -2)
    for j, k, expected in [
        (F(1, 14), 0, (F(2, 7), F(1, 7), -F(1, 7))),
        (-F(1, 8), -half, (F(3, 8), -F(1, 4), -F(1, 4))),
        (0, -F(1, 8), (F(3, 8), 0, -F(1, 8))),
    ]:
        powers = tuple(x+j*y+k*z for x, y, z in zip(root, derivative, length))
        assert powers == expected
        print("dual powers", *powers)
    hmu = 2-2*end-cut
    modes = 1+2*cut
    for name, saving, required in [
        ("outside", 2*(2-2*end)-2*rho-2, 1),
        ("low", cut/2-end, F(1, 100)),
        ("high", 20*(cut-rho)-3*cut/2-end, F(1, 100)),
        ("stationary", hmu-modes, F(7, 10)),
        ("amplitude", 1+hmu/2-cut-modes, F(7, 10)),
        ("thin", thin-end, eps),
        ("mesh", half-max(cut/2, F(1, 10))-end, F(1, 100)),
        ("geometric", F(1, 10)-cut/2-end, F(1, 100)),
        ("central high", 3*cut/2-end, F(1, 100)),
        ("layer", rho/2-end, F(1, 200)),
    ]:
        assert saving > required >= eps
        print(name, saving)
    print("absolute saving", eps, "minimum exponent", 1/(3-2*end))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check()
