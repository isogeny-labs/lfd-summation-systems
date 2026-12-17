"""Certify the optimal common factor in the departing-pattern inequalities."""

from fractions import Fraction
from math import prod
from pathlib import Path

from check_eleventh import partition


def require(value):
    if not value:
        raise ArithmeticError("twelfth-place comparison failed")


CUT = Fraction(15170, 611)
SCALE = CUT * Fraction(104, 2583)
DISCOUNT = Fraction(199, 200)


def residual(departure):
    """Checked right multiplier divided by its unrounded target."""
    return int(SCALE * int(departure)) / (SCALE * departure)


def factors(name):
    text = Path(__file__).with_name(f"check_{name}.cpp").read_text()
    data = text.split("const vector<I> w={")[1].split("};")[0]
    weights = list(map(int, data.split(",")))
    require(len(weights) == (256 if name == "exact" else 64))
    require(all(9500000 <= w <= 10000000 for w in weights))
    discounts = [1, DISCOUNT] if name == "double_shift" else [1]
    return [max(residual(w*d) for d in discounts) for w in weights]


def successors(p, size):
    return (2*p) % size, (2*p+1) % size


def certificate(f, cube):
    # Work in cubes, so no root extraction or floating-point comparison
    # enters the proof. Only the final edge checks are needed for validity.
    size = len(f)
    a = [Fraction(1)] * size
    for iteration in range(1, size+1):
        updated = [
            max(a[p], f[p]**3 * max(a[q] for q in successors(p, size)) / cube)
            for p in range(size)
        ]
        if updated == a:
            break
        a = updated
    require(min(a) > 0)
    for p in range(size):
        for q in successors(p, size):
            require(f[p]**3 * a[q] <= cube * a[p])
    return iteration


def shifts():
    # At the shortest delay c=D+1 the new high bit is supplied by the
    # branch. For greater c it is the next old bit. Allow either value.
    for length in (6, 8):
        size = 1 << length

        def pattern(t):
            return sum((((t >> j) ^ (t >> (j+1))) & 1) << (length-1-j)
                       for j in range(length))

        for t in range(2*size):
            p = pattern(t)
            require(p == pattern(2*size-1-t))
            for bit in (0, 1):
                new = t//2 + bit*size
                require(pattern(new) in successors(p, size))


def verify():
    require(SCALE == Fraction(2960, 2961))
    tables = {name: factors(name) for name in ("extra", "double_shift", "exact")}
    require([i for i, f in enumerate(tables["exact"]) if f == 1] == [221])
    cycle = (45, 27, 54)
    for p, q in zip(cycle, cycle[1:] + cycle[:1]):
        require(q in successors(p, 64))
    cube = prod(tables["double_shift"][p] for p in cycle)
    require(cube == Fraction(2501624458853493099957859707,
                             2501624622166886114430036800))
    upper = 1 - Fraction(21760, 10**12)
    require((upper-Fraction(1, 10**12))**3 < cube < upper**3)
    for name, f in tables.items():
        require(all(0 < v <= 1 for v in f))
        print(name, 2*len(f), "edges checked at iteration", certificate(f, cube))
    print("optimal cubed factor", cube)
    require(upper == Fraction(781249983, 781250000))
    # Check the earlier ordinary and delayed bounds at the improved cap.
    partition(CUT*upper)
    require(Fraction(422, 17) < Fraction(720, 29) < CUT*upper)
    lower = Fraction(15468, 623)
    gap = Fraction(247501, 247500)
    require(lower/CUT < gap < lower/(CUT*upper))
    print("improved gap ratio exceeds", gap)
    require((4*15468+256*623)*768**2*(5*10**9) < 2**70)


if __name__ == "__main__":
    shifts()
    verify()
