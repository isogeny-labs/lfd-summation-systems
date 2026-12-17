"""Exact preprocessing for check_signed_difference.cpp."""
import sys
import numpy as np
from check_queue_products import F, J, require
from check_queue_witness import stencils
from check_signed_parent import read_candidate


def pair(i,j):
    return max(i,j)*(max(i,j)+1)//2+min(i,j)


def prepare(source,dest,n=128):
    pairs = n*(n+1)//2
    shapes, h, ticks, gauge = read_candidate(source, n)
    require(all(ticks[i]+ticks[-i]==1440 and gauge[i]==gauge[-i] for i in range(1,n)))
    require(5*10**11 <= min(gauge) and max(gauge) <= 10**12)
    for a,cap in zip(shapes,(5_000_000,6_500_000)):
        require(np.array_equal(a, a.T) and abs(a).sum(axis=0).max() <= cap)
    require(h.min() >= -4*10**12 and h.max() <= 4*10**12)
    edges,den = stencils(ticks)
    rays = [(i,j) for i in range(n) for j in range(i+1)]
    mirror = [(1-s)*pairs+pair((-i)%n,(-j)%n)
              for s in (-1,0,1) for i,j in rays]
    sym = h + h[mirror][:,::-1]*np.outer(J,J)
    weights = np.zeros((pairs,2,2,4,2),dtype="<i8")
    for r,(a,b) in enumerate(rays):
        for i in (0,1):
            for j in (0,1):
                p = 0
                for x,u in edges[i,a]:
                    for y,v in edges[j,b]:
                        num = u*v*gauge[x]*gauge[y]
                        div = 25*den*den*gauge[a]*gauge[b]
                        weights[r,i,j,p] = pair(x,y), (num<<58)//div
                        p += 1
        for parity in (0,1):
            total = sum(int(w) for i in (0,1) for w in weights[r,i,i^parity,:,1])
            require(1000*total < 218*(1<<58))
    with open(dest,"wb") as stream:
        for data in (F, J, shapes, weights, sym):
            np.asarray(data,dtype="<i8").tofile(stream)


if __name__ == "__main__":
    if len(sys.argv) != 3 and sys.argv[3:] != ["--retuned208"]:
        raise SystemExit("usage: prepare_signed_difference.py CANDIDATE OUTPUT [--retuned208]")
    prepare(sys.argv[1], sys.argv[2], 208 if sys.argv[3:] else 128)
