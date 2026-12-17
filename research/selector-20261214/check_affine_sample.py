"""Check the affine polynomial controls via interpolation at 125 integer points."""
from fractions import Fraction
from itertools import product
from math import ceil, isqrt, prod
import sys

import numpy as np

from check_grid_sample import contract, quartic
from check_joint_sample import S, parent

HALF = [(1, 0), (2, 1), (1, 1), (1, 2)]
RAYS = HALF + [(-y, x) for x, y in HALF] + [(-1, 0)]
AXIS = range(5)
TRIPLES = list(product(AXIS, repeat=3))
QUAD = list(product(range(3), repeat=3))
LAMBDA = 1200000


def trunc(v, n):
    return v//n if v >= 0 else -((-v)//n)


def interpolate(values):
    """Newton interpolation through the points t=0,...,4 in the power basis."""
    coeff = [0]*5
    basis = [1]
    factorial = 1
    for k in AXIS:
        delta, rem = divmod(values[0], factorial)
        assert rem == 0
        for i, a in enumerate(basis):
            coeff[i] += delta*a
        values = [b-a for a, b in zip(values, values[1:])]
        basis = [a-k*b for a, b in zip([0]+basis, basis+[0])]
        factorial *= k+1
    return coeff


def powers(arc):
    (x, y), (a, b) = RAYS[arc:arc+2]
    return [([(x+t*a)**(4-j)*(y+t*b)**j for j in AXIS],
             [(x+t*a)**(2-j)*(y+t*b)**j for j in range(3)],
             (x+t*a)**2+(y+t*b)**2) for t in AXIS]


def controls(c, k24, u, loss, cell):
    # Evaluate homogeneous triquadratic and triquartic terms separately,
    # then recover local coefficients of their difference by interpolation.
    p = list(map(powers, cell))
    den = [interpolate([n*n for _, _, n in row]) for row in p]
    assert all(min(row) > 0 for row in den)
    a = {}
    first = {t: trunc(v*u*u, 10**12) for t, v in zip(TRIPLES, c)}
    second = {t: trunc(LAMBDA*v*24**t.count(1), 2**24*17**t.count(1))
              for t, v in zip(QUAD, k24)}
    for t in TRIPLES:
        (x, X, r), (y, Y, s), (z, Z, w) = [row[i] for row, i in zip(p, t)]
        a[t] = sum(v*x[i]*y[j]*z[k] for (i, j, k), v in first.items())
        a[t] -= r*s*w*sum(v*X[i]*Y[j]*Z[k] for (i, j, k), v in second.items())
    for _ in range(3):
        b = {}
        for i, j in product(AXIS, repeat=2):
            col = interpolate([a[i, j, k] for k in AXIS])
            for k, value in enumerate(col):
                b[k, i, j] = value
        a = b
    return {t: Fraction(a[t], prod(col[i] for col, i in zip(den, t)))
            + Fraction(LAMBDA*loss, 10000) for t in TRIPLES}


def local(mesh, a, index, n=208):
    states = 3*n*(n+1)//2
    zh = mesh[-31**2-states*31:-31**2].reshape(states, 31)[index].astype(object)
    k = S*a[0, :, :3, :3] + 3*(zh @ a[1:, :, :3, :3].reshape(31, -1)).reshape(3, 3, 3)
    k24 = [trunc(v, 2**78) for v in k.flat]
    offset = 2*n+states*32+96**3
    z = mesh[offset:offset+states*128].reshape(states, 128)[index].astype(object)
    u = ceil(Fraction(10**6*(z @ z), S**2))
    v = np.array([trunc(x, S//1024) for x in zh], dtype=object)
    costs = []
    for block in (a[1:, :, 3:, :3], a[1:, :, 3:, 3:]):
        vals = v @ block.reshape(31, -1)
        sq = vals @ vals
        root = isqrt(sq)
        costs.append(max(1, ceil(Fraction((root+(root**2 < sq))*10000, 1024*S))))
    return k24, u, 14+3*costs[0]+costs[1]


# The three rotations giving the largest unsubdivided cyclic sum.
# Each record lists the maximizing state and the signed control before
# the ceiling. The global finite check handles the other states.
EXPECTED = {
    (6, 7, 25): (9044, Fraction(-3385966321, 8064)),
    (7, 25, 6): (23505, Fraction(-1914444793, 4032)),
    (25, 6, 7): (9044, Fraction(-13929187541, 32256)),
}


def check(mesh_path, residual_path, records=EXPECTED, raw=-1326530, n=208):
    mesh = np.fromfile(mesh_path, '<i8')
    a = parent(mesh, n)
    states = sorted({j for j, _ in records.values()})
    total = 0
    for index, row in contract(mesh_path, residual_path, states, n).items():
        k24, u, loss = local(mesh, a, index, n)
        q = quartic(row)
        c = [trunc(q[t], 2**90) for t in TRIPLES]
        for indices, (j, expected) in records.items():
            if j != index:
                continue
            cell, t = zip(*(divmod(i, 4) for i in indices))
            values = controls(c, k24, u, loss, cell)
            assert values[t] == expected
            total += ceil(values[t])
            print(index, indices, values[t], ceil(values[t]), flush=True)
    assert total == raw


if __name__ == '__main__':
    check(sys.argv[1], sys.argv[2])
