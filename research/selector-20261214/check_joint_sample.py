"""Evaluate individual rows directly using arbitrary precision integers."""
from fractions import Fraction
from math import ceil, isqrt
import sys

import numpy as np

from check_grid_sample import contract, peak, quartic

S, D = 2**51, 65208
T = np.array([[3072, 6144, 3072], [2720, 0, -2720], [1200, -2400, 1200]], dtype=object)


def trunc(a, n):
    return (a+(a < 0)*(n-1))//n


def parent(mesh, n=208):
    begin = 2*n+3*n*(n+1)//2*32
    a = mesh[begin:begin+96**3].reshape(96, 96, 96)
    a = np.minimum(np.minimum(a, a.transpose(1, 2, 0)), a.transpose(2, 0, 1)).astype(object)
    b = np.zeros((32,32), dtype=object)
    b[0,0] = S
    b[1:,1:] = mesh[-31**2:].reshape(31,31).astype(object)
    for _ in range(3):
        a = trunc(b @ a.reshape(32,-1), S)
        a = trunc(T @ a.reshape(32,3,-1), 3468)
        a = a.reshape(96,96,96).transpose(1,2,0)
    return a.reshape(32,3,96,96)


def positive(a):
    # Schur elimination with exact rational pivots.
    while a.size:
        if a[0,0] <= 0:
            return False
        a = a[1:,1:] - Fraction(1,a[0,0])*(a[1:,:1] @ a[:1,1:])
    return True


def row_data(mesh, a, j):
    zh = mesh[-31**2-D*31:-31**2].reshape(D,31)[j].astype(object)
    k = S*a[0,:,:3,:3] + 3*(zh @ a[1:,:,:3,:3].reshape(31,-1)).reshape(3,3,3)
    m = np.zeros((8,8), dtype=object)
    for i in range(8):
        for l in range(8):
            p = tuple(((i >> t)&1)+((l >> t)&1) for t in range(3))
            m[i,l] = 1000*k[p]*12**p.count(1)*17**(3-p.count(1))
    step = np.eye(8, dtype=object)*17**3*S*S
    pivot = EXPECTED[j][0]
    assert positive(m-pivot*step) and not positive(m-(pivot+1)*step)
    costs = []
    v = trunc(zh, S//1024)
    # Contract before squaring, without a Gram matrix.
    for block in (a[1:,:,3:,:3], a[1:,:,3:,3:]):
        values = v @ block.reshape(31,-1)
        s = values @ values
        root = isqrt(s)
        costs.append(ceil(Fraction((root+(root**2 < s))*10000, 1024*S)))
    height = 10*pivot-3*costs[0]-costs[1]-14
    f = int(mesh[416+32*j])
    terminal = f**3*height*100//S**3
    z = mesh[416+D*32+96**3:416+D*32+96**3+D*128].reshape(D,128)[j].astype(object)
    norm = ceil(Fraction(10**6*(z @ z), S**2))
    return pivot, costs, height, terminal, norm


# Pivot, two costs, parent, terminal, squared row norm, peak and joint.
EXPECTED = {
    32240: (727, [349, 159], 6050, 623313, 787907, 501790, 851068),
    23505: (738, [445, 203], 5828, 551838, 965435, 525868, 1443064),
    54852: (765, [389, 182], 6287, 617307, 935494, 570717, 1263625),
    54872: (785, [354, 162], 6612, 644771, 947884, 568178, 1167699),
}


if __name__ == '__main__':
    mesh = np.fromfile(sys.argv[1],'<i8')
    a = parent(mesh)
    for j, row in contract(sys.argv[1],sys.argv[2],list(EXPECTED)).items():
        pivot, costs, height, terminal, norm = row_data(mesh, a, j)
        p, at, value, _ = peak(quartic(row))
        cap = ceil(Fraction((p+2)*norm**2,10**12))
        joint = ceil(Fraction(cap*10**8,height**2))
        assert (pivot, costs, height, terminal, norm, p, joint) == EXPECTED[j]
        print(j, pivot, costs, height, terminal, norm, p, at, value, joint, flush=True)
