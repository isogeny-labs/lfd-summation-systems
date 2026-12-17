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


def linked_bounds():
    # At a fixed delay 16 these are all possible low nibbles of w.
    # In each direction also test longer agreements, including negative w.
    seen = {5: set(), 13: set(), 1: set()}
    for w in range(-4095, 4096, 2):
        normalized = -w if w & 2 else w
        if normalized % 8 == 5:
            key = normalized % 16
            require(key in (5, 13))
        else:
            require(normalized % 8 == 1)
            key = 1
            if normalized == 1:
                require(abs(w) == 1)
            else:
                d = normalized - 1
                m = (d & -d).bit_length()-1
                require(m >= 3 and (d >> m) % 2 == 1)
        seen[key].add(w % 16)
    require(seen == {5: {5, 11}, 13: {3, 13}, 1: {1, 7, 9, 15}})

    positive = checks = 0
    for states, rays, guesses in ((40960, 96, 4), (40960, 48, 4), (122880, 64, 8)):
        entries = states*rays*(rays+1)//2
        positive += entries
        checks += guesses*entries
    require((positive, checks) == (494469120, 3000238080))
    top = 10**7*248212*104
    right = top//(10000*2583)
    require(top == 258140480000000 < 2**48 and right == 9993824)
    b = 4*10**7
    entry = 2583*right*b + 104*16*10**7*(9*b+8)
    require(entry == 7022962028800000000 < 2**63 and entry**2 < 2**127)
    print("linked counts", positive, checks, "signed entry bound", entry)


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
    linked_bounds()
    if len(argv) > 1:
        folded_bounds(argv[1])
