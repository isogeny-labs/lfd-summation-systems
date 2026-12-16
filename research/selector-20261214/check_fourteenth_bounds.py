"""Arithmetic and independent projections for the 33 comparison at h=2."""

from fractions import Fraction
from pathlib import Path
from sys import argv

from check_close_states import comparison, geometry
from check_counterexample import raw_mesh
from check_thirteenth_partition import DELAYED, ORDINARY, require


def check_33():
    m, scale = 256, 5*10**9
    n, refined, edge = geometry(m, list(range(2*m+1)))
    raw = raw_mesh(m)
    require(n == 1024 and len(refined) == 2554 and set(refined) == set(raw))
    require(17*2554*2555//2 == 55466495)
    projections = 0
    for x, y in raw.values():
        for v, limit in (((x, y), 2*m), ((x, x-2*y), 4*m), ((y-2*x, y), 4*m)):
            require(sum(a for _, a in edge(v)) <= limit)
            projections += 1
    comparison(33, 2, [0, 1, 2, 3, 4])
    require(1284*m*m*scale < 2**60 and 257*m*m*scale**2 < 2**90)
    require((4*248212+256*10000)*m*m*scale < 2**70)
    require(248212*8*m*m*scale*2**64 < 2**134)
    require((50*72+1241)*(6*12)**2*6*10**10 < 2**61)
    require(6*(3*48)**2 == 124416)
    print(projections, "raw projections and determinant slack checked")


def comparison_bounds():
    cap = Fraction(248212, 10000)
    upper = Fraction(695, 28)
    lower = Fraction(49643, 2000)
    require(Fraction(1241, 50) < cap < cap*(1+Fraction(1, 2**134)) < upper < lower)
    require(lower/upper == Fraction(347501, 347500))
    require(max(v for group in ORDINARY.values() for v in group.values()) < 10**6*cap)
    require(max(DELAYED.values()) < 10**6*cap)
    require(DELAYED[3, 1, 9] == 24815834 and DELAYED[17, 1, 7] == 24816993)
    require(2*341+2*241 == 1164 and Fraction(24816993, 10**6) < cap)
    print("gap ratios", lower/upper, "and 1 + 2^(-134)")


def folded_bounds(path):
    # The original executable enforces the older cap. Require the smaller
    # bound on all six final integer maxima, ignoring the sampled iterations.
    expected = {(1 << c)+s: ((2 << c)+s+1)*528*32
                for c in range(11, 14) for s in (-1, 1)}
    require(sum(expected.values()) == 968985600)
    for line in Path(path).read_text().splitlines():
        if " entries " not in line:
            continue
        p, _, size, label, upper = line.split()
        require(label == "bound" and expected.pop(int(p)) == int(size))
        require(0 < Fraction(upper) <= Fraction(248212, 10000))
    require(not expected)
    print("six delayed bounds at most 24.8212")


if __name__ == "__main__":
    check_33()
    comparison_bounds()
    if len(argv) > 1:
        folded_bounds(argv[1])
