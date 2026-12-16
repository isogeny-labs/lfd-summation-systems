"""Verify weighted Schur remainder bounds for both complement signs."""
from fractions import Fraction as Q

import numpy as np

from check_deep_bounds import positive
from check_queue_products import F, J, require
from check_signed_parent import inverse, upper

SCALE = 256
LEFT = (
    (376, 0, 25, 0, -207, 0, 23, 0, 0, 52, 0),
    (0, 741, 0, 292, 0, -48, 0, 24, 1, 0, 13),
    (25, 0, 715, 0, 173, 0, -392, 0, 0, 157, 0),
    (0, 292, 0, 755, 0, -295, 0, -325, -71, 0, 106),
    (-207, 0, 173, 0, 1594, 0, -239, 0, 0, 438, 0),
    (0, -48, 0, -295, 0, 1400, 0, 224, -71, 0, 274),
    (23, 0, -392, 0, -239, 0, 1680, 0, 0, -137, 0),
    (0, 24, 0, -325, 0, 224, 0, 1115, -284, 0, 128),
    (0, 1, 0, -71, 0, -71, 0, -284, 699, 0, 101),
    (52, 0, 157, 0, 438, 0, -137, 0, 0, 1356, 0),
    (0, 13, 0, 106, 0, 274, 0, 128, 101, 0, 1464),
)
RIGHT = (
    (2804, 0, 431, 0, 389, 0, 283, 0, 0, -220, 0),
    (0, 3224, 0, -677, 0, 297, 0, 68, -145, 0, 138),
    (431, 0, 1811, 0, -244, 0, 139, 0, 0, -36, 0),
    (0, -677, 0, 1183, 0, 18, 0, 173, -175, 0, -23),
    (389, 0, -244, 0, 915, 0, 39, 0, 0, -7, 0),
    (0, 297, 0, 18, 0, 1606, 0, 121, 169, 0, 84),
    (283, 0, 139, 0, 39, 0, 400, 0, 0, 38, 0),
    (0, 68, 0, 173, 0, 121, 0, 845, -4, 0, 231),
    (0, -145, 0, -175, 0, 169, 0, -4, 774, 0, 75),
    (-220, 0, -36, 0, -7, 0, 38, 0, 0, 352, 0),
    (0, 138, 0, -23, 0, 84, 0, 231, 75, 0, 366),
)
# Strict upper bounds in millionths. Depths 12,13,14 seed a three-step induction.
CAPS = (535555, 196938, 94784, 55283, 37453, 20957, 12927, 9542,
        6093, 3725, 2652, 1836, 1094, 771, 542)


def spectral(a, den, cap):
    """Certify the Euclidean operator norm of a/den below cap/1000."""
    gram = a.T @ a
    positive(tuple(tuple((i == j)*(cap*den)**2 - 10**6*v
                         for j, v in enumerate(row)) for i, row in enumerate(gram)))


def check():
    left, right = (np.array(m, dtype=object) for m in (LEFT, RIGHT))
    signs = np.array(J[1:], dtype=object)
    for m, cap in ((left, 11), (right, 18)):
        require(np.array_equal(m, m.T))
        require(np.array_equal(m, signs[:, None]*m*signs))
        require(max(abs(m).sum(axis=1)) < cap*SCALE)
    li, ld = inverse(left)
    ri, rd = inverse(right)
    digits = np.array(F, dtype=object)
    flips = np.array(J, dtype=object)
    require(J[0] == 1 and all(t in (-1, 1) for t in J))
    require(np.array_equal(digits[1], flips[:, None]*digits[0]*flips))
    maxima = [0]*len(CAPS)

    def visit(g, depth):
        a = g[0, 0]
        require(a > 0)
        y = g[1:, 0]
        e = a*g[1:, 1:] - y[:, None]*g[0, 1:]
        bound = upper(SCALE**2 * (ri @ e @ li), rd*ld*a*a)
        maxima[depth] = max(maxima[depth], bound)
        if depth == 3:
            t = li @ e.T
            spectral(t @ left, ld*a*a, 548)
            spectral(SCALE*t, ld*a*a, 220)
            require(upper(y @ left, SCALE*a) <= 335000)
            require(upper(y, a) <= 174000)
        if depth+1 < len(CAPS):
            # Bitwise complement is J-conjugation, preserving all tested norms.
            for digit in (digits if depth else digits[:1]):
                visit(g @ digit, depth+1)

    visit(np.eye(len(J), dtype=object), 0)
    require(tuple(maxima) == CAPS)
    x = Q(26, 100)  # check_queue_products.products
    h = 1 - x*Q(174, 1000)
    factor = (Q(548, 1000) + Q(220, 1000)*x*Q(335, 1000)/h)/h
    require(factor < Q(595, 1000))
    require(CAPS[12] == max(CAPS[12:]))
    print("Weighted Schur maxima rounded up in millionths", maxima)
    print("Three-step contraction <", factor)


if __name__ == "__main__":
    check()
