"""For the direct m-summand system: fix alpha in H^(m-1), look at the fibre
g(alpha, .) on the last block. The generalized selector argument needs
  (i) no fibre identically zero, (ii) #roots <= 2^(m-1)."""
import sys, numpy as np
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from csd import ic_dreg as I
from csd import ic_bounds_msum as S

def check(m,k,p,seed,planted):
    inst=S.make_prime_instance(p,m,k,seed,planted)
    E=I.PrimeCurve(p,inst['a'],inst['b'])
    g,grid,g0=S.prime_generator(E,inst['t'],m,k)
    N=1<<k
    V=np.asarray(grid).reshape((N,)*m) % p        # values on H^m
    flat=V.reshape(-1,N)                           # rows: alpha in H^(m-1)
    zero_rows=int((flat==0).all(axis=1).sum())
    roots=(flat==0).sum(axis=1)
    return dict(m=m,k=k,p=p,cls=inst['target_class'],
                fibres=flat.shape[0], identically_zero=zero_rows,
                max_roots=int(roots.max()), bound=1<<(m-1),
                ok_roots=bool(roots.max()<=(1<<(m-1))))

print(f"{'m':>2}{'k':>3}{'p':>7}  {'fibres':>7} {'id.zero':>8} {'maxroots':>9} {'2^(m-1)':>8}  verdict")
bad=0
for (m,k) in [(2,3),(2,5),(3,2),(3,3),(3,4),(3,5),(4,2),(4,3),(4,4),(5,2),(5,3),(6,2)]:
    for p,pl,sd in [(97,True,1),(193,False,2),(7681,True,3)]:
        try:
            r=check(m,k,p,sd,pl)
        except Exception as e:
            print(f"{m:>2}{k:>3}{p:>7}  ERROR {str(e)[:50]}"); continue
        v = 'OK' if (r['identically_zero']==0 and r['ok_roots']) else 'VIOLATION'
        if v!='OK': bad+=1
        print(f"{m:>2}{k:>3}{p:>7}  {r['fibres']:>7} {r['identically_zero']:>8} {r['max_roots']:>9} {r['bound']:>8}  {v}")
print("\nviolations:",bad)
