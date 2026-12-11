"""Checks for the extension theorems. Standard library only."""
from itertools import combinations
from collections import Counter
from fractions import Fraction
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'witness'))
from search import generate,mul,trace,mod,insert,span,rem
from sample import roots
from bounds import dimensions

def frob(x,r,p):
    for _ in range(r):x=mul(x,x,p)
    return x

def rank(vs):
    B={}
    for v in vs:insert(B,v)
    return len(B)

def subfield_basis(p,d):
    n=p.bit_length()-1
    piv={}
    L=[]
    for i in range(n):
        x=1<<i
        v=((frob(x,d,p)^x)<<n)|x
        while v>>n and v.bit_length() in piv:v^=piv[v.bit_length()]
        if v>>n:piv[v.bit_length()]=v
        else:L.append(v)
    assert len(L)==d
    return L

def containment(t,h,l):
    if t>l:return Fraction(0)
    v=Fraction(1)
    for j in range(t):v*=Fraction((1<<l)-(1<<j),(1<<h)-(1<<j))
    return v

def subspaces(h,l):
    for piv in combinations(range(h),l):
        slots=[(i,j) for i,t in enumerate(piv) for j in range(t+1,h) if j not in piv]
        for s in range(1<<len(slots)):
            base=[1<<x for x in piv]
            for t,(i,j) in enumerate(slots):
                if s>>t&1:base[i]|=1<<j
            yield base

def moment_check(m):
    p=mod(2*m); A=subfield_basis(p,2)
    a=next(x for x in span(A) if x not in (0,1))
    assert list(roots([a],1,p))==[(0,1,0)]
    assert trace(a,p)==0
    H=[a]; piv={};insert(piv,a)
    for x in [1<<j for j in range(2*m)]:
        y=mul(x,x,p)^x
        if insert(piv,y):H.append(y)
    vals=span(H);h=len(H)-1;l=m-1
    assert len(H)==2*m-1
    bad=set()
    for i,x in enumerate(vals):
        for j in range(i+1):
            if i<2:continue
            y=vals[j];t=mul(x,y,p);r=t^x^y
            if mul(r,r,p)^t^1==0:
                bad.add(frozenset(span([i>>1,j>>1])))
    assert all(len(v) in (2,4) for v in bad)
    planes=[s for s in bad if len(s)==4]
    hist=Counter()
    for sub in subspaces(h,l):
        allv=set(span(sub)); count=sum(s<=allv for s in planes)
        hist[count]+=1
        U=[a]+[vals[2*i] for i in sub]
        assert (list(roots(U,1,p))==[(0,1,0)]) == (not any(s<=allv for s in bad))
    for j in range(1,4):
        obs=Fraction(sum(comb(t,j)*v for t,v in hist.items()),sum(hist.values()))
        theo=sum(containment(rank(set.union(*map(set,B))),h,l) for B in combinations(planes,j))
        assert obs==theo
    print('m, samples, planes, histogram:',m,sum(hist.values()),len(planes),sorted(hist.items()))

def trace_space():
    primes = (3,5,7)
    n=105
    p=mod(n)
    def relative(x,h):
        out=0
        for i in range(h):
            out ^= x
            x=frob(x,n//h,p)
        return out
    def project(x):
        for h in primes:
            x ^= relative(x,h)
        return x
    B={}
    U=[]
    for i in range(n):
        v=project(1<<i)
        if insert(B,v):
            U.append(v)
    assert all(relative(v,h)==0 for h in primes for v in U)
    assert len(U)==48
    assert rank([v^mul(v,v,p) for v in U])==48
    product_rank=rank(mul(u,v,p) for u in U for v in U)
    assert product_rank==n
    a=U[0]
    c=1
    b=frob(a,2,p)^frob(a,1,p)
    assert b
    for x in U:
        for h in U:
            y=x^mul(h,h,p)^h
            t=mul(x,y,p)
            G=t^mul(a,a,p)^mul(h,h,p)
            assert mul(G,G,p)^G == mul(t,t,p)^t^mul(x^y,x^y,p)^b
    print('trace-space n, k, product rank, modulus:',n,len(U),product_rank,p)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O')
    trace_space()
    moment_check(4)
