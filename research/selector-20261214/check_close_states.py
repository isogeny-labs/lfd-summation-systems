"""Independent geometry and folded carry checks for check_close.cpp."""

from bisect import bisect_right
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
from random import Random

from check_second_states import require


def canonical(v):
    x, y = v
    return (-x, -y) if x+y < 0 or (x+y == 0 and x < 0) else v


def direction(v):
    x, y = canonical(v)
    g = gcd(x, y)
    return x//g, y//g


def apply(bit, v):
    x, y = v
    return (y-2*x, y) if bit else (x, x-2*y)


def det(v, w):
    return v[0]*w[1] - v[1]*w[0]


def geometry(m, ticks):
    ticks = ticks + [4*m-t for t in ticks[-2::-1]]
    require(ticks[0] == 0 and ticks[-1] == 4*m and 2*m in ticks)
    rays = [(m, t-m) if t < 2*m else (3*m-t, m) for t in ticks]
    for i, (a, b) in enumerate(zip(ticks, ticks[1:])):
        require(a < b and m % (b-a) == a % (b-a) == 0)
        require(canonical(rays[i][::-1]) == rays[-i % (len(ticks)-1)])
    refined = {direction(v) for x, y in rays[:-1]
               for v in ((x, y), (2*x, x-y), (y-x, 2*y))}
    require({direction(v[::-1]) for v in refined} == refined)

    def edge(v):
        x, y = canonical(v)
        r = max(x, y)
        h = m*(r+y if x >= y else 3*r-x)
        i = bisect_right(ticks, Fraction(h, r))-1
        a, b = rays[i:i+2]
        d = det(a, b)
        u, w = Fraction(m*det((x, y), b), d), Fraction(m*det(a, (x, y)), d)
        require(u.denominator == w.denominator == 1)
        require(u > 0 and w >= 0 and u+w == r)
        require(w*(ticks[i+1]-ticks[i]) == h-r*ticks[i])
        require((u*a[0]+w*b[0], u*a[1]+w*b[1]) == (m*x, m*y))
        return ((i, int(u)), ((i+1) % (len(ticks)-1), int(w)))

    for v in refined:
        edge(v)
        for bit in (0, 1):
            edge(apply(bit, v))
    return len(ticks)-1, sorted(refined), edge


def comparison(p, m, ticks):
    n, refined, edge = geometry(m, ticks)
    rng = Random(43007)
    packed = {}
    full = {}
    for c in range((p+1)//2):
        for y in range(n):
            for x in range(y+1):
                form = (rng.randrange(100, 200), rng.randrange(-90, 91),
                        rng.randrange(100, 200))
                packed[c, x, y] = form
                for i, j in ((x, -y % n), (y, -x % n)):
                    full[c, i, j] = form
                    full[p-c, -i % n, -j % n] = form[::-1]
    require(len(full) == (p+1)*n*n)

    def read(c, i, j):
        if 2*c > p:
            return read(p-c, -i % n, -j % n)[::-1]
        return packed[c, min(i, j), max(i, j)]

    def value(form, z):
        a, b, d = form
        x, y = z
        return a*x*x + 2*b*x*y + d*y*y

    def evaluate(c, x, y, z, lookup):
        return sum(u*v*value(lookup(c, i, j), z) for i, u in x for j, v in y)

    def raw(c, i, j):
        return full[c, i, j]

    maps = {(i, v): edge(apply(i, v)) for i in (0, 1) for v in refined}
    checks = 0
    for c in range(p+1):
        branches = [(i, j, k, (c-i+j+p*k)//2)
                    for i, j, k in product(range(2), repeat=3) if (c-i+j+p*k)%2 == 0]
        for x, y in product(refined, repeat=2):
            original = direction(y[::-1])
            for z in ((1, 0), (0, 1), (1, 1)):
                direct = sum(evaluate(d, maps[i, x], maps[j, original], apply(k, z), raw)
                             for i, j, k, d in branches)
                folded = 0
                for k in (0, 1):
                    j = (c+k)%2
                    folded += evaluate((c+j+p*k)//2, maps[0, x], maps[1-j, y], apply(k, z), read)
                    folded += evaluate((c-j+p*k)//2, maps[1, x], maps[j, y], apply(k, z), read)
                require(direct == folded)
            checks += 1
    print(p, checks, "expanded comparisons passed")


def close_pair():
    # Evaluate all target carries directly, independently of the folded grid.
    from check_sixth_states import direct, recurse

    count = 0
    for p in (63, 65):
        for depth in range(1, 5):
            for t in range(p+1):
                args = (p, depth, t, (1, -3), (-2, 1), (2, 5))
                require(direct(*args) == recurse(*args))
                count += 1
    print(count, "direct versus recursive comparisons at 63 and 65")
    require(Fraction(422, 17) < Fraction(720, 29) < Fraction(22991, 926)
            < Fraction(3327, 134) < Fraction(7474, 301))
    require(Fraction(24830550, 1000000) < Fraction(7474, 301))


if __name__ == "__main__":
    close_pair()
    source = Path(__file__).with_name("check_close.cpp").read_text()
    data = source.split("vector<int> t={", 1)[1].split("};", 1)[0]
    count, refined, _ = geometry(768, [int(a) for a in data.split(",")])
    require((count, len(refined)) == (1066, 2490))
    print(count, "base rays and", len(refined), "refined directions checked")
    ticks = [int(a) for a in data.split(",")]
    dense = []
    for x, y in zip(ticks, ticks[1:]):
        dense.append(x)
        if y - x > 1:
            require((x+y) % 2 == 0)
            dense.append((x+y)//2)
    count, refined, _ = geometry(768, dense + ticks[-1:])
    require((count, len(refined)) == (2032, 4796))
    print(count, "subdivided rays and", len(refined), "refined directions checked")
    for m, r in ((96, 940), (132, 1286)):
        count, refined, _ = geometry(m, list(range(2*m+1)))
        require((count, len(refined)) == (4*m, r))
        print(count, "uniform rays and", len(refined), "refined directions checked")
    for center in (7, 43, 9, 63, 65, 85):
        comparison(center, 4, [0, 2, 4, 5, 6, 8])
    require(Fraction(8966, 361)/Fraction(2583, 104) == Fraction(932464, 932463))
