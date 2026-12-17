"""Unfold the one-change comparisons, independently of the fitted table."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import isqrt
from random import Random
from sys import argv

LIN = (0,105,180,236,294,324,360,390,432,454,480,509,540,573,623,660,720)
QUAD = (0,120,180,240,288,324,360,390,412,450,480,514,540,576,617,660,720)
M, Q, SCALE = 32, 1 << 25, 10**7
W = (SCALE, 9930000)
BITS = (0, 1)


def check(condition):
    if not condition:
        raise ArithmeticError("fold comparison")


def transitions(c,p):
    n = 1 << c
    top = n+p
    # Both guesses are free. g occurs only as g xor k, not in the child.
    count = 0
    for u in range(top+1):
        for i,j,k in product(BITS,repeat=3):
            v, rem = divmod(u-i+j+p*k, 2)
            if rem:
                continue
            check(j == (u+i+k)%2 and (u+1-j+k)%2 == 1-i)
            check(u-(1-j)+(1-i)+p*k == 2*v)
            # a=0 and its complement a=1 before folding the child.
            t = top-u
            w = (t-(1-i)+(1-j)+p*(1-k)+n)//2
            check((1-j) == (t+1-i+1-k)%2 and v+w == top)
            check(0 <= v <= top and 0 <= w <= top)
            for b in BITS:
                child = top-v if b else v
                check(child == (w if b else top-w))
                check(W[b] == W[1^(1-b)])
                for g in BITS:
                    check(W[g^k] == W[(1-g)^(1-k)])
            count += 8  # two parent orientations, two b, two g
    check(count == 32*(top+1))
    return count


def actual(c,p):
    # Include the shortest allowed register, C=D+1, where b is the top bit.
    n = 1 << c
    count = 0
    for C in (c+2,c+5):
        R = 1 << C
        for w,s,z,a,b,y in product((-5,3),(0,p+1),(0,n-1),BITS,BITS,(-4,1)):
            t = z+n*a+2*n*b
            if C > c+2:
                t += R//2
            u = s+z
            T = s+t+R*y
            g = (t>>(C-1))^(y&1)
            for i,k in product(BITS,repeat=2):
                j = (T+i+k)%2
                v = (s+t%2-i+j+p*k)//2
                Y, new = divmod(y+w*k,2)
                r = t//2 + new*(R//2)
                check(2*(v+r+R*Y) == T-i+j+(p+R*w)*k)
                check(0 <= v <= p+1 and (r//n)%2 == b)
                check(v+r%n == (u-i+j+p*k)//2+a*(n//2))
                def changes(x):
                    return sum(((x>>h)^(x>>(h-1)))&1 for h in range(c+1,C))
                check(changes(r)-changes(t) == (g^k)-(a^b))
                count += 1
    return count


def rays(ticks):
    out = []
    for t in ticks + tuple(1440-j for j in ticks[-2:0:-1]):
        x,y = (360,t-360) if t<720 else (1080-t,360)
        length = isqrt(10000*(x*x+y*y)-8769*x*y)
        out.append((F(x,length),F(y,length)))
    check(len(out)==M)
    for i,(x,y) in enumerate(out):
        check(out[-i] in ((y,x),(-y,-x)))
    return out


GRIDS = (rays(LIN),rays(QUAD))


def ceil(x):
    return -(-x//1)


@lru_cache(None)
def stencil(slot, bit, index, rounded):
    grid = GRIDS[slot]
    x,y = grid[index]
    X,Y = (y-2*x,y) if bit else (x,x-2*y)
    # Solve on both signs of every cone using normalized rational coordinates.
    for j,(r,s) in enumerate(grid):
        t,u = grid[j+1] if j+1<M else tuple(-a for a in grid[0])
        det = r*u-s*t
        a,b = (X*u-Y*t)/det,(r*Y-s*X)/det
        check(det>0)
        if a and a*b>=0:
            a,b = abs(a),abs(b)
            if rounded:
                a,b = ceil(Q*a),ceil(Q*b)
                if slot:
                    z = a+b
                    a,b = (a*z+Q-1)//Q,(b*z+Q-1)//Q
            elif slot:
                z = a+b
                a,b = a*z,b*z
            return ((j,a),((j+1)%M,b))
    raise ArithmeticError("missing cone")


def bounds():
    sums = []
    for slot in BITS:
        peak = 0
        for bit,x in product(BITS,range(M)):
            row = stencil(slot,bit,x,True)
            peak = max(peak,sum(w for _,w in row))
            v = {i:w for i,w in stencil(slot,bit,x,False) if w}
            check(all(a*Q<=w for (j,w),(_,a) in zip(row,stencil(slot,bit,x,False))))
            check(v == {-i%M:w for i,w in stencil(slot,1-bit,-x%M,False) if w})
        sums.append(peak)
    x = SCALE
    for m in (sums[1],sums[0],sums[0]):
        a = x*m+Q-1
        x = a//Q
        check(a<2**64 and x<2**32)
    check(2*x < 2**32)
    a = 2*x*sum(W)+min(W)-1
    z = a//min(W)
    check(a<2**64 and z<2**32 and 10**6*z<2**64)
    print('stencil sums',sums,'single branch',x,'final',z)


def at(t,x,y,z):
    if x<y:
        x,y = y,x
    return ((t*528+x*(x+1)//2+y)*32+z)


def table(t,x,y,z):
    return 1 + (at(t,x,y,z)*1000033+4321)%SCALE


def physical(p,n,a,u,x,y,z):
    # x,y,z are raw column indices before replacing Y by JY.
    if a:
        u = n+p-u
        x,y,z = -x,-y,-z
    return u,max(x%M,-y%M),min(x%M,-y%M),z%M


def unfolded(p,n,a,u,x,y,z):
    best = 0
    for b in BITS:
        sums = [F(0),F(0)]
        for i,j,k in product(BITS,repeat=3):
            t,rem = divmod(u+a*n-i+j+p*k,2)
            if rem:
                continue
            for (r,l),(s,m),(v,h) in product(stencil(0,i,x,False),stencil(0,j,y,False),
                                              stencil(1,k,z,False)):
                sums[k] += l*m*h*table(*physical(p,n,b,t,r,s,v))
        for g in BITS:
            best = max(best,(W[g]*sums[0]+W[g^1]*sums[1])/W[a^b])
    return best


def packed(p,n,u,x,y,z):
    def edge(bit,idx,b,square=0):
        return [(M-j if b and j else j,w) for j,w in stencil(square,bit,idx,True)]
    def blend(e,g):
        return (sum(w*g(idx) for idx,w in e)+Q-1)//Q
    choices = []
    for b in BITS:
        sums = [0,0]
        for i,k in product(BITS,repeat=2):
            j = (u+i+k)%2
            t = (u-i+j+p*k)//2
            if b:
                t = n+p-t
            sums[k] += blend(edge(i,x,b),lambda l: blend(edge(1-j,y,b),
                     lambda r: blend(edge(k,z,b,1),lambda w: table(t,l,r,w))))
        choices.append((W[0]*max(sums)+W[1]*min(sums)+W[b]-1)//W[b])
    return max(choices)


def samples(c,p,rng,reference):
    n = 1 << c
    count = 0
    for u in (0,1,n-1,n,p,n+p-1,n+p):
        for _ in range(3):
            x,y = sorted((rng.randrange(M),rng.randrange(M)),reverse=True)
            z = rng.randrange(M)
            upper = packed(p,n,u,x,y,z)
            if reference:
                check(upper==reference[at(u,x,y,z)])
            for a,swap in product(BITS,repeat=2):
                r,s = (y,x) if swap else (x,y)
                args = (a,n+p-u if a else u,(-r if a else r)%M,
                        (s if a else -s)%M,(-z if a else z)%M)
                check(physical(p,n,*args)==(u,x,y,z))
                value = unfolded(p,n,*args)
                if a==swap==0:
                    exact = value
                check(value==exact and value<=upper)
                count += 1
    return count


if __name__ == '__main__':
    bounds()
    rng = Random(681)
    counts = [0,0,0]
    for c in range(1,16):
        for sign in (-1,1):
            p = (1<<c)+sign
            counts[0] += transitions(c,p)
            counts[1] += actual(c,p)
            reference = None
            if c==2 and sign==1 and len(argv)>1:
                from array import array
                from subprocess import check_output
                reference = array('I', check_output([argv[1], '--sample']))
                check(len(reference) == (p+(1<<c)+1)*528*M)
            counts[2] += samples(c,p,rng,reference)
    check(counts == [8389312, 15360, 2520])
    print(*counts,'branches, physical updates, unfolded comparisons')
