"""An exact lower bound on the smoothing depth of one signed test."""
from collections import defaultdict
from math import lcm
import sys

from check_queue_products import J, mul, require, word
from check_signed_parent import read_candidate


def det(a,b):
    return a[0]*b[1] - a[1]*b[0]


def image(bit,x,y):
    return (y-2*x,y) if bit else (x,x-2*y)


def stencils(ticks):
    rays = [(360,t-360) if t < 720 else (1080-t,360) for t in ticks]
    n = len(rays)
    rays.append(tuple(-a for a in rays[0]))
    denom = [det(a,b) for a,b in zip(rays,rays[1:])]
    require(min(denom) > 0)
    scale = lcm(*denom)
    result = {}
    for bit in (0,1):
        for index, p in enumerate(rays[:-1]):
            v = image(bit,*p)
            for j, (a,b) in enumerate(zip(rays,rays[1:])):
                x,y = det(v,b),det(a,v)
                if x and x*y >= 0:
                    result[bit,index] = [(k,abs(t)*(scale//denom[j]))
                                         for k,t in [(j,x),((j+1)%n,y)] if t]
                    break
    require(len(result) == 2*n)
    return result, scale


def push(edges, states, digit, k):
    out = defaultdict(int)
    for (s,a,b), weight in states.items():
        for i in (0,1):
            v,j = divmod(s+1+k-digit-i,2)
            require(-1 <= v <= 1)
            for p,x in edges[i,a]:
                for q,y in edges[j,b]:
                    out[v,max(p,q),min(p,q)] += weight*x*y
    return out


def evaluate(table, gauge, states, x, y):
    # Accumulate the 12 by 12 coefficients before contracting with the word.
    aux = [0]*144
    for (s,a,b), weight in states.items():
        at = (s+1)*8256+a*(a+1)//2+b
        factor = weight*gauge[a]*gauge[b]
        for coeff, row in zip((x*x,2*x*y,y*y),table[at]):
            if coeff:
                scale = factor*coeff
                for i,t in enumerate(row.flat):
                    aux[i] += scale*int(t)
    return tuple(tuple(aux[i:i+12]) for i in range(0,144,12))


def trace(a,b):
    return sum(x*y for row,col in zip(a,zip(*b)) for x,y in zip(row,col))


def repeated(k):
    # Check through 51 repetitions. Enclose every longer product by
    # its two length-52 endpoints and the Schur remainder.
    for m in range(7,52):
        require(trace(k,word((1,)*m)) > 0)
    g = word((1,)*52)
    a = g[0][0]
    point = tuple(tuple(row[0]*x for x in g[0]) for row in g)
    lower = trace(k,point)
    sq = sum(x*x for row in k for x in row)
    # The error is below twice .144 * .052^4.
    require(lower > 0 and (lower * 1000**5)**2 >
            (a*a * 2*144 * 52**4)**2 * sq)


def witness(table, ticks, gauge):
    edges, scale = stencils(ticks)
    prefix = (0,)*7 + (1,0)
    value = [[[0]*12 for _ in range(12)] for _ in range(2)]

    def step(bits, states, x, y):
        d = len(bits)
        if d >= 6:
            h = evaluate(table,gauge,states,x,y)
            coeff = mul(mul(word(bits),h),word(prefix[d:]))
            for i,row in enumerate(coeff):
                for j,t in enumerate(row):
                    value[d-6][i][j] += t
        if d < 7:
            for k in (0,1):
                step(bits+(k,),push(edges,states,prefix[d],k),*image(k,x,y))

    step((),{(1,60,60): 1},23,6)
    for eps, cap in enumerate((248307,248290)):
        k = tuple(tuple((J[i] if eps else 1)*(10000*b-cap*scale**2*a)
                        for a,b in zip(left,right))
                  for i,(left,right) in enumerate(zip(*value)))
        repeated(k)
        print("twist",eps,"quotient above",cap,"/ 10000 at every delay >= 16")


if __name__ == "__main__":
    _, table, ticks, gauge = read_candidate(sys.argv[1])
    witness(table,ticks,gauge)
