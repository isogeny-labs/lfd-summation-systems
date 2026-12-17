"""Fixed-coefficient checks in F4 and F65536. Python 3.10+, no dependencies."""
from itertools import product
from collections import Counter

def tables():
    # Polynomial basis T^16 + T^12 + T^3 + T + 1. Check T generates.
    log=[-1]*65536
    exp=[]
    x=1
    for i in range(65535):
        assert x != 0 and log[x]==-1
        log[x]=i
        exp.append(x)
        x <<= 1
        if x & 65536:
            x ^= 0x1100b
    assert x==1 and -1 not in log[1:]
    two=exp+exp
    def mul(x,y):
        return two[log[x]+log[y]] if x and y else 0
    return mul,[mul(i,i) for i in range(65536)],exp[21845]

def main():
    mul,sq,a=tables()
    V=(0,1,a,a^1)
    assert sq[a]==a^1
    exceptions=0
    for c,b in product(V[1:],repeat=2):
        roots=[x for x in V if sq[sq[x]]^mul(c,sq[x])==b]
        if not roots:
            continue
        assert len(roots)==2
        good=[]
        for d in roots:
            exceptional=mul(sq[c],sq[d])==b
            exceptions+=int(exceptional)
            zeros=[(x,y) for x,y in product([0,d],repeat=2)
                   if sq[mul(x,y)]^mul(c,mul(x,y))^mul(sq[c],sq[x^y])^b==0]
            assert (zeros==[(d,d)]) == (not exceptional)
            if not exceptional:
                good.append(d)
        assert good
    print('F4 prescribed-root exceptions',exceptions)
    assert exceptions==2
    # b=c=1. Test every nonzero scalar and all unordered pairs until
    # the first extra zero. The Frobenius-stable toy space is F4.
    hist=Counter()
    first=None
    for t in range(1,65536):
        if any(mul(t,x)==1 for x in V):
            hist['kernel']+=1
            continue
        W=[e^mul(t,u)^mul(sq[t],v) for e,u,v in product((0,a),V,V)]
        if len(set(W))!=32:
            hist['dependent']+=1
            continue
        bad=False
        for i,x in enumerate(W):
            for y in W[:i+1]:
                xy=mul(x,y)
                if sq[xy]^xy^sq[x^y]^1==0 and (x!=a or y!=a):
                    bad=True
                    break
            if bad:
                break
        if bad:
            hist['extra zero']+=1
            continue
        hist['singleton']+=1
        if first is None:
            first=t
            pairs=set()
            for u,v in product(V,V):
                x=a^mul(t,u)
                h=mul(t,v)
                y=x^h^sq[h]
                assert x in W and y in W
                pairs.add((x,y))
                g=mul(x,y)^sq[a]^sq[h]
                xy=mul(x,y)
                assert sq[g]^g==sq[xy]^xy^sq[x^y]^1
            assert len(pairs)==16
    assert sum(hist.values())==65535
    assert hist['singleton']>=65535-8*32**2-2*32-4
    print('F65536 scalar outcomes',sorted(hist.items()))
    print('a, first passing scalar',a,first)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    main()
