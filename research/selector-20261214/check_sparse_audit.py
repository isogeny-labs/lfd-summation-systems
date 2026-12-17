"""Independent determinant geometry, expanded table and unfolded carry checks."""
from itertools import product
from math import gcd
from pathlib import Path
from random import Random
import re
import sys


def require(test):
    if not test:
        raise ArithmeticError("sparse selector check failed")


def norm(v):
    return max(map(abs, v))


def direction(v):
    x, y = v
    g = gcd(x, y)
    if x+y < 0 or (x+y == 0 and x < 0):
        g = -g
    return x//g, y//g


def det(v, w):
    return v[0]*w[1]-v[1]*w[0]


def apply(k, v):
    x, y = v
    return (x, x-2*y) if k == 0 else (y-2*x, y)


def geometry(m, ticks):
    require(ticks == sorted(set(ticks)) and ticks[0] == 0 and ticks[-1] == 2*m)
    require(all(m % (b-a) == a % (b-a) == 0 for a, b in zip(ticks, ticks[1:])))
    half = [(m, t-m) for t in ticks]
    rays = half+[v[::-1] for v in reversed(half[:-1])]
    n = len(rays)-1

    def edge(v):
        # Locate the bounding rays by orientation alone, including the antipode.
        if det(rays[0], v) < 0 or (not det(rays[0], v) and v[0] < 0):
            v = (-v[0], -v[1])
        lo, hi = 0, n
        while hi-lo > 1:
            j = (lo+hi)//2
            if det(rays[j], v) >= 0:
                lo = j
            else:
                hi = j
        r, s = rays[lo:hi+1]
        d = det(r, s)
        a, e = divmod(m*det(v, s), d)
        b, f = divmod(m*det(r, v), d)
        require(e == f == 0 and a > 0 and b >= 0 and a+b == norm(v))
        require(all(a*u+b*w == m*z for u, w, z in zip(r, s, v)))
        return ((lo, a), (hi % n, b))

    return rays[:-1], edge


def mesh(m, fine, coarse):
    require(set(coarse) <= set(fine))
    rays, fi = geometry(m, fine)
    knots, co = geometry(m, coarse)
    index = {r: i for i, r in enumerate(rays)}
    embed = [index[k] for k in knots]
    cuts = {direction(z): z for z in rays}
    for v in rays:
        for k in (0, 1):
            # Solve A_k z = 2v by Cramer's rule.
            a, b = apply(k, (1, 0)), apply(k, (0, 1))
            require(det(a, b) == -2)
            z = (det(b, v), det(v, a))
            require(apply(k, z) == (2*v[0], 2*v[1]))
            cuts.setdefault(direction(z), z)
    require({direction(z[::-1]) for z in cuts} == set(cuts))
    for z in cuts.values():
        base = z in index
        require(norm(z) <= (1 if base else 2)*m)
        for v in (z, apply(0, z), apply(1, z)):
            require(norm(v) <= (3 if base else 4)*m)
            # Coarse projection equals projection through the fine grid.
            composed = {}
            for i, a in fi(v):
                for j, b in co(rays[i]):
                    if a*b:
                        composed[j] = composed.get(j, 0) + a*b
            require(composed == {j: m*a for j, a in co(v) if a})
            for edge, grid in ((fi, rays), (co, knots)):
                require({(-i) % len(grid): a for i, a in edge(v) if a} ==
                        {j: b for j, b in edge(v[::-1]) if b})
    return rays, list(cuts.values()), embed, fi, co


def evaluate(h, z):
    a, b, c = h
    x, y = z
    return a*x*x + 2*b*x*y + c*y*y


def combine(terms):
    out = [0, 0, 0]
    for weight, form in terms:
        for i in range(3):
            out[i] += weight*form[i]
    return tuple(out)


def example(p):
    m = 4
    rays, cuts, embed, fi, co = mesh(m, [0, 1, 2, 4, 5, 6, 8], [0, 2, 4, 8])
    n, b = len(rays), len(embed)
    rng = Random(391007+p)
    table = {}
    for c, i, j in product(range((p+1)//2), range(n), range(b)):
        table[c, i, j] = tuple(rng.randint(-10**9, 10**9) for _ in range(3))
    for c, i, j in product(range((p+1)//2), range(b), range(b)):
        if i < j:
            table[c, embed[i], j] = table[c, embed[j], i]

    # Expand one complete grid in original coordinates, scaled by m^2.
    full = {}
    for c, i, j in product(range((p+1)//2), range(n), range(n)):
        u, v = co(rays[i]), co(rays[j])
        terms = [(m*a, table[c, i, k]) for k, a in v]
        terms.extend((m*a, table[c, j, k]) for k, a in u)
        terms.extend((-a*d, table[c, embed[k], l]) for k, a in u for l, d in v)
        form = combine(terms)
        full[c, i, -j % n] = form
        full[p-c, -i % n, j] = form[::-1]
    require(len(full) == (p+1)*n*n)

    def raw(c, x, y, z):
        return sum(a*d*evaluate(full[c, i, j], z) for i, a in fi(x) for j, d in fi(y))

    def sparse(c, x, y):
        def edge(v, fn, width):
            return [((-i) % width if 2*c > p else i, a) for i, a in fn(v)]
        f, g = edge(x, fi, n), edge(y, fi, n)
        u, v = edge(x, co, b), edge(y, co, b)
        t = min(c, p-c)
        terms = [(a*d, table[t, i, j]) for i, a in f for j, d in v]
        terms.extend((a*d, table[t, j, i]) for i, a in u for j, d in g)
        terms.extend((-a*d, table[t, embed[i], j]) for i, a in u for j, d in v)
        form = combine(terms)
        return form[::-1] if 2*c > p else form

    def pushed(c, x, y):
        out = []
        for k in (0, 1):
            j = (c+k) % 2
            a = sparse((c+j+p*k)//2, apply(0, x), apply(1-j, y))
            d = sparse((c-j+p*k)//2, apply(1, x), apply(j, y))
            r, s, t = combine([(1, a), (1, d)])
            out.append((4*r, -2*(r+s), r+2*s+t) if k else (r+2*s+t, -2*(s+t), 4*t))
        return combine((1, t) for t in out)

    pairs = 0
    for c in range(p+1):
        branches = [(i, j, k, v) for i, j, k in product((0, 1), repeat=3)
                    for v in range(p+1) if 2*v+i-j-p*k == c]
        require(len(branches) == 4)
        for x, y in product(cuts, repeat=2):
            # Unpack the second coordinate by J. Complement all three inputs
            # at a reflected target. Check a basis of quadratic evaluations.
            a, d = (x, y[::-1]) if 2*c < p else (x[::-1], y)
            form = sparse(min(c, p-c), a, d)
            child = pushed(min(c, p-c), a, d)
            for z in ((1, 0), (0, 1), (1, 1)):
                w = z if 2*c < p else z[::-1]
                require(raw(c, x, y, z) == m*m*evaluate(form, w))
                total = sum(raw(v, apply(i, x), apply(j, y), apply(k, z))
                            for i, j, k, v in branches)
                require(total == m*m*evaluate(child, w))
            pairs += 1
    print(p, pairs, "ordered target pairs,", pairs*12, "scalar branch evaluations")


def sizes(m, n, b, r):
    require((m, n, b, r) == (1260, 1792, 192, 4342))
    require(513*n*b < 2**31 and 16*m*m < 2**31)
    for width, scale, parent, image in ((n, 4*10**9, 1, 3), (r, 10**9, 2, 4)):
        # Three bilinear stencils. Four branches, row l1 norm at most four.
        P = 3*(parent*m)**2*scale
        Q = 4*4*3*(image*m)**2*scale
        require(max(P, Q) < 2**62 and P*260000000 + Q*10000000 < 2**85)
        require(2*(2**61+2)**2 < 2**127)
        print(width, "directions,", width*6, "stencils, entry bounds", P, Q)
        for p in (3, 15, 129, 511, 513, 1023, 1025):
            count = ((p+1)//2)*width*(width+1)//2
            require(count < 2**63)
            print(p, count, "comparisons")


def main(path):
    source = Path(path).read_text(encoding="ascii")
    def read(name):
        match = re.search(r'\b'+name+r'\b\s*(?:=\s*)?\{([\d\s,]+)\}', source)
        require(match is not None)
        return list(map(int, match.group(1).rstrip().rstrip(',').split(',')))
    m = 1260
    rays, cuts, embed, _, _ = mesh(m, read('fine_half'), read('coarse_half'))
    sizes(m, len(rays), len(embed), len(cuts))
    for p in (3, 5, 15):
        example(p)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "sparse_knots.hpp")
