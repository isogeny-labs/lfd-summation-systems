"""Integer bounds and independent examples for the signed difference verifier."""
from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt
import sys

import numpy as np

from check_queue_products import F, J, S, require
from check_queue_witness import stencils
from check_signed_parent import read_candidate

UNIT = 1 << 58
SEAM = (3317,2276,1559,1064,719,463,321,214,144,99,68)
DIGITS = np.array(F,dtype=object)


def estimates():
    counts = [0]*14
    peaks = [0]*14

    def visit(g, m):
        a = g[0,0]
        require(a > 0)
        e = a*g[1:,1:] - g[1:,:1]*g[:1,1:]
        sq = sum(t*t for t in e.flat)
        require(10**6 * sq < (SEAM[min(m,10)]*a*a)**2)
        peaks[m] = max(peaks[m], 1 + isqrt(10**12*sq)//(a*a))
        counts[m] += 1
        if m < 13:
            for f in DIGITS:
                visit(f @ g,m+1)

    visit(np.eye(12,dtype=object),0)
    require(counts == [1 << m for m in range(14)])
    require(all(x >= y for x,y in zip(SEAM,SEAM[1:])))
    print(sum(counts), "products, Schur bounds in millionths", peaks)
    for f in DIGITS:
        require(max(abs(f).sum(axis=0)) < 22200000)
        require(max(abs(f).sum(axis=1)) < 21700000)
        require(10000000 < f[0,0] < 10230000)
        require(sum(t*t for t in f[0,1:]) < (4*(10230000-f[0,0]))**2)
    signs = np.array(J,dtype=object)
    require(np.array_equal(DIGITS[1],signs[:,None]*DIGITS[0]*signs[None,:]))
    require((Q(218,1000)+Q(8,UNIT))*2*4*Q(217,100) < 4)
    require(33*2*4*Q(217,100)+1+4+Q(222,100)+1 < 640)
    err = 640*(4**10-1)//3
    require(err == 223696000)
    # Bound the entrywise 1-norm after normalizing a word product.
    require((1+Q(10,3)*Q(26,100))*(1+Q(10,3)*Q(25,100)) < Q(7,2))
    require((3*Q(err,2**20)+1)*(4+11*Q(SEAM[10],1000)) < 4096)
    require(2*Q(10,3)+11*Q(3,2) < 25)
    require(121*2**56 < 2**63 and 2**36*22200000 < 2**63)
    print("fixed point error through depth nine", err)


def neighborhoods():
    cap = Q(9929,400)
    ratio = Q(11493,463)/(Q(100000001,100000000)*cap)
    require(ratio > 1)
    require(Q(36,121)*(2**19+3)*cap**2 < 2**27)
    require(16*8*120*(Q(5475,100)/cap)**9 < 2**25)
    for n, count, bound in [(3000,3,Q(1023,977)),(1300000,21,2**28)]:
        require(sum(comb(n,i)*(ratio-1)**i for i in range(count)) > bound)
    require(3000*4999+1300000 < 16300000)
    print("finite agreement constants passed")


def triples():
    for bits in product((0, 1), repeat=3):
        a, b, c = (DIGITS[i] for i in bits)
        yield a @ (b @ c)


def ten_step_bounds():
    err = 640*(4**11-1)//3
    require(err == 894784640)
    require((3*Q(err, 2**20)+1)*(4+11*Q(SEAM[5], 1000)) < 32768)
    require(248212*4*UNIT*22200000 < 2**103)
    cost = 32768
    for _ in range(15):
        cost = (1023*cost+999)//1000 + 4 + (11*SEAM[3]+999)//1000
    require(cost <= 47000)
    # The exact comparisons use unnormalized words. Only the quick
    # sufficient test uses a truncated, normalized transpose.
    limit = 21700000**3
    require(12*2**36*limit < 2**113 and cost*limit < 2**89)
    require(limit*2**22 < 2**96)
    require(cost*2**22+144*2**36 < 2**44)
    norms = []
    for word in triples():
        g = word[0, 0]
        require(g > 0 and max(abs(word).sum(axis=1)) <= limit)
        approx = np.sign(word.T) * ((abs(word.T)*2**22)//g)
        require(abs(approx*g - word.T*2**22).max() < g)
        norms.append(abs(approx).sum())
    require(max(norms) == 43557699 < 2**26)
    require(1026*8256 == 8470656)
    print("depth ten transfer error", err, "largest projected norm", max(norms))


def angular(shapes, data, ten=False, depth=None):
    """Evaluate the final samples with unrounded shape products and exact splits."""
    u,v = shapes
    visits = 0
    exact = 0

    def norm(g, divisor):
        return 1 + isqrt(sum(t*t for t in g.flat))//divisor

    def accept(k, m, scale):
        nonlocal visits, exact
        visits += 1
        tail = k[1:,1:]
        cost = (norm(v @ k[1:,0], S) + norm(k[0,1:] @ u, S)
                + norm(v @ tail @ u, S*S)
                + (SEAM[m]*norm(tail,1)+999)//1000)
        budget = 4*scale*(894784640 if ten else 223696000)
        if depth is not None:
            budget = 4*scale*1338291
        if k[0,0] > cost + budget:
            return
        if ten and m == 3:
            for word in triples():
                diag = np.diag(k @ word)
                require(min(sum(diag), sum(diag*np.array(J))) > budget*word[0,0])
                exact += 2
            # Reuse the m=3 bound on the remaining tail of length >=3.
            child = 3
        else:
            require(m > 0)
            child = m-1
        for f in DIGITS:
            accept(k @ f, child, scale*S*2)

    # Apply the change of basis directly and check the four supporting forms.
    matrix = np.array([[16,16],[10,-10]],dtype=object)
    for a,b in product((-1,1),repeat=2):
        p = matrix.T @ [[1+a,b],[b,1-a]] @ matrix
        coeff = [p[0,0],2*p[0,1],p[1,1]]
        m = 5 if ten else 10
        factor = 3 if ten else 2
        if depth is not None:
            m, factor = 17-depth, 4
        accept(sum(c*t for c,t in zip(coeff,data)), m, sum(abs(c) for c in coeff)*factor)
    return visits, exact


def examples(path, candidate, ten=False, deep=False):
    depth = 10 if ten else 9
    numerator, denominator = (248212, 10000) if ten else (9929, 400)
    depths = (9,12,14) if deep else (depth,)
    if deep:
        numerator, denominator = 2481912, 100000
    shapes,h,ticks,gauge = read_candidate(candidate)
    edges,den = stencils(ticks)
    signs = np.array(J,dtype=object)
    # Evaluate without fixed-point truncation, cache grouping or complement folding.
    def row(s,a,b):
        return (s+1)*8256+max(a,b)*(max(a,b)+1)//2+min(a,b)

    def walk(s,a,b,w):
        if not w:
            direct = h[row(s,a,b)].astype(object)
            mirror = h[row(-s,(-a)%128,(-b)%128),::-1].astype(object)
            z = direct + signs[:,None]*mirror*signs[None,:]
            return z*(gauge[a]*gauge[b])
        out = np.zeros((3,12,12),dtype=object)
        for i,j,k in product((0,1),repeat=3):
            child,rem = divmod(s+1+k-w[0]-i-j,2)
            if rem:
                continue
            for x,l in edges[i,a]:
                for y,r in edges[j,b]:
                    t = walk(child,x,y,w[1:])
                    p = np.array([[1,0],[1,-2]] if k == 0 else [[-2,1],[0,1]])
                    q = np.array([[p[0,m]*p[0,n],p[0,m]*p[1,n]+p[1,m]*p[0,n],
                                   p[1,m]*p[1,n]] for m,n in ((0,0),(0,1),(1,1))])
                    out += l*r*(DIGITS[k] @ (q @ t.reshape(3,144)).reshape(t.shape))
        return out

    seen = set()
    visits = exact = 0
    with open(path) as stream:
        for line in stream:
            d,x,index,*data = map(int,line.split())
            seen.add((d,x,index))
            result = np.array(data,dtype=object).reshape(3,12,12)
            if d in depths:
                count, traces = angular(shapes, result, ten, d if deep else None)
                visits += count
                exact += traces
                continue
            a = (isqrt(8*index+1)-1)//2
            b = index-a*(a+1)//2
            s = min(1,max(-1,x))
            prefix = tuple(((s-x)>>j)&1 for j in range(d))
            p = walk(s,a,b,prefix) @ DIGITS[0]
            q = walk(s,a,b,prefix+(0,))
            num = UNIT*(numerator*den**2*p - denominator*q)
            div = 25*denominator*den**2*(den**2*25)**d*S**(d+1)*2*10**12*gauge[a]*gauge[b]
            require(abs(num-result*div).max() <= (640*(4**(d+1)-1)//3)*div)
    require(seen == {(d,x,i) for d in (0,1,2,*depths) for x in (-(1<<d),0,1)
                     for i in (0,1890,8255)})
    print(len(seen), "sample rows,", visits, "exact angular tests")
    if ten:
        require(exact > 0)
        print(exact, "individual twisted and untwisted traces")


if __name__ == "__main__":
    estimates()
    neighborhoods()
    if sys.argv[1:2] == ["--sixteenth"]:
        ten_step_bounds()
        examples(*sys.argv[2:], ten=True, deep=True)
    elif sys.argv[1:2] == ["--fourteenth"]:
        ten_step_bounds()
        examples(*sys.argv[2:], ten=True)
    elif len(sys.argv)>1:
        examples(*sys.argv[1:])
