"""Independent geometry, carries and gap arithmetic for the new comparisons."""

from fractions import Fraction

from check_center_states import require, transitions
from check_close_states import comparison, geometry
from check_counterexample import raw_mesh
from check_thirteenth_partition import DELAYED


def geometry_checks():
    total = projections = branches = 0
    for p, m, r, count in (
        (13, 48, 460, 742210),
        (127, 96, 940, 28305280),
        (129, 160, 1582, 81389945),
        (255, 96, 940, 56610560),
        (257, 96, 940, 57052830),
        (255, 224, 2220, 315559680),
        (257, 256, 2554, 420892815),
    ):
        n, refined, edge = geometry(m, list(range(2*m+1)))
        raw = raw_mesh(m)
        require(n == 4*m and len(refined) == r and set(refined) == set(raw))
        require((p+1)*r*(r+1)//4 == count)
        total += count
        for x, y in raw.values():
            for v, cap in (((x, y), 2*m), ((x, x-2*y), 4*m), ((y-2*x, y), 4*m)):
                require(sum(a for _, a in edge(v)) <= cap)
                projections += 1
        branches += transitions(p)
        comparison(p, 2, list(range(5)))
    require((4*9927+256*400)*160**2*5*10**9 < 2**64)
    require(9927*8*96**2*5*10**9*2**64 < 2**126)
    S = 5*10**9
    require(1284*256**2*S < 2**59 and 257*256**2*S**2 < 2**89)
    require((4*9605+256*387)*256**2*S < 2**66)
    require(9605*8*256**2*S*2**64 < 2**129)
    require(total == 224100825+736452495 and projections == 14586+14322)
    require(branches == 3144+2056)
    print(total, "packed tests,", projections, "projections,", branches, "branches")


def predictions():
    require(2*(128+17+1)*64**3 == 76546048)
    cap = max(DELAYED[p, 1, d] for p, d in ((3, 9), (15, 8), (21, 8)))
    require(24805303 < cap == 24815834)
    require(Fraction(4963, 200) < Fraction(cap, 10**6) < Fraction(9703, 391)
            < Fraction(124083, 5000) < Fraction(9927, 400))
    print("prediction gap ratio", Fraction(9703, 391)/Fraction(cap, 10**6))


if __name__ == "__main__":
    geometry_checks()
    predictions()
