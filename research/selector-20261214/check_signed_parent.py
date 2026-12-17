"""Exact ellipsoid and local positivity checks for the signed queue."""
from fractions import Fraction
from itertools import product
from math import isqrt, lcm
import sys

import numpy as np

from check_queue_products import J, S, require, word

H_SCALE = 10**12
MICRO = 10**6
ROWS = 3 * 128 * 129 // 2


def read_candidate(path, n=128):
    require(n in (128, 208))
    rows = 3*n*(n+1)//2
    with open(path, "rb") as stream:
        shapes = np.fromfile(stream, "<i8", 242).reshape(2, 11, 11).astype(object)
        table = np.fromfile(stream, "<i8", rows*432).reshape(rows, 3, 12, 12)
        ticks = np.fromfile(stream, '<i8', n).tolist()
        gauge = np.fromfile(stream, '<i8', n).tolist()
        require(not stream.read(1))
    require(len(ticks) == len(gauge) == n and min(gauge) > 0)
    require(ticks == sorted(set(ticks)) and ticks[0] == 0 and ticks[-1] < 1440)
    require(360 in ticks and 1080 in ticks)
    return shapes, table, ticks, gauge


def inverse(m):
    n = len(m)
    rows = [[Fraction(t) for t in r] + [Fraction(i == j) for j in range(n)]
            for i, r in enumerate(m)]
    for i in range(n):
        pivot = rows[i][i]
        require(pivot != 0)
        rows[i] = [t / pivot for t in rows[i]]
        for j in range(n):
            if j != i:
                q = rows[j][i]
                rows[j] = [a-q*b for a,b in zip(rows[j],rows[i])]
    block = [r[n:] for r in rows]
    den = lcm(*(x.denominator for r in block for x in r))
    num = np.array([[int(x*den) for x in r] for r in block], dtype=object)
    require(np.array_equal(num @ m, den*np.eye(n,dtype=object)))
    return num, den


def upper(a, den):
    return 1 + isqrt(MICRO**2 * sum(t*t for t in a.flat)) // den


def invariant(shape, transpose):
    signs = np.array(J[1:],dtype=object)
    require(np.array_equal(shape, shape.T))
    require(np.array_equal(shape, signs[:,None]*shape*signs[None,:]))
    inv, den = inverse(shape)
    count = peak = 0
    for depth in range(12):
        for bits in product((0,1),repeat=depth):
            g = np.array(word(bits),dtype=object)
            if transpose:
                g = g.T
            a = g[0,0]
            require(a > 0)
            r, l = g[1:,0], g[0,1:]
            radius = upper((inv @ r)*S, den*a)
            require(radius < MICRO)
            if depth == 11:
                e = a*g[1:,1:] - r[:,None]*l[None,:]
                loss = upper(l @ shape, a*S)
                z = upper(inv @ e @ shape, a*a*den)
                require(loss < MICRO)
                value = radius + 1 + MICRO*z//(MICRO-loss)
                require(value < MICRO)
                peak = max(peak,value)
            count += 1
    require(count == 4095)
    print(count, "products, block image bound in millionths", peak)


def norms(g, scale):
    sq = (g*g).sum(axis=(2,3))
    return np.array([1 + isqrt(MICRO**2 * (a+2*b+c))//scale
                     for a,b,c in sq], dtype=object)


def parents(shapes, table, rows=ROWS):
    a,b = shapes
    metric = np.array([[256,512,256],[160,0,-160],[100,-200,100]], dtype=object)
    den = 289*H_SCALE
    count = 0
    for j in range(0,len(table),128):
        h = table[j:j+128].astype(object)
        t = (metric @ h.reshape(-1,3,144)).reshape(h.shape)
        k = t[:,:,1:,1:]
        kb = b @ k
        error = (norms(b @ t[:,:,1:,:1], den*S) +
                 norms(t[:,:,:1,1:] @ a, den*S) +
                 norms(kb @ a, den*S*S) +
                 (24*norms(k, den)+999)//1000)
        for (x,y,z), delta in zip(t[:,:,0,0], error):
            for sign, cap in [(1, 50000), (-1, 2000000)]:
                shift = (sign*cap+delta)*den
                p = sign*x*MICRO-shift
                q = sign*z*MICRO-shift
                require(p > 0 and p*q > (y*MICRO)**2)
            count += 1
    require(count == rows)
    print(count, "two-sided parent bounds")


if __name__ == "__main__":
    if len(sys.argv) != 2 and sys.argv[2:] != ["--retuned208"]:
        raise SystemExit("usage: check_signed_parent.py CANDIDATE [--retuned208]")
    n = 208 if sys.argv[2:] else 128
    shapes, table, _, _ = read_candidate(sys.argv[1], n)
    for index, shape in enumerate(shapes):
        invariant(shape, index == 1)
    parents(shapes, table, 3*n*(n+1)//2)
