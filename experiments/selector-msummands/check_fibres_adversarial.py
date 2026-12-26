"""Adversarial test of the fibre hypothesis of thm:selectorm.

Random sampling is the weakest test of a hypothesis whose failure mode is
degeneracy. Search the degenerate loci instead:
  - t = 0                       (not excluded by thm:selectorm's hypotheses)
  - targets of order two (Y=0, i.e. t^3+at+b = 0)
  - the carry-exceptional locus c_m(a,b,t) = 0 of thm:allm
  - j-invariant 0 and 1728 curves (a=0 / b=0)
"""
import sys, itertools
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
import numpy as np
from csd import ic_dreg as I
from csd import ic_bounds_msum as S

def fibre_stats(p,a,b,t,m,k):
    E=I.PrimeCurve(p,a,b)
    g,grid,g0=S.prime_generator(E,t,m,k)
    N=1<<k
    V=np.asarray(grid).reshape((N,)*m)%p
    flat=V.reshape(-1,N)
    zero=int((flat==0).all(axis=1).sum())
    roots=(flat==0).sum(axis=1)
    return zero, int(roots.max()), flat.shape[0]

def nonsing(p,a,b): return (4*pow(a,3,p)+27*pow(b,2,p))%p != 0

print(f"{'case':<26}{'m':>2}{'k':>3}{'p':>6}{'a':>6}{'b':>6}{'t':>6} {'idzero':>7}{'maxroot':>8}  verdict")
bad=[]
def run(label,p,a,b,t,m,k):
    if not nonsing(p,a,b):
        print(f"{label:<26}{m:>2}{k:>3}{p:>6}{a:>6}{b:>6}{t:>6}   singular - outside hypotheses"); return
    try:
        z,mr,n=fibre_stats(p,a,b,t,m,k)
    except Exception as e:
        print(f"{label:<26}{m:>2}{k:>3}{p:>6}{a:>6}{b:>6}{t:>6}   ERROR {str(e)[:40]}"); return
    v='OK' if z==0 else 'FIBRE VANISHES'
    if z: bad.append((label,p,a,b,t,m,k,z))
    print(f"{label:<26}{m:>2}{k:>3}{p:>6}{a:>6}{b:>6}{t:>6} {z:>7}{mr:>8}  {v}")

for p in (97,193,257):
    for m in (3,4):
        for k in (2,3):
            # t = 0
            run("t=0",p,1,1,0,m,k)
            # order-two target: t^3+a t+b = 0  -> pick t, set b = -(t^3+a t)
            a=2; t=5; b=(-(pow(t,3,p)+a*t))%p
            run("order-two target (Y=0)",p,a,b,t,m,k)
            # j=0  (a=0)
            run("j=0 curve (a=0)",p,0,3,7,m,k)
            # j=1728 (b=0)
            run("j=1728 curve (b=0)",p,5,0,7,m,k)
            # carry-exceptional locus for m=3: 5t^3+3at+6b = 0
            if m==3:
                a=1; t=4
                num=(5*pow(t,3,p)+3*a*t)%p
                b=(-num*pow(6,p-2,p))%p
                run("c_3 = 0 locus",p,a,b,t,m,k)
print()
print("fibre-vanishing cases:", bad if bad else "NONE")
