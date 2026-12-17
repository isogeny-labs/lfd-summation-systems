"""Finite audits for quantitative.md. Standard library, Python 3.10+."""
from itertools import product, combinations, combinations_with_replacement
from functools import lru_cache
from math import prod, comb

def addbit(B,x):
    while x:
        i=x.bit_length()
        if i not in B:
            B[i]=x
            return True
        x ^= B[i]
    return False

def placements(t,h):
    # Check every ordered list of positive capacities and every
    # augmented chain degree required by the improved bound.
    d=min(t-2,h-t-1)
    count=0
    for mask in range(1<<(t-1)):
        ends=[0]+[i for i in range(1,t) if mask>>(i-1)&1]+[t]
        caps=[b-a for a,b in zip(ends,ends[1:])]
        prev={():0}
        last=0
        for k in range(1,d+3):
            curr={}
            basis={}
            valid=[w for w in product(range(len(caps)),repeat=k)
                   if all(w.count(i)<=b for i,b in enumerate(caps))]
            for sites in combinations(range(h),k):
                for labels in valid:
                    face=tuple(zip(sites,labels))
                    curr[face]=len(curr)
                    addbit(basis,sum(1<<prev[face[:i]+face[i+1:]] for i in range(k)))
            assert len(prev)==last+len(basis)
            prev,last=curr,len(basis)
        count+=1
    return count

def rem(x,p):
    while x.bit_length()>=p.bit_length():
        x ^= p<<(x.bit_length()-p.bit_length())
    return x

def mul(x,y,p):
    out=0
    while y:
        z=y & -y
        out ^= x<<(z.bit_length()-1)
        y ^= z
    return rem(out,p)

def modulus(n):
    for p in range(2**n+1,2**(n+1),2):
        x=2
        for i in range(1,n//2+1):
            x=mul(x,x,p)
            a,b=x^2,p
            while b:
                a,b=b,rem(a,b)
            if a!=1:
                break
        else:
            return p
    raise AssertionError()

class Field:
    def __init__(self,n):
        self.n=n
        self.p=modulus(n)

    def mult(self,x,y):
        if x==1: return y
        if y==1: return x
        return mul(x,y,self.p)

    def frob(self,x,i):
        for _ in range(i):
            x=self.mult(x,x)
        return x

    def trace(self,x,d):
        result=0
        for _ in range(self.n//d):
            result ^= x
            x=self.frob(x,d)
        return result

    def orbit(self,d):
        # Relative trace onto the degree-d subfield.
        for i in range(self.n):
            z=self.trace(1<<i,d)
            row=[self.frob(z,j) for j in range(d)]
            if len(set(row))==d:
                assert self.frob(z,d)==z
                return row
        raise AssertionError()

    @lru_cache(None)
    def inv(self,x):
        assert x
        a,b=x,self.p
        u,v=1,0
        while a!=1:
            if a.bit_length()<b.bit_length():
                a,b,u,v=b,a,v,u
            shift=a.bit_length()-b.bit_length()
            a ^= b<<shift
            u ^= v<<shift
        z=rem(u,self.p)
        assert self.mult(x,z)==1
        return z

    def accumulate(self,row,col,c):
        for i,a in col.items():
            r=row.get(i,0)^self.mult(a,c)
            if r:
                row[i]=r
            else:
                row.pop(i,None)

    def insert(self,basis,col):
        row=col.copy()
        while row:
            i=min(row)
            if i not in basis:
                inv=self.inv(row[i])
                basis[i]={k:self.mult(c,inv) for k,c in row.items()}
                return True
            self.accumulate(row,basis[i],row[i])
        return False

def lines(w,primes):
    n=w*prod(primes)
    f=Field(n)
    basis={}
    result=[]
    trace_data=[]
    for p in primes:
        orbit=f.orbit(w*p)
        for e in [0,1]:
            weights=orbit if e else [1]*(w*p)
            trace_data.append((n//p,weights[0]))
            for b in range(n//p):
                cut={i:weights[i%(w*p)] for i in range(b,n,n//p)}
                if e:
                    assert len(set(cut.values()))==p
                if f.insert(basis,cut):
                    result.append(cut)
    k=w*prod(p-2 for p in primes)
    assert len(result)==n-k
    for row in result:
        assert not f.insert(basis,{(i+1)%n:f.mult(c,c) for i,c in row.items()})
    # Compare to the binary rank of the trace map computed in field coordinates.
    def trace_map(v):
        return sum(f.trace(f.mult(a,v),d)<<(n*j)
                   for j,(d,a) in enumerate(trace_data))
    pivots={}
    for i in range(n):
        v=1<<i
        row=(trace_map(v)<<n)|v
        while row>>n and row.bit_length() in pivots:
            row ^= pivots[row.bit_length()]
        if row>>n:
            pivots[row.bit_length()]=row
        else:
            assert not trace_map(row)
    assert len(pivots)==n-k
    print('weighted grid',w,primes,'field modulus',f.p,
          'rank in both representations',len(result),'kernel dimension',k)
    return f,result,trace_map

def complex_check(prime):
    f,rows,T=lines(2,[prime])
    n=f.n
    bad=next(v for v in range(1,1<<n) if not T(v) and T(f.mult(v,v)))
    print('squaring leaves the kernel at mask',bad)
    cuts=[{2*i+l:c for i,c in row.items()} for row in rows for l in range(2)]
    def faces(k):
        for sites in combinations(range(1,n),k): # site zero absent
            if any(min(j-i,n-j+i)<2 for i,j in combinations(sites,2)):
                continue
            for labels in product(range(2),repeat=k):
                yield tuple(2*i+l for i,l in zip(sites,labels))
    for degree in range(1,4):
        def term(v):
            return {key:i for i,key in enumerate(product(
                faces(degree-v),combinations_with_replacement(range(len(cuts)),v)))}
        prev=term(0)
        back=None
        ranks=[0]
        dims=[len(prev)]
        for v in range(1,degree+1):
            curr=term(v)
            dims.append(len(curr))
            image={}
            cols=[]
            for w,alpha in curr:
                col={}
                for j in set(alpha):
                    rest=list(alpha)
                    rest.remove(j)
                    for x,c in cuts[j].items():
                        p=prev.get((tuple(sorted(w+(x,))),tuple(rest)))
                        if p is not None:
                            assert p not in col
                            col[p]=c
                if back is not None:
                    sq={}
                    for i,c in col.items():
                        f.accumulate(sq,back[i],c)
                    assert not sq
                cols.append(col)
                f.insert(image,col)
            ranks.append(len(image))
            prev,back=curr,cols
        ranks.append(0)
        hom=[d-ranks[i]-ranks[i+1] for i,d in enumerate(dims)]
        print('degree',degree,'dimensions',dims,'ranks',ranks[1:-1],'homology',hom)
        if (prime,degree)==(7,3):
            assert hom==[84,60,0,0]  # undersized control below the sufficient bound
        else:
            assert not any(hom[1:])

def constants(D):
    M=1024*D**2
    for j in range(1,D+1):
        X=100*D**2*M
        Y=8*D*X
        assert D*(2+64*D)*M<X
        assert (4*D*(X+1)).bit_length()<=2*M
        assert 3*D*M+X+2*M+4<2*X
        assert 2*8*D*M+10<=64*D*M
        assert D*(X+4*M)+2*M<=Y
        assert Y+1+6*X<=2*Y
        assert 2*X+1+M<=5*X-X
        M=100*Y
    R=4*M
    assert R==4096*D**2*(80000*D**3)**D
    G=4*R+1
    S=(D-1)*G+R
    L=1+S*(1+4*comb(D,2))
    w=100*(D+1)**3*(R+1)
    assert w>=L and w>4*D*(G+2*R+2)
    Q=(1024*D)**2
    assert Q>=2*Q.bit_length()*1024*D
    assert 258*w<=10**5*(1+D)**5*(1+R)
    for p in (256*D+1,512*D-1,Q-1):
        r=p//(64*D)
        assert 3*D+5*(4*D*r+D)<p
        assert r*128*D>=p
    return R

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for D in range(2,257):
        R=constants(D)
        if D in (2,3,4,16,256):
            print('D',D,'radius bit length',R.bit_length())
    print('placement tests',sum(placements(t,h)
          for t in range(1,6) for h in range(t,2*t)))
    lines(2,[3,5])
    lines(3,[3,5])
    complex_check(7)
    complex_check(11)
