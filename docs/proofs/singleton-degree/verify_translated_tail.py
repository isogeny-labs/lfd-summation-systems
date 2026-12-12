"""Directed margins in translated-tail.md, Python 3.10+."""
from fractions import Fraction as F

from verify_translated_minimum import certify


def geometry():
    # The strict slope and velocity bounds are checked by certify().
    scale_min, scale_max = F(".0002"), F(".0005")
    phase_min = F(".0005")
    z = 2/scale_min
    v = (2+scale_max*z)/phase_min
    assert (z, v) == (10000, 14000)
    print("twice the limiting tetrahedron, bounds on |z| and |v|,|w|", z, v)
    # Absolute slopes of the phase section endpoints as functions of z.
    assert scale_max/phase_min == 1
    assert F(6, 14) > 0 and F(8, 10) < 1
    # At u_b > 1 the limiting |f''|/Lambda is less than 14/2.
    assert 14*F(1, 2) < 8
    assert 8*F(1, 10**3) < F(".01")
    assert 2*F(".01")/500 < F(".0001")/2
    C1 = 20000
    assert C1 > z
    length = 2*C1*14
    L = length*F(".0004")+2
    assert length == 560000 and L == 226
    eta, c = F(1, 16), F(1, 1024)
    assert eta**(-2) > L
    assert 2*c*L < F(1, 2)
    print("chart length factor", length, "enlarged derivative factor", L)
    print("denominator factor", eta, "low frequency factor", c)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for ratio in (2, 4):
        certify(ratio)
    geometry()
