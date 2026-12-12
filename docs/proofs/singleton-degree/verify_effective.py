"""Deterministic checks for effective.md. Standard library only."""
from itertools import combinations_with_replacement, combinations
from math import factorial
from fractions import Fraction

def bound(n,k):
    assert 2*k<n
    return 2*n*((256*k+32768+n-1)//n)

def moments():
    # Every summand in the numerator is exponential in a. Check at
    # a=0 and compare its slope to the exponent slope in the bound.
    for j in range(1,64):
        A=1<<(4*j+6)
        C=1<<((4*j+16)*(j+2))
        error=8**j*2**(2*j)+12**j*(2*A**j+A**(j+1))
        assert error <= C and max(1,2*j,2*(j+1)) <= 2*(j+2)
    assert 63*C*2**20 < 2**32768 and 2*(63+2)<256
    assert Fraction(11,4)**8 < 4096
    assert Fraction(8**64,factorial(64)) < Fraction(1,2**20)
    assert 24*(1<<20) < 1<<32768
    assert 4*32768-32768*(32768-1)//4 < -20
    # Direct small parameter checks of the relative product estimate.
    count=0
    for a in range(8):
        for m in range(a+2,a+15):
            M=2**m
            p=Fraction(1)
            for r in range(1,m-a+1):
                p*=Fraction(2**(m-a)-2**(r-1),2**(2*m-1-a)-2**(r-1))
                upper=Fraction(2,M)**r
                assert upper*(1-Fraction(2**(r+a),M))<=p<=upper
                count+=1
    print('moment exponents checked for all 63 orders, containment tests',count)
    for n,k in ((3,1),(105,48),(100001,50000)):
        N=bound(n,k)
        assert N%(2*n)==0 and 256*k+32768<=N//2<256*k+32768+n
        assert N<258*n+65536
        print('n0 k0 N',n,k,N)

# Sparse polynomials over F2 in a,c and x_i,h_i. Each term is
# (a exponent, c exponent, ordered word). No field specialization.
def plus(*ps):
    result=set()
    for p in ps:
        result.symmetric_difference_update(p)
    return result

def times(p,q):
    return plus(*({(a+b,c+d,tuple(sorted(v+w)))}
                  for a,c,v in p for b,d,w in q))

def word(w):
    return {(0,0,tuple(sorted(w)))}

def shift(p,i):
    return {(a<<i,c<<i,tuple((j+i,l) for j,l in w)) for a,c,w in p}

def anchored(span):
    for n in [1,2]:
        for w in combinations_with_replacement(
                [(i,l) for i in range(span+1) for l in 'hx'],n):
            if w[0][0]==0:
                yield w

def table2():
    t={w:word(w) for w in anchored(5)}
    for l in 'hx':
        t[((0,l),(0,l))]=word(((1,l),))
    t[((0,'h'),(0,'x'))]={(0,0,((1,'x'),)),(0,0,((0,'x'),(1,'h'))),
                            (2,0,()),(0,1,((1,'h'),))}
    return t

def check2(table):
    assert set(table)==set(anchored(5))
    for w,entry in table.items():
        if len(w)==1 or w[-1][0]!=0:
            assert entry==word(w)
        for a,c,v in entry:
            assert a>=0 and c>=0 and len(v)<=len(w)
            assert all(l in 'xh' and 0<=i<=w[-1][0]+1 for i,l in v)
            assert len({i for i,l in v})==len(v)
    def expand(w):
        if not w:
            return word(())
        if w[-1][0]-w[0][0]>5:
            return times(expand(w[:1]),expand(w[1:]))
        i=w[0][0]
        return shift(table[tuple((j-i,l) for j,l in w)],i)
    def linear(p):
        return plus(*(times({(a,c,())},expand(w)) for a,c,w in p))
    for l in 'hx':
        assert expand(((0,l),(0,l)))==word(((1,l),))
    assert not linear({(0,0,((1,'x'),)),(0,0,((0,'h'),(0,'x'))),
                       (0,0,((0,'x'),(1,'h'))),(2,0,()),(0,1,((1,'h'),))})
    count=0
    for w in anchored(6):
        for k in range(len(w)+1):
            for chosen in combinations(range(len(w)),k):
                u=tuple(w[i] for i in chosen)
                v=tuple(x for i,x in enumerate(w) if i not in chosen)
                assert linear(times(expand(u),word(v)))==expand(w)
                count+=1
    return count

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    moments()
    t=table2()
    print('D=2 table entries',len(t),'subword identities',check2(t))
    t[((0,'h'),(0,'x'))].remove((2,0,()))
    try:
        check2(t)
    except AssertionError:
        print('negative control rejected the missing a^2 term')
    else:
        raise AssertionError('mutated table accepted')
