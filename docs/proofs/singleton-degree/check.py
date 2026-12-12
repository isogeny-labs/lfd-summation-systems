"""Finite exact checks for the manuscript. Python 3.10+, standard library."""
from itertools import combinations, combinations_with_replacement, product
from math import prod

def insert(basis, x):
    while x:
        i = x.bit_length()
        if i not in basis:
            basis[i] = x
            return True
        x ^= basis[i]
    return False

def rank(rows):
    basis = {}
    for row in rows:
        insert(basis, row)
    return len(basis)

def trace_complex(primes, radius, missing, degree, labels=2):
    """Divided powers differential, indexed by lists with repetitions."""
    n = prod(primes)
    sites = [i for i in range(n) if i not in missing]
    def placed(size):
        for ss in combinations(sites, size):
            if any(min(j-i, n-j+i) <= radius for i,j in combinations(ss,2)):
                continue
            for ll in product(range(labels),repeat=size):
                yield tuple(s*labels+l for s,l in zip(ss,ll))
    cuts = []
    basis = {}
    for p in primes:
        for i in range(n//p):
            for l in range(labels):
                line = [s*labels+l for s in range(i,n,n//p)]
                if insert(basis, sum(1<<v for v in line)):
                    cuts.append(line)
    assert len(cuts) == labels*(n-prod(p-1 for p in primes))
    def term(v):
        patterns = list(placed(degree-v))
        return {(w,a):i for i,(w,a) in enumerate(product(
            patterns,combinations_with_replacement(range(len(cuts)),v)))}
    dims, ranks = [], [0]
    prev = term(0)
    dims.append(len(prev))
    back = None
    for v in range(1,degree+1):
        curr = term(v)
        dims.append(len(curr))
        image = {}
        columns = []
        for w,a in curr:
            bits = 0
            square = 0
            for i in set(a):
                rest = list(a)
                rest.remove(i)
                for x in cuts[i]:
                    k = prev.get((tuple(sorted(w+(x,))), tuple(rest)))
                    if k is not None:
                        bits ^= 1<<k
                        if back is not None:
                            square ^= back[k]
            assert square == 0
            columns.append(bits)
            insert(image,bits)
        ranks.append(len(image))
        prev,back = curr,columns
    ranks.append(0)
    hom = [m-ranks[i]-ranks[i+1] for i,m in enumerate(dims)]
    print('grid',primes,'radius',radius,'missing',sorted(missing),
          'degree',degree,'dims',dims,'ranks',ranks[1:-1],'homology',hom)
    assert not any(hom[1:])

# F4[[z]] / z^N, with c^2=c+1. Two bitplanes store coefficients.
N = 4096
MASK = (1<<N)-1
def xor(*terms):
    u = v = 0
    for a,b in terms:
        u ^= a
        v ^= b
    return u,v
def poly(a,b):
    if a.bit_count() > b.bit_count():
        a,b = b,a
    out = 0
    while a:
        t = a & -a
        out ^= b << (t.bit_length()-1)
        a ^= t
    return out & MASK
def mul(f,g):
    a,b = f
    u,v = g
    bv = poly(b,v)
    return poly(a,u)^bv, poly(a,v)^poly(b,u)^bv
def sq(f):
    return mul(f,f)
def power(f,i):
    p = (1,0)
    while i:
        if i&1:
            p = mul(p,f)
        f = sq(f)
        i >>= 1
    return p
def deriv(f):
    # x d/dz for x=1+z
    odd = 2*(MASK//3)
    return mul((3,0), ((f[0]&odd)>>1, (f[1]&odd)>>1))
def rank4(fs,n=N):
    mask = (1<<n)-1
    def rows():
        for f in fs:
            for a,b in (f,mul(f,(0,1))):
                yield (a&mask)|((b&mask)<<n)
    r = rank(rows())
    assert r%2 == 0
    return r//2

def curve():
    one,x,c = (1,0),(3,0),(0,1)
    # a=1, c primitive, local parameter z=x+1, solve G=0 at h=0
    h = (0,0)
    for _ in range(N.bit_length()+1):
        h = mul((MASK,0),xor(sq(x),one,mul(xor(c,x),sq(h))))
    assert xor(sq(x),mul(x,xor(h,sq(h))),one,mul(c,sq(h))) == (0,0)
    assert deriv(h) == xor(h,sq(h))
    y = xor(x,h,sq(h))
    assert xor(sq(mul(x,y)),mul(c,mul(x,y)),mul(sq(c),sq(xor(x,y))),one,c)==(0,0)
    def space(b):
        return ([power(h,i) for i in range(b+1)] +
                [mul(x,power(h,i)) for i in range(b-1)])
    S = space(6)
    assert rank4(S)==12
    base = [sq(u) for u in space(3)]
    letters = []
    for f in [h,x]+S:
        if rank4(base+letters+[f]) > len(base)+len(letters):
            letters.append(f)
    assert len(letters)==6 and letters[:2]==[h,x]
    derivatives = list(map(deriv,letters))
    # Independence of jets of order <32 also separates over K^32:
    # normalize the smallest coefficient valuation to zero, then truncate.
    assert rank4(derivatives,32)==6
    assert rank4([deriv(f) for f in S])==6
    shifted = [power(f,1<<i) for f in letters for i in range(5,9)]
    rows = derivatives+[mul(d,g) for d in derivatives for g in shifted]
    assert rank4(rows)==len(rows)
    print('curve jets: L(6) rank',rank4(S),'derivative rank mod z^32',
          rank4(derivatives,32),'separated derivative rank',len(rows))

def placements(t):
    """Check exact homology for every ordered positive capacity list."""
    n = t*(t+1)//2
    count = 0
    for mask in range(1<<(t-1)):
        ends = [0]+[i for i in range(1,t) if mask>>(i-1)&1]+[t]
        caps = [b-a for a,b in zip(ends,ends[1:])]
        prev = {():0}
        last = 0
        for k in range(1,t+1):
            curr = {}
            basis = {}
            valid = [w for w in product(range(len(caps)),repeat=k)
                     if all(w.count(i)<=b for i,b in enumerate(caps))]
            for sites in combinations(range(n),k):
                for labels in valid:
                    face = tuple(zip(sites,labels))
                    curr[face] = len(curr)
                    insert(basis,sum(1<<prev[face[:i]+face[i+1:]] for i in range(k)))
            assert len(prev)==last+len(basis)
            prev,last = curr,len(basis)
        count += 1
    print('placement capacity lists at total',t,'checked',count)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    curve()
    for t in range(1,5):
        placements(t)
    for j in range(1,5):
        trace_complex([17],1,{0,5},j)
    for j in range(1,3):
        trace_complex([5,7],1,{2,9},j)
