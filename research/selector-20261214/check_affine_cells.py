"""Check the continuous cyclic upper envelope with exact homogeneous splits."""
from itertools import product
from math import ceil, comb, prod
import sys

import numpy as np

from check_affine_sample import AXIS, EXPECTED, HALF, TRIPLES, interpolate, powers

CAP = -1358118
ARCS = 2*len(HALF)
N = 4*ARCS
CORNERS = list(product((0, 4), repeat=3))


def split(node, axis, midpoint=False):
    # (s*u+v,v) and (u,u+s*v) cover the same cone for s=1 or 2.
    # At s=2 the coefficient sum in each substituted pair is 2(u+v).
    s = 2 if midpoint else 1
    a = np.moveaxis(node, axis, 0)
    left, right = np.zeros_like(a), np.zeros_like(a)
    for i in AXIS:
        for j in range(5-i):
            left[i+j] += comb(4-i, j)*s**(4-i-j)*a[i]
            right[i] += comb(i+j, j)*s**i*a[i+j]
    return np.moveaxis(left, 0, axis), np.moveaxis(right, 0, axis)


def verify(path, cap_limit=CAP, expected=EXPECTED, raw=-1326530, midpoint=False, states=65208):
    with open(path, encoding='ascii') as stream:
        pairs = [tuple(map(int, line.split())) for line in stream]
    assert len(pairs) == N**3 and all(0 <= i < states for _, i in pairs)
    cap = np.array([v for v, _ in pairs], dtype=object).reshape((N,)*3)
    for (i, j, k), (row, value) in expected.items():
        assert pairs[(i*N+j)*N+k] == (ceil(value), row)
    cyclic = cap + cap.transpose(1, 2, 0) + cap.transpose(2, 0, 1)
    assert cyclic.max() == raw
    den = [interpolate([h*h for _, _, h in powers(r)]) for r in range(ARCS)]
    assert all(min(row) > 0 for row in den)
    visits = roots = deepest = 0
    witness = False

    def certify(node, depth):
        nonlocal visits, deepest, witness
        visits += 1
        deepest = max(deepest, depth)
        # node holds the shifted numerator cap_limit*D-P and denominator D.
        # At corners exactly one monomial survives. A ratio below one
        # witnesses failure of cap_limit-1 for this upper envelope.
        for t in CORNERS:
            v, d = node[t]
            assert 0 <= v and d > 0
            witness |= v < d
        v, d = node.transpose(3, 0, 1, 2)
        if v.min() >= 0:
            # Continue only if the sharper threshold might fail here
            # and we still need a witness to that failure.
            if witness or (v-d).min() >= 0:
                return
        assert depth < 64
        for child in split(node, depth % 3, midpoint):
            certify(child, depth+1)

    for cell in product(range(ARCS), repeat=3):
        if cell > cell[1:]+cell[:1] or cell > cell[2:]+cell[:2]:
            continue
        roots += 1
        node = np.empty((5, 5, 5, 2), dtype=object)
        for t in TRIPLES:
            d = prod(den[r][j] for r, j in zip(cell, t))
            p = tuple((4*r+j) % N for r, j in zip(cell, t))
            node[t] = ((cap_limit-cyclic[p])*d, d)
        certify(node, 0)
    assert roots == 176 and witness
    print(roots, 'cyclic cells,', visits, 'nodes, depth', deepest,
          'envelope maximum rounded up', cap_limit)


if __name__ == '__main__':
    verify(sys.argv[1])
