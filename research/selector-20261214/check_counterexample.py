"""Independent geometry, counts and folded transfer checks for 31, 33, 85, 127 and 129."""

from fractions import Fraction
from math import gcd

from check_center_states import require, transitions
from check_close_states import comparison, geometry
from check_sixth_states import direct, recurse


def raw_mesh(m):
    rays = [(m, t-m) if t < 2*m else (3*m-t, m) for t in range(4*m)]
    candidates = rays + [v for x, y in rays for v in ((2*x, x-y), (y-x, 2*y))]
    seen = {}
    for a, b in candidates:
        if a+b < 0 or (a+b == 0 and a < 0):
            a, b = -a, -b
        d = gcd(a, b)
        seen.setdefault((a//d, b//d), (a, b))
    return seen


def check():
    total = 0
    projections = 0
    for p, m, r, count in ((31, 192, 1900, 28895200),
                           (33, 128, 1274, 13806975),
                           (85, 160, 1582, 53842579),
                           (127, 160, 1582, 80137792),
                           (129, 160, 1582, 81389945)):
        half = (p+1)//2
        n, refined, edge = geometry(m, list(range(2*m+1)))
        raw = raw_mesh(m)
        require(n == 4*m and len(refined) == r and set(refined) == set(raw))
        require(half*r*(r+1)//2 == count)
        for x, y in raw.values():
            for v, cap in (((x, y), 2*m), ((x, x-2*y), 4*m), ((y-2*x, y), 4*m)):
                require(sum(a for _, a in edge(v)) <= cap)
                projections += 1
        require(transitions(p) == 4*(p+1))
        for depth in range(1, 5):
            for t in range(p+1):
                args = (p, depth, t, (1, -3), (2, 1), (-1, 4))
                require(direct(*args) == recurse(*args))
                total += 1
        comparison(p, 2, [0, 1, 2, 3, 4])
        s = 5*10**9
        require(1284*m*m*s < 2**59)
        require(257*m*m*s*s < 2**89)
        require((4*31029+256*1250)*m*m*s < 2**67)
        require((4*49643+256*2000)*m*m*s < 2**68)
        if p in (127, 129):
            require((4*124083+256*5000)*m*m*s < 2**68)
            require(124083*8*m*m*s*2**64 < 2**132)
        print(p, n, "rays,", r, "refined,", count, "packed tests per side")
    require(total == 1640 and projections == 23760)
    require(Fraction(124083, 5000) < Fraction(248212, 10000) < Fraction(49643, 2000))
    require(Fraction(49643, 2000) < Fraction(12411, 500) < Fraction(9929, 400)
            < Fraction(3500, 141) < Fraction(31029, 1250))
    require(Fraction(3500, 141)/Fraction(9929, 400) == Fraction(1400000, 1399989))
    require({31, 85}.isdisjoint({1, 3, 5, 11, 21, 15, 17, 43, 7, 9, 65, 63}))
    print(total, "direct carry checks,", projections, "raw edges")


if __name__ == "__main__":
    check()
