"""Arithmetic and finite stopping-tree checks for local.md. Python 3.10+."""
from itertools import product

RATE=2**32

def stopping(z,j,M):
    p=len(z)
    s=z[-1]+M[p]
    Z=max(y+M[min(j-1,j-b)] for b,y in enumerate(z))
    r=128*M[p]+max(y+128*M[min(j-1,j-b)] for b,y in enumerate(z))
    v=16*M[p]+Z-z[-1]
    assert r-s>=2*v+10
    for b,y in enumerate(z):
        assert r-y > M[min(j-1,j-b)]
        assert y+M[p]+M[min(j-1,j-b)]<=Z+M[p]
    return r

def audit(D):
    M=[2**20*D**3 * RATE**i for i in range(D+1)]
    for j in range(1,D+1):
        m=M[j-1]
        X=2**14*m
        Y=32*X
        assert 100*Y<=M[j]
        assert D*(2*X).bit_length()*4<=M[0]
        assert X+2*m+4*m+4<2*X
        assert 2*X+2*m<=Y
        assert 10*m< M[j]
        assert M[j] > 100*(m+D+2)
        assert (3*M[j]+1)+(10*m+4)<10*M[j]
        # The maximal position recursion is monotone in every input
        # position. Test it symbolically via a single upper envelope.
        A=0
        B=0
        for p in range(1,j):
            B=max(B,A+128*M[min(j-1,j-p+1)])
            A+=128*(M[p]+M[min(j-1,j-p+1)])
            assert 128*M[p]+B<=A<X
    return (4*M[-1]).bit_length()

def samples(D):
    M=[2**20*D**3*RATE**i for i in range(D+1)]
    n=0
    for j in range(2,D+1):
        for jumps in product(range(4),repeat=j-2):
            z=[0]
            for p in range(1,j):
                r=stopping(z,j,M)
                assert r<2**14*M[j-1]
                n+=1
                if p<j-1:
                    # Include repeated units and the latest reachable site.
                    z.append([z[-1],z[-1]+1,(z[-1]+r)//2,r-1][jumps[p-1]])
    return n

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for D in range(2,129):
        bits=audit(D)
        if D in (2,4,16,64,128):
            print('cap',D,'radius bits',bits)
    print('stopping thresholds checked',samples(9))
