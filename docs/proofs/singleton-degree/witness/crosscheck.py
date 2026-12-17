"""Separate root count. For each x solve the affine equation in y."""
from search import generate
from sample import save

def product(a,b,p):
    z=0
    while a:
        if a&1:z^=b
        b<<=1
        if b.bit_length()==p.bit_length():b^=p
        a>>=1
    return z

def count_by_first(U,b,p):
    # Column j is (x+1)^2 U_j^2 + x U_j, right side x^2+b.
    k=len(U)
    sq=[product(x,x,p) for x in U]
    diff=[[product(a,v,p)^product(u,w,p) for a,u in zip(sq,U)]
          for v,w in zip(sq,U)]
    # v,w stand for x^2,x increments. Last entry is the RHS.
    for i,row in enumerate(diff): row.append(sq[i])
    data=sq+[b]
    solutions=[]
    for i in range(1<<k):
        if i:
            j=(i&-i).bit_length()-1
            data=[a^w for a,w in zip(data,diff[j])]
        base={}
        for j,column in enumerate(data):
            v=column
            while v:
                pivot=v&-v
                if pivot in base:v^=base[pivot]
                else:
                    if j<k:base[pivot]=v
                    break
        if v==0:solutions.append((i^(i>>1),1<<(k-len(base))))
    return solutions

def alternate():
    U,b,p=next(generate(18))
    for i in range(1,len(U)):U[i]^=U[i-1]
    U.reverse()
    return U,b,p
if __name__=='__main__':
    U,b,p=next(generate(18))
    assert product(U[0]^(product(U[0],U[0],p)),U[0]^product(U[0],U[0],p),p)==b
    print(count_by_first(U,b,p))
    save('18b',*alternate())
