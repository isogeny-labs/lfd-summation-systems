from math import comb
def B(d,i):
    return sum(comb(d,a) for a in range(i+1))
def cap_bound(d,r):
    for D in range(2,d+3):
        if 1+r*B(d,d-D+1)<2**(D-1):return D
def rank(rows):
    from search import insert
    piv={}
    for f in rows:insert(piv,f)
    return len(piv)
def dimensions(U,b,p):
    from search import equations
    R=equations(U,b,p)
    k=len(U)
    M=sorted(set().union(*R),key=lambda x:x.bit_count())
    c=[sum((int(j in r)<<i) for i,r in enumerate(R)) for j in M]
    r=rank(c)
    q=rank(x for j,x in zip(M,c) if j.bit_count()==2)
    return k+q-r,r
if __name__=='__main__':
    for k in [7,12,13,14,15,16,17,18]:
        from sample import unique
        _,U,b,p=unique(k)
        d,r=dimensions(U,b,p)
        print(k,d,r,cap_bound(d,r))
    for d in [32,64,128,256,512,1024]:
        print(d,cap_bound(d,2*d))
