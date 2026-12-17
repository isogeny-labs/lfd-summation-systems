"""Finite examples of the 2-adic covering and carry reset in cover22.md."""
from fractions import Fraction
from itertools import combinations

from check_center_states import require
from check_sixteenth_attainment import CENTERS


def covers(balls):
    """Check a finite union of cylinders in the odd units, low bits first."""
    levels = {}
    for d, x in balls:
        require(d > 0 and x % 2 == 1)
        levels.setdefault(d, set()).add(x % (1 << d))
    for d in range(max(levels, default=1), 1, -1):
        children = levels.get(d, set())
        bit = 1 << (d-1)
        for x in children:
            if x < bit and x+bit in children:
                levels.setdefault(d-1, set()).add(x)
    return 1 in levels.get(1, set())


def examples():
    balls = [(d, x) for d in (1, 2, 3) for x in range(1, 1 << d, 2)]
    for k in range(len(balls)+1):
        for subset in combinations(balls, k):
            direct = all(any((x-y) % (1 << d) == 0 for d, y in subset)
                         for x in range(1, 8, 2))
            require(covers(subset) == direct)
    centers = CENTERS + (127, 129, 255, 257, 1023, 1025)
    residues = {(sign*p) % 4096 for p in centers for sign in (-1, 1)}
    require(len(residues) == 42)
    other = [(12, x) for x in range(1, 4096, 2) if x not in residues]
    marked = [(12, x) for x in residues]
    require(covers(marked+other) and not covers(marked+other[:-1]))
    print("128 covers tested, 42 signed centers, missing residue detected")


def resets(p, n):
    a, b = p.numerator, p.denominator
    q, e = 1 << n, b.bit_length()
    size = 4*(abs(a)+b+1) << (5*e+8)
    width = 1 << (size-1).bit_length()
    count = 0
    for k in range(q):
        residue = -k*pow(q, -1, b) % b
        for j in range(q):
            i = (j+a*k*pow(b, -1, q)) % q
            s, rem = divmod(b*(i-j)-a*k, q)
            require(rem == 0 and abs(s) <= abs(a)+b)
            for first in (0, b):
                for last in (0, b):
                    x = residue + (first << e) + (last << (4*e+8))
                    require(x < 1 << (5*e+8))
                    diff, rem = divmod(a*x-s, b)
                    require(rem == 0 and 2*abs(diff) <= width)
                    v = 8*((max(0, -diff)+7)//8)
                    for t in range(v, v+8):
                        u = t+diff
                        require(0 <= u < width and 0 <= t < width)
                        require(b*((i+q*u)-(j+q*t)) == a*(k+q*x))
                    count += 1
    return count


if __name__ == "__main__":
    examples()
    total = sum(resets(p, n) for n in range(1, 6)
                for p in (1, -3, Fraction(5, 3), Fraction(-7, 5)))
    require(total == 21824)
    print(total, "prescribed-residue words with eight admissible translates")
