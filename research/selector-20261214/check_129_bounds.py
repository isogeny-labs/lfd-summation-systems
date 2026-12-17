"""Independent meshes, sizes and rational margins for 129/128."""
from fractions import Fraction as F
from pathlib import Path

from check_center_states import require, transitions
from check_close_states import comparison, direction, geometry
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


def aligned():
    m, s = 1260, 2*10**9
    src = Path(__file__).with_name("center_knots.hpp").read_text()
    ticks = [int(t) for t in src.split("half={")[1].split("}")[0].split(",") if t.strip()]
    n, refined, edge = geometry(m, ticks)
    require(n == 1792 and len(refined) == 4370)
    rays = [(m, t-m) for t in ticks] + [(t-m, m) for t in ticks[-2:0:-1]]
    mesh = {}
    for v in rays + [z for x, y in rays for z in ((2*x, x-y), (y-x, 2*y))]:
        mesh.setdefault(direction(v), v)
    require(set(mesh) == set(refined))
    for x, y in mesh.values():
        for v, cap in (((x, y), 2*m), ((x, x-2*y), 4*m), ((y-2*x, y), 4*m)):
            require(sum(w for _, w in edge(v)) <= cap)
    require(65*4370*4371//2 == 620791275)
    require(1284*m*m*s < 2**62 and 257*m*m*s*s < 2**91)
    require((4*190614+256*7681)*m*m*s < 2**74)
    require(THRESHOLD < F(190167, 7663) < F(248162788, 10**7))
    require(F(248162788, 10**7) < F(190614, 7681) < F(248163001, 10**7))
    print(3*len(mesh), "aligned projections")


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
    aligned()
    require(count((9, 11, 12, 13), 288, 124079, 5000) == 618080832)
    require(F(124079, 5000)*F("1.00000001") < LOWER)
    require(count((14, 15), 128, 248161, 10000) == 405815424)
    require(count((16,), 128, 248161, 10000) == 541073472)
    require(count((17,), 128, 248161, 10000) == 1082138688)
    threshold = THRESHOLD
    require(F(248161, 10000)*DELTA < threshold < F(248164, 10000))
    cutoff(threshold, 142901)
    rates()
    require(THRESHOLD < F(248162788, 10**7) < F(248163001, 10**7) < F(248164, 10000))
    factor = F(248162788, 248162656)
    require(DELTA < factor and 248161000 < 248162656)
    require(factor*F(248163001, 10**7) < F(248163505, 10**7) < F(206006, 8301))
    require(248163505 - 248163001 == 504 and 248162788 - 248162656 == 132)
    require([((p+1)//2)*n*(n+1)//2 for p, n in
             ((129, 1792), (129, 4342), (1023, 1792), (1025, 4342))]
            == [104424320, 612862445, 822542336, 4836898989])
    require([(2**c-1, 2**c+1) for c in range(1, 9)] ==
            [(1, 3), (3, 5), (7, 9), (15, 17), (31, 33), (63, 65), (127, 129), (255, 257)])
    print("both endpoint sequences separated from 129 except its own term, factor", factor)
    require([13+w.bit_length()-1 for w in FINITE] == [18, 19, 20, 21])
    require(max(a for a, _ in FINITE.values()) == 24815810 < TARGET)
    require(22 < CUTOFF and F(TARGET, 10**6)*DELTA < threshold)
