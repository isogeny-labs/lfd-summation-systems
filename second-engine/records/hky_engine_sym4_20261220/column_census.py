from math import comb
from itertools import permutations
from functools import lru_cache

def cycles(p):
    m=len(p); seen=[False]*m; out=[]
    for i in range(m):
        if seen[i]: continue
        l=0; j=i
        while not seen[j]: seen[j]=True; j=p[j]; l+=1
        out.append(l)
    return tuple(sorted(out))

def fix(ct,k,D):
    # masks of degree<=D constant on cycles: choose popcount a_i per cycle
    tot=0
    def rec(i,left,acc):
        nonlocal tot
        if i==len(ct):
            tot+=acc; return
        l=ct[i]
        for a in range(0,k+1):
            if l*a>left: break
            rec(i+1,left-l*a,acc*comb(k,a))
    rec(0,D,1); return tot

CHAR={3:{'(3)':{(1,1,1):1,(1,2):1,(3,):1},
         '(2,1)':{(1,1,1):2,(1,2):0,(3,):-1},
         '(1,1,1)':{(1,1,1):1,(1,2):-1,(3,):1}},
      4:{'(4)':{(1,1,1,1):1,(1,1,2):1,(2,2):1,(1,3):1,(4,):1},
         '(3,1)':{(1,1,1,1):3,(1,1,2):1,(2,2):-1,(1,3):0,(4,):-1},
         '(2,2)':{(1,1,1,1):2,(1,1,2):0,(2,2):2,(1,3):-1,(4,):0},
         '(2,1,1)':{(1,1,1,1):3,(1,1,2):-1,(2,2):-1,(1,3):0,(4,):1},
         '(1,1,1,1)':{(1,1,1,1):1,(1,1,2):-1,(2,2):1,(1,3):1,(4,):-1}}}
DIM={3:{'(3)':1,'(2,1)':2,'(1,1,1)':1},
     4:{'(4)':1,'(3,1)':3,'(2,2)':2,'(2,1,1)':3,'(1,1,1,1)':1}}

def report(m,k,D):
    G=list(permutations(range(m))); n=len(G)
    N=sum(comb(m*k,d) for d in range(0,min(D,m*k)+1))
    fx={}
    for p in G: fx[p]=fix(cycles(p),k,D)
    mult={}
    for lam,ch in CHAR[m].items():
        mult[lam]=sum(ch[cycles(p)]*fx[p] for p in G)//n
    # involution split: swap blocks 0,1
    tau=tuple([1,0]+list(range(2,m)))
    f=fx[tau]; part=[(N+f)//2,(N-f)//2]
    chk=sum(DIM[m][l]*mult[l] for l in mult)
    s_iso=sum(v*v for v in mult.values()); s_split=sum(x*x for x in part)
    print(f"m={m} k={k} D={D}  N={N}  (check sum d_l*mult_l = {chk})")
    print(f"  block_cols   {[(l,mult[l]) for l in CHAR[m]]}")
    print(f"  part_cols    {part}   (Fix(tau)={f})")
    print(f"  sum col^2 isotypic {s_iso:,}   split {s_split:,}   ratio {s_iso/s_split:.4f}  (model {2/n:.4f})")
    print(f"  dense N^2 {N*N:,}   isotypic/dense {s_iso/(N*N):.5f} (model {1/n:.5f})")
    print()

report(3,5,7); report(3,6,7)
report(4,3,13); report(4,4,12); report(4,4,13); report(4,5,13)
