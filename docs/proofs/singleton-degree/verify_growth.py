"""Exact small checks for growth.md, using only the Python standard library."""
from itertools import combinations, combinations_with_replacement, product
from math import comb
from verify_quantitative import Field, addbit


def budgets():
    count = 0
    for D in range(2, 257):
        K = 10*(D+1)**3
        assert K >= 2*(D+1)+(D+1)**2*D
        for d in range(2, D+1):
            low = 2*(D+1)+(D+1)**2*d
            for s in range(2, d+1):
                count += 1
                batches = s*(d-s+1)
                assert low > D-d+batches
                assert low-batches >= low-(D+1)**2
                assert D-d+1 <= D-(d-s)
        P = 10**9*K**8
        Q = P**2
        assert Q > 2*(512+P)*Q.bit_length()
        assert sum((8*K*K)**i for i in range(2, 5)) < 10**6*K**8
        R = 4*(2**20)*D**3*2**(32*D)
        G = 4*R+1
        S = (D-1)*G+R
        L = 1+S*(1+4*comb(D, 2))
        for p in (P+1, P+63, Q-1, Q):
            r, h = p//64, p//10
            assert h >= 10**6*K**8 and 2*r <= h
            assert 3*D+5*(h+2*D) < p
            assert 128*r >= p
            for t in (1, 3, 2**D):
                w = t*(1+R)*Q**2
                assert w >= L and w > 4*D*(G+2*R+2)
                assert D*(p + 2*D*(2*w).bit_length() + D*(2*D*p).bit_length()) < w
                assert w >= 4*t+12
        if D in (2, 4, 16, 256):
            print("cap", D, "edge size", K, "degree ratio bound bits",
                  (258*(1+R)*Q**514).bit_length())
    print("batch budgets", count)


def graph_columns(length):
    # Three internally disjoint paths between two vertices.
    endpoints = []
    for path in range(3):
        vertices = [0] + [2+path*(length-1)+i for i in range(length-1)] + [1]
        endpoints.extend(zip(vertices, vertices[1:]))
    return [(1 << i) ^ (1 << j) for i, j in endpoints]


def kernel(cols):
    basis = {}
    rows = []
    for i, c in enumerate(cols):
        v = 1 << i
        while c:
            j = c.bit_length()
            if j not in basis:
                basis[j] = c, v
                break
            p, z = basis[j]
            c ^= p
            v ^= z
        else:
            rows.append(v)
    for mask in rows:
        x = 0
        for i, c in enumerate(cols):
            if mask >> i & 1:
                x ^= c
        assert x == 0
    return rows


def cartan(cols, labels, degree):
    rows = kernel(cols)
    cuts = [(j, row) for j in range(labels) for row in rows]
    ranks, dims = [0], []
    for v in range(degree+1):
        states = {}
        for sites in combinations(range(len(cols)), degree-v):
            for colors in product(range(labels), repeat=degree-v):
                face = tuple(zip(sites, colors))
                for idx in combinations_with_replacement(range(len(cuts)), v):
                    states[face, idx] = len(states)
        dims.append(len(states))
        if v:
            image = {}
            for face, idx in states:
                mask = sum(1 << i for i, _ in face)
                out = 0
                for j in set(idx):
                    new = list(idx)
                    new.remove(j)
                    color, row = cuts[j]
                    available = row & ~mask
                    while available:
                        bit = available & -available
                        dst = tuple(sorted(face+((bit.bit_length()-1, color),)))
                        out ^= 1 << prev[dst, tuple(new)]
                        available ^= bit
                addbit(image, out)
            ranks.append(len(image))
        prev = states
    ranks.append(0)
    hom = [m-ranks[i]-ranks[i+1] for i, m in enumerate(dims)]
    print("sites", len(cols), "kernel", len(rows), "labels", labels,
          "degree", degree, "terms", dims, "ranks", ranks[1:-1], "homology", hom)
    return hom


def rotations(w, p):
    field = Field(w*p)
    beta = 3
    G = [field.frob(beta, j) for j in range(w*p)]
    assert len(set(G)) == w*p
    checks = shifted = 0
    for d in range(1, min(w, 5)+1):
        for subset in combinations(range(w), d):
            a = max(subset, key=lambda x: min((x-y) % w or w for y in subset))
            for b in subset:
                r = (b-a) % w
                assert d*r <= w*(d-1)
                shift = int(a+r >= w)
                shifted += shift
                for j in range(p):
                    x = field.frob(G[a], ((j-shift) % p)*w)
                    assert field.frob(x, r) == G[b+w*j]
                    checks += 1
    assert shifted
    print("rotation field", field.n, "modulus", field.p,
          "entries", checks, "wrapped offsets", shifted)


def neighborhoods():
    # Incidence geometry from a graph of girth six (the Heawood graph).
    # Hyperedges are incident edge sets at each graph vertex.
    pairs = [(i, 7+(i+d)%7) for i in range(7) for d in (0, 1, 3)]
    edges = [{i for i, pair in enumerate(pairs) if x in pair} for x in range(14)]
    count = 0
    for e in edges:
        N = [set().union(*(f for f in edges if f != e and a in f)) | {a}
             for a in e]
        assert all(not x & y for x, y in combinations(N, 2))
        for f in edges:
            if f == e:
                continue
            assert sum(bool(f & n) for n in N) <= 1
            assert all(f <= n or len(f & n) <= 1 for n in N)
            count += 1
    print("ordered neighborhood comparisons", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    budgets()
    neighborhoods()
    rotations(5, 7)
    rotations(7, 5)
    for degree in (1, 2, 3):
        assert not any(cartan(graph_columns(3), 3, degree)[1:])
    assert any(cartan(graph_columns(2), 3, 3)[1:])
