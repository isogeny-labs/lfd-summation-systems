"""Independent meshes, sizes and rational margins for 129/128."""
from fractions import Fraction as F

from check_center_states import require, transitions
from check_close_states import comparison, geometry
from check_counterexample import raw_mesh
from check_retuned208 import DELTA, LOWER, cutoff
from check_retuned_cells import CUTOFF, THRESHOLD, rates
from check_retuned_graph import FINITE, TARGET


def center():
    m, s = 384, 5*10**9
    n, refined, edge = geometry(m, list(range(2*m+1)))
    mesh = raw_mesh(m)
    require(n == 1536 and len(refined) == 3820 and set(mesh) == set(refined))
    for x, y in mesh.values():
        for v, cap in (((x, y), 2*m), ((x, x-2*y), 4*m), ((y-2*x, y), 4*m)):
            require(sum(w for _, w in edge(v)) <= cap)
    require(65*3820*3821//2 == 474377150)
    require(1284*m*m*s < 2**60 and 257*m*m*s*s < 2**90)
    require((4*248164+256*10000)*m*m*s < 2**72)
    comparison(129, 2, list(range(5)))
    print(3*len(mesh), "projections and", transitions(129), "branches")


def count(delays, rays, num, den):
    bound = 4*10**7
    require(num*bound+den*16*(9*bound+8) < 2**46)
    total = raw = 0
    for c in delays:
        for p in (2**c-1, 2**c+1):
            raw += transitions(p)
            size = ((p+1)//2)*(rays*(rays+1)//2)
            print(p, size)
            total += size
    print(raw, "unfolded branches and", total, "comparisons")
    return total


if __name__ == "__main__":
    center()
    require(count((9, 11, 12, 13), 288, 124079, 5000) == 618080832)
    require(F(124079, 5000)*F("1.00000001") < LOWER)
    require(count((14, 15), 128, 248161, 10000) == 405815424)
    require(count((16,), 128, 248161, 10000) == 541073472)
    require(count((17,), 128, 248161, 10000) == 1082138688)
    threshold = THRESHOLD
    require(F(248161, 10000)*DELTA < threshold < F(248164, 10000))
    cutoff(threshold, 142901)
    rates()
    require(THRESHOLD < F(248163001, 10**7) < F(248164, 10000))
    require([13+w.bit_length()-1 for w in FINITE] == [18, 19, 20, 21])
    require(max(a for a, _ in FINITE.values()) == 24815810 < TARGET)
    require(22 < CUTOFF and F(TARGET, 10**6)*DELTA < threshold)
