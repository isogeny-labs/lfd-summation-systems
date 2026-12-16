"""Independent row counts, arithmetic bounds and box sizes for delays 13–16.

Only the C++ integer tests certify the rate caps. This checks prerequisites
and implications, including the geometry of the 288- and 208-ray endpoint meshes.
"""
from bisect import bisect_right
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
from re import findall

from check_center_states import image, primitive, require, transitions


def projections(name, m):
    source = Path("check_adaptive.cpp").read_text()
    part = source.split("vector<int> "+name+"() {")[1].split("};")[0]
    half = list(map(int, findall(r"\d+", part)))
    ticks = half + [1440-t for t in reversed(half[:-1])]
    require(len(ticks) == m+1 and ticks == sorted(set(ticks)))
    require(half[0] == 0 and half[-1] == 720 and 360 in half)
    vectors = [(360, t-360) if t <= 720 else (1080-t, 360) for t in ticks]
    norm = [isqrt(10000*(x*x+y*y)-8769*x*y) for x, y in vectors]
    q = 1 << 25
    peak = 0
    for i, v in enumerate(vectors[:-1]):
        for bit in (0, 1):
            x, y = image(bit, v)
            if x+y < 0 or (x+y == 0 and x < 0):
                x, y = -x, -y
            r = max(x, y)
            tick = 360*(3*r-x if x < y else r+y)
            j = bisect_right(ticks, tick//r)-1
            require(0 <= j < m)
            d = ticks[j+1]-ticks[j]
            w = tick-r*ticks[j]
            u = r*d-w
            require(u > 0 and 0 <= w < r*d)
            for k, a in enumerate((x, y)):
                require(u*vectors[j][k]+w*vectors[j+1][k] == 360*d*a)
            den = 360*d*norm[i]
            rows = [q*z*norm[j+k] for k, z in enumerate((u, w))]
            require(max(rows)+den < 2**64)
            weights = [-(-z//den) for z in rows]
            require(sum(weights) <= 3*q)
            peak = max(peak, sum(weights))
    print(2*m, "projections, largest weight sum", peak, "in units of 2^-25")


def mobius(limit):
    mu = [0]*(limit+1)
    mu[1] = 1
    for i in range(1, limit+1):
        for j in range(2*i, limit+1, i):
            mu[j] -= mu[i]
    return mu


def boxes():
    # Independent counts by inclusion-exclusion over odd common divisors.
    mu = mobius(131070)
    for n, expected in ((8190, 13592333), (16382, 54386057),
                        (32766, 217558349), (32768, 217585349)):
        count = sum(mu[d]*((n//d+1)//2)**2 for d in range(1, n+1, 2))
        require(count == expected and 2*((n-1) | 1) < 65536)
        print(n, count, "reduced positive odd pairs")
    triangle = sum(mu[d]*(32767//d)*(32767//d+1)//2 for d in range(1, 32768, 2))
    require(triangle == primitive(32767) == 435156651)
    # The following larger box requires a separate exclusion of *every*
    # nonexact multiplier at c=16, beyond the two fixed-center tests.
    require(sum(mu[d]*((65536//d+1)//2)**2 for d in range(1, 65537, 2)) == 870325507)
    require(sum(mu[d]*(65535//d)*(65535//d+1)//2 for d in range(1, 65536, 2)) ==
            primitive(65535) == 1740638809)
    require(2*65535 < 2**17)
    # The entire box is covered once all nonexact deviations are excluded.
    n = 2**17-2
    require(sum(mu[d]*((n//d+1)//2)**2 for d in range(1, n+1, 2)) == 3481270309)
    print(n, 3481270309, "reduced positive odd pairs")
    # At height 32769 a nonexact deviation with first delay 16 enters.
    x, y = 32769, 32767
    require(gcd(x, y) == 1 and x+y == 2**16)
    require((-x*pow(y, -1, 2**17)-1) % 2**17 == 2**16 and y > 1)


def counts():
    # A positive 2x2 matrix with entries bounded by B. First and second
    # blends have absolute entry bounds 3B+2 and 9B+8.
    B, q = 40000000, 2**25
    require(3*q*(3*B+2) < 2**63 and 9*B+8 < 2**31)
    require(16*(9*B+8) < 2**63)
    for a, b in ((248150, 10000), (2481525, 100000), (248152, 10000)):
        require(a*B+b*16*(9*B+8) < 2**50 and 2*2**100 < 2**127)
        require(F(248152561*b, 10**7*a) > F("1.0000002"))
    for c, rays, expected in ((13, 288, 340959888), (14, 288, 681878160),
                              (15, 208, 712266984), (16, 208, 1424512232)):
        size = raw = 0
        for p in (2**c-1, 2**c+1):
            raw += transitions(p)
            rows = (p+1)//2*(rays*(rays+1)//2)
            require(rows < 2**31)
            size += rows
        require(size == expected and raw == 8*(2**c+1))
        print(c, rays, "rays,", size, "comparisons,", raw, "unfolded branches")


if __name__ == "__main__":
    projections("endpoint_grid", 288)
    projections("delay15_grid", 208)
    boxes()
    counts()
