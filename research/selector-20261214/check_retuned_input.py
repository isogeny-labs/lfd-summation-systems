"""Check the 208-ray symmetrization and stencil floors without using stencils()."""
from bisect import bisect_right
from itertools import product
import sys

import numpy as np

from check_queue_products import F, J, require

N = 208
P = N*(N+1)//2
S = 2**58


def edge(ticks, t, digit):
    x, y = (360, t-360) if t < 720 else (1080-t, 360)
    x, y = (y-2*x, y) if digit else (x, x-2*y)
    radius = max(abs(x), abs(y))
    # Project to the square and interpolate linearly in the mesh tick.
    if abs(x) >= abs(y):
        num = 360*(radius + (y if x > 0 else -y))
    else:
        num = 1080*radius - 360*(x if y > 0 else -x)
    require(0 <= num < 1440*radius)
    i = bisect_right(ticks, num//radius)-1
    a, b = ticks[i], ticks[i+1]
    require(a < b and (b <= 720 or a >= 720))
    den = 360*(b-a)
    pieces = [(i, b*radius-num, den), ((i+1)%N, num-a*radius, den)]
    return [item for item in pieces if item[1]]


def pair(i, j):
    lo, hi = sorted((i, j))
    return hi*(hi+1)//2+lo


def audit(source, prepared):
    h = np.memmap(source, dtype='<i8', mode='r')
    g = np.memmap(prepared, dtype='<i8', mode='r')
    require(h.size == 242+P*3*432+2*N)
    require(g.size == 2*144+12+242+P*32+P*3*432)
    require(np.array_equal(g[:288].reshape(2,12,12), F))
    require(np.array_equal(g[288:300], J))
    require(np.array_equal(g[300:542], h[:242]))
    ticks, gauge = h[-2*N:-N].tolist(), h[-N:].tolist()
    require(ticks == sorted(set(ticks)) and ticks[0] == 0 and ticks[-1] < 1440)
    require({360, 720, 1080}.issubset(ticks))
    require(all(ticks[i]+ticks[-i] == 1440 and gauge[i] == gauge[-i] for i in range(1, N)))
    require(5*10**11 <= min(gauge) and max(gauge) <= 10**12)

    edges = {(a, i):edge(ticks+[1440], t, i) for a,t in enumerate(ticks) for i in (0,1)}
    packed = g[542:542+32*P].reshape(P,2,2,4,2)
    mirror = []
    used = 0
    for a in range(N):
        for b in range(a+1):
            r = pair(a,b)
            mirror.append(pair((-a)%N, (-b)%N))
            for i,j in product((0,1), repeat=2):
                row = packed[r,i,j].tolist()
                for t, ((u,x,d), (v,y,e)) in enumerate(product(edges[a,i], edges[b,j])):
                    to, value = row[t]
                    num = S*x*y*gauge[u]*gauge[v]
                    den = 25*d*e*gauge[a]*gauge[b]
                    require(to == pair(u,v) and value*den <= num < (value+1)*den)
                    used += 1
                require(all(z == [0,0] for z in row[t+1:]))
    print(2*N, "square projections,", used, "weights,", P*16-used, "padding slots")

    src = h[242:-2*N].reshape(3,P,3,12,12)
    dst = g[542+32*P:].reshape(src.shape)
    signs = np.outer(J,J)
    require(src.min() >= -4*10**12 and src.max() <= 4*10**12)
    require(dst.min() >= -8*10**12 and dst.max() <= 8*10**12)
    for s in range(3):
        for start in range(0,P,128):
            stop = min(P,start+128)
            reflected = src[2-s,mirror[start:stop],::-1,:,:]
            require(np.array_equal(dst[s,start:stop]-src[s,start:stop], reflected*signs))
    print(src.size, "symmetrized coefficients")


if __name__ == '__main__':
    audit(*sys.argv[1:])
