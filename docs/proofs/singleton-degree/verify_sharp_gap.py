"""Exact checks for sharp-gap.md, Python 3.10+."""
from fractions import Fraction as F
from itertools import product


def exponents():
    tau, r, rho, cut, thin = F(1, 100), F(1, 80), F(1, 40), F(3, 100), F(1, 50)
    half = F(1, 2)
    assert 1/(3-2*tau) == F(50, 149)
    assert half-cut >= F(47, 100) > 16*r
    assert half-4*cut >= F(38, 100) > 30*r
    assert half-2*tau-2*thin-cut >= F(40, 100) > 16*r
    print("derivative margins", half-cut-16*r, half-4*cut-30*r,
          half-2*tau-2*thin-cut-16*r)
    param, count = 2-2*tau-cut, 1+2*cut
    for name, saving in [
        ("off band", 2*(2-2*tau)-2-2*rho),
        ("low tail", cut/2-tau),
        ("high tail", 20*(cut-rho)-3*cut/2-tau),
        ("stationary", param-count),
        ("amplitude", 1+param/2-cut-count),
        ("noncentral", r-tau),
        ("discarded", thin-tau),
        ("mesh", half-F(1, 10)-tau),
        ("geometric", F(1, 10)-cut/2-tau),
        ("central high", 3*cut/2-tau),
        ("sharp section", rho/2-tau),
        ("transfer vs gap squared", 1-2*tau),
    ]:
        assert saving >= F(1, 400)
        if name in ("stationary", "amplitude"):
            assert saving > F(4, 5)
        print(name, saving)


def corners():
    # Parameterize a frequency line by x=x0+i dx, y=y0+i dy.
    # Use rational affine endpoints v=A+Bz, w=C+Ez.
    count = 0
    for sigma, dx, dy, A, B, C, E in product(
            (F(2, 3), F(5, 9)), (F(1, 3), F(2, 5)), (F(-1, 7), 0, F(1, 9)),
            (-3, 2), (-2, 1), (-5, 3), (-4, 6)):
        D = F(7, 3)
        q1, q2, q3 = F(1, 11), F(-1, 13), F(2, 17)
        values = []
        for i in range(7):
            x, y = 2+i*dx, F(-1, 3)+i*dy
            z = D*y/x-q1
            phase = x*(sigma*(q2+A+B*z)-(q3+C+E*z))
            assert phase == x*(sigma*(q2+A)-(q3+C))+(sigma*B-E)*(D*y-q1*x)
            values.append(phase)
        assert all(a-2*b+c == 0 for a, b, c in zip(values, values[1:], values[2:]))
        count += 1
    print("affine phase examples", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    exponents()
    corners()
