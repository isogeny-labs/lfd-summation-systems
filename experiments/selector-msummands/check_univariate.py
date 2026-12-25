"""One-block chain system of depth k, generator of ordinary degree D in x.
Measure LFD and compare with (chain degree of NF) + 1.
Unit-ideal case: LFD = least D' with 1 in V_{D'}."""
import sys, random
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from csd import ic_fall_certificates as F

def nf_univ(coeffs, k, p):
    N = 1 << k; out = {}
    for e,c in coeffs.items():
        c %= p
        if not c: continue
        mk = e % N
        out[mk] = (out.get(mk,0)+c) % p
    return {m:c for m,c in out.items() if c}

def cdeg(mask): return bin(mask).count('1')

def lfd_unit(g, k, p, cap):
    for D in range(1, cap+1):
        cl = F.chain_degree_closure([g], 1, k, p, D)
        if cl.contains_one: return D
    return None

p = 65537; k = 8          # 2^8 | 65536
N = 1 << k
g0 = pow(3, (p-1)//N, p)  # generator of mu_{2^k}
sub = {pow(g0, i, p) for i in range(N)}
random.seed(7)
print(f"p={p} k={k} N={N}")
print(f"{'D':>3} {'chain deg':>9} {'roots in H':>10} {'LFD':>4} {'d+1':>4} {'<=d+1?':>7}")
rows=[]
for D in range(1, 9):
    for trial in range(4):
        # random monic poly of ordinary degree D with no root in the subgroup
        while True:
            co = {e: random.randrange(1,p) for e in range(D+1)}
            co[D] = 1
            def ev(x):
                s=0
                for e,c in co.items(): s=(s+c*pow(x,e,p))%p
                return s
            roots = sum(1 for x in sub if ev(x)==0)
            if roots==0: break
        g = nf_univ(co,k,p)
        if not g: continue
        d = max(cdeg(m) for m in g)
        L = lfd_unit(g,k,p,cap=k+3)
        rows.append((D,d,roots,L))
        break
for D,d,r,L in rows:
    ok = (L is not None and L<=d+1)
    print(f"{D:>3} {d:>9} {r:>10} {str(L):>4} {d+1:>4} {'OK' if ok else 'FAIL':>7}")
