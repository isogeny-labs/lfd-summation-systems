"""Finite checks for the changes of the unfolded prediction bit."""

from fractions import Fraction
from itertools import product
from math import comb

from check_second_states import require


def quartic(x, y):
    return 30*(x**4+y**4) + 13*x*y*(x*x+y*y) + 23*x*x*y*y


def check_moments():
    # Equality at five distinct x with y=1 certifies this homogeneous quartic.
    for x in range(-2, 3):
        image = quartic(x+1, -2) + quartic(-2*x, x+1)
        require(169*quartic(x, 1)-10*image ==
                50*(x**4+1) + 37*x*(x*x+1) + 7*x*x)

    # Check the Frobenius estimate by direct multiplication.
    rows = [(1, 0, 0, 1)]
    for n in range(13):
        total = sum((a*a+b*b+c*c+d*d)**2 for a, b, c, d in rows)
        require(total <= Fraction(240, 17)*Fraction(169, 10)**n)
        rows = [image for a, b, c, d in rows
                for image in ((a+b, -2*b, c+d, -2*d), (-2*a, a+b, -2*c, c+d))]


def check_counts():
    # Raise the rate comparison to the 20th power.
    require((Fraction(41, 8)**2 * Fraction(169, 9))**10 * 9
            < Fraction(124, 5)**20 < Fraction(248301, 10000)**20)
    for n in range(1, 100):
        tail = sum(comb(n, j) for j in range(n//10+1))
        require(tail**10 <= Fraction(10, 9)**(10*n)*9**n)
        if n > 1:
            changes = sum(comb(n-1, j) for j in range(n//10+1))
            require(changes <= tail)


def check_paths():
    n, d = 8, 7
    count = 0
    for lag, w, y0 in product(range(1, 5), (-5, -1, 1, 3), (-2, 0, 3)):
        c = d+lag
        paths = {}
        for k in range(1 << n):
            # The same starting target decomposition is used for every K.
            t, y = (1 << c)//3, y0
            b = 0
            for j in range(n):
                b |= ((t >> d) & 1) << j
                y, high = divmod(y+w*((k >> j) & 1), 2)
                t = t//2 + (high << (c-1))
            require(b >> lag == (y0+w*k) % (1 << (n-lag)))
            paths[b] = paths.get(b, 0)+1
            count += 1
        require(len(paths) == 1 << (n-lag))
        require(set(paths.values()) == {1 << lag})
    print(count, "unfolded paths checked")


if __name__ == "__main__":
    check_moments()
    check_counts()
    check_paths()
