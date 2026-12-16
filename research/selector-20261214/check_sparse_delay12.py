"""Check all full carries at delays 9 and 12 with one mesh pair per carry."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
from random import Random
import re

from check_center_states import transitions
from check_sparse_audit import apply, combine, evaluate, mesh, require


def sample(p, m, grids):
    rays, cuts, embed, fi, co = grids
    n, b = len(rays), len(embed)
    inverse = {i: j for j, i in enumerate(embed)}
    h = (p+1)//2
    require(h*n*b < 2**31)
    require(h*len(cuts)*(len(cuts)+1)//2 < 2**63)
    vectors = ((1, 0), (0, 1), (1, 1))
    rng = Random(p)

    @lru_cache(8192)
    def table(c, i, j):
        require(0 <= c < h and 0 <= i < n and 0 <= j < b)
        if i in inverse and inverse[i] > j:
            i, j = embed[j], inverse[i]
        # Generate entries on demand, with exact symmetry on the overlap.
        return tuple(Random(((c*n+i)*b+j)*3+t).randint(-10**9, 10**9) for t in range(3))

    @lru_cache(8192)
    def full(c, i, j):
        # Unfold F at fine knots of the original (X,Y) coordinates.
        if c >= h:
            return full(p-c, -i % n, -j % n)[::-1]
        j = -j % n
        u, v = co(rays[i]), co(rays[j])
        terms = [(m*a, table(c, i, k)) for k, a in v]
        terms.extend((m*a, table(c, j, k)) for k, a in u)
        terms.extend((-a*d, table(c, embed[k], l)) for k, a in u for l, d in v)
        return combine(terms)

    def raw(c, x, y):
        return combine((a*d, full(c, i, j)) for i, a in fi(x) if a for j, d in fi(y) if d)

    def sparse(c, x, y):
        def edge(v, fn, width):
            return [((-i) % width if c >= h else i, a) for i, a in fn(v)]
        f, g = edge(x, fi, n), edge(y, fi, n)
        u, v = edge(x, co, b), edge(y, co, b)
        t = min(c, p-c)
        terms = [(a*d, table(t, i, j)) for i, a in f for j, d in v]
        terms.extend((a*d, table(t, j, i)) for i, a in u for j, d in g)
        terms.extend((-a*d, table(t, embed[i], j)) for i, a in u for j, d in v)
        form = combine(terms)
        return form[::-1] if c >= h else form

    count = 0
    for target in range(p+1):
        x, y = rng.choice(cuts), rng.choice(cuts)
        reflect = target >= h
        a, d = (x[::-1], y) if reflect else (x, y[::-1])
        t = min(target, p-target)
        direct = raw(target, x, y)
        parent = sparse(t, a, d)
        require(direct == tuple(m*m*q for q in (parent[::-1] if reflect else parent)))
        # Unfold by the defining carry equation. Compare each branch individually.
        for i, j, k in product((0, 1), repeat=3):
            v, rem = divmod(target-i+j+p*k, 2)
            if rem:
                continue
            require(0 <= v <= p)
            direct = raw(v, apply(i, x), apply(j, y))
            digit = int(reflect) ^ k
            parity = (t+digit) % 2
            if i ^ reflect:
                folded = sparse((t-parity+p*digit)//2, apply(1, a), apply(parity, d))
            else:
                folded = sparse((t+parity+p*digit)//2, apply(0, a), apply(1-parity, d))
            r, s, u = folded
            pushed = (4*r, -2*(r+s), r+2*s+u) if digit else (r+2*s+u, -2*(s+u), 4*u)
            for z in vectors:
                require(evaluate(direct, apply(k, z)) ==
                        m*m*evaluate(pushed, z[::-1] if reflect else z))
            count += 1
    require(count == transitions(p))
    print(p, count, "unfolded branches,", 3*count, "scalar checks")
    return count


def schedule(p):
    """Compare the last recorded read of each row with the raw carry equations."""
    h = (p+1)//2
    readers = [set() for _ in range(h)]
    last = [-1]*h
    for c in range(h):
        for i, j, k in product((0, 1), repeat=3):
            v, rem = divmod(c-i+j+p*k, 2)
            if not rem:
                readers[min(v, p-v)].add(c)
        for k, sign in product((0, 1), (-1, 1)):
            v = (c+sign*((c+k) % 2)+p*k)//2
            last[min(v, p-v)] = c
    require(last == [max(row) for row in readers])
    for width in (1, 16, 32):
        extra = max(min(h, start+width)-sum(end < start for end in last)
                    for start in range(0, h, width))
        require(extra <= width+1)


def check():
    source = Path(__file__).with_name("delay12.hpp").read_text(encoding="ascii")
    def read(name):
        z = re.search(r'\b'+name+r'\b\s*(?:=\s*)?\{([\d\s,]+)\}', source)
        require(z is not None)
        return list(map(int, z.group(1).rstrip().rstrip(',').split(',')))
    m = 1260
    grids = mesh(m, read("fine_half"), read("coarse_half"))
    n, r, b = (len(g) for g in grids[:3])
    require((n, r, b) == (1408, 3520, 136))
    print("fine, cuts, coarse", n, r, b)
    for p in (3, 15, 511, 513, 4095, 4097):
        schedule(p)
    require(2049*n*b == 392358912 < 2**31)
    require(2049*r*(r+1)//2 == 12697571040)
    require(2048*n*(n+1)//2 == 2031484928)
    require(248152434 < 248152478 and 248152561-248152478 == 83)
    require(248152561*10**7 > 248152478*(10**7+3))
    require(8*n*(n+1)//2 == 7935488)
    require(2*r*(r+1)//2 == 12393920 and 8*r*(r+1)//2 == 49575680)
    require(((2049+33)*24+2049*12)*n*b*10 < 133*2**30)
    require(248152561-248152434 == 127)
    require(248152561*10**7 > 248152434*(10**7+5))
    require(248152219 > 248152070)
    width = 9208
    factor = 165*F("6.655")**6
    require(width % 8 == 0 and width-5 == 9203)
    require(F(248152219, 248059000)**(12*width) > 27*192*factor**2)
    for length, scale, x, y in ((n, 4*10**9, 1, 3), (r, 10**9, 2, 4)):
        parent = 3*(x*m)**2*scale
        child = 3*4*4*(y*m)**2*scale
        require(max(parent, child) < 2**62)
        require(260000000*parent+10000000*child < 2**85)
        require(2*(2**61+2)**2 < 2**127)
        print(6*length, "projections, upper limits", parent, child)
    require(sum(sample(p, m, grids) for p in (511, 513, 4095, 4097)) == 36880)


if __name__ == "__main__":
    check()
