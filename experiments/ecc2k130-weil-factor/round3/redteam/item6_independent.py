#!/usr/bin/env python3
"""RED TEAM item 6: G^ab, the prime-to-2 pi_1 relation, odd-d exclusion
with and without pi_1, and the even-d scan with/without Hasse-Arf.
Fast version (commutator subgroup via normal closure of generator commutators).
"""
import itertools
from fractions import Fraction

ELL = 131
T = [2, -1]
while len(T) <= 20:
    T.append(-T[-1] - 2 * T[-2])

def divisors(n):
    return [x for x in range(1, n + 1) if n % x == 0]

def find_primitive_root(p):
    for g in range(2, p):
        x, seen = 1, set()
        for _ in range(p - 1):
            x = x * g % p
            seen.add(x)
        if len(seen) == p - 1:
            return g
G0 = find_primitive_root(ELL)

def mul(g, h):
    a, b = g; c, e = h
    return ((a * c) % ELL, (a * e + b) % ELL)
def inv(g):
    a, b = g; ai = pow(a, ELL - 2, ELL)
    return (ai, (-ai * b) % ELL)
def gen_subgroup(gens):
    S = {(1, 0)}; fr = [(1, 0)]
    while fr:
        x = fr.pop()
        for g in gens:
            y = mul(x, g)
            if y not in S:
                S.add(y); fr.append(y)
    return S

NE = {k: 2 ** k + 1 - T[k] for k in range(1, 9)}
def mobius(n):
    r, p, m = 1, 2, n
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0: return 0
            r = -r
        p += 1
    return -r if m > 1 else r
CP = {}
for e in range(1, 9):
    s = sum(mobius(e // f) * NE[f] for f in divisors(e)); assert s % e == 0
    CP[e] = s // e

print("=" * 72)
print("ITEM 6a: G^ab for G = Z/131 : U_d")
print("=" * 72)
for d in divisors(130):
    gens = [(1, 1)] + ([(pow(G0, 130 // d, ELL), 0)] if d > 1 else [])
    G = gen_subgroup(gens)
    assert len(G) == ELL * d
    comm = set()
    for g in gens:
        for h in gens:
            comm.add(mul(mul(g, h), mul(inv(g), inv(h))))
    # normal closure of the commutators of the generators = [G,G]
    cl = set(comm)
    changed = True
    while changed:
        changed = False
        for x in list(cl):
            for g in gens:
                y = mul(mul(g, x), inv(g))
                if y not in cl:
                    cl.add(y); changed = True
    D = gen_subgroup(list(cl)) if cl - {(1, 0)} else {(1, 0)}
    nab = len(G) // len(D)
    claim = ELL if d == 1 else d
    print(f"  d={d:3d}: |G|={len(G):6d} |[G,G]|={len(D):6d} |G^ab|={nab:4d}"
          f"   expected {claim}  -> {'OK' if nab == claim else 'MISMATCH'}")
    assert nab == claim
print("  d>1: U_d acts nontrivially on Z/131 so [G,G] >= Z/131 and G^ab = Z/d.")
print("  The odd part of G^ab is Z/d' with d' = odd part of d.  CONFIRMED.")

print()
print("=" * 72)
print("ITEM 6b: odd d by point counts ALONE (no pi_1 relation)")
print("=" * 72)
def tame_opts(d):
    o = [("Z/131", 130, 1)]
    for m in divisors(d):
        if m > 1:
            assert m % 2 == 1
            o.append((f"C_{m}", 130 - 130 // m, 1 + 130 // m))
    return o

for d in [1, 5, 13, 65]:
    opts = tame_opts(d)
    reach, surv = [], []
    for r in range(1, 5):
        for ch in itertools.combinations_with_replacement(opts, r):
            if sum(c[1] for c in ch) != 260:
                continue
            reach.append(tuple(c[0] for c in ch))
            fs = [c[2] for c in ch]
            for es in itertools.product(range(1, 9), repeat=r):
                need = {}
                for e in es: need[e] = need.get(e, 0) + 1
                if any(need[e] > CP[e] for e in need): continue
                if all(T[k] <= sum(f - 1 for f, e in zip(fs, es) if k % e == 0)
                       for k in range(1, 8)):
                    surv.append((tuple(c[0] for c in ch), es))
    print(f"  d={d:3d}: delta-multisets reaching 260: {reach}")
    print(f"         fibre sizes f for those: "
          f"{[[c[2] for c in ch] for r in range(1,5) for ch in itertools.combinations_with_replacement(opts,r) if sum(c[1] for c in ch)==260]}")
    print(f"         surviving point-count filter: "
          f"{surv if surv else 'NONE  -> EXCLUDED by point counts alone'}")
    assert not surv
print("\n  Only {Z/131,Z/131} reaches 260 for odd d; both f=1 so sum(f_i-1)=0,")
print("  and t_3=5>0 kills it.  pi_1 (2d) is NOT needed.  Theorem 2 CONFIRMED.")

print()
print("=" * 72)
print("ITEM 6c: is the pi_1 filter (2d) ever load-bearing?  even-d scan")
print("=" * 72)
def delta_report(m, u):
    if m == ELL: return 130
    v = Fraction(130) - Fraction(130, m) + Fraction(130 * u, m)
    assert v.denominator == 1
    return int(v)

def even_opts(d, hasse):
    o = [("Z/131", ELL, 130, 1, 0)]
    for m in divisors(d):
        if m == 1: continue
        f = 1 + 130 // m
        if m % 2:
            o.append((f"C_{m}", m, 130 - 130 // m, f, 0))
        else:
            for u in range(1, 400):
                if hasse and (2 * u) % m: continue
                dl = delta_report(m, u)
                if dl > 260: break
                o.append((f"C_{m}", m, dl, f, u))
    return o

def gcd(a, b):
    while b: a, b = b, a % b
    return a

def pi1_ok(ms, d):
    """prime-to-2 abelian relation: can the inertia generators' images in the
    odd part Z/d' of G^ab = Z/d sum to 0?"""
    dp = d
    while dp % 2 == 0: dp //= 2
    if dp == 1: return True
    gens = []
    for m in ms:
        if m == ELL:
            gens.append([0])
        else:
            mp = m
            while mp % 2 == 0: mp //= 2
            gens.append(sorted({(c * (dp // mp)) % dp
                                for c in range(1, m + 1) if gcd(c, m) == 1}))
    return any(sum(cb) % dp == 0 for cb in itertools.product(*gens))

for d in [2, 10, 26, 130]:
    for hasse in (False, True):
        for usepi1 in (False, True):
            opts = even_opts(d, hasse)
            sig = set()
            for r in range(1, 4):
                for ch in itertools.combinations_with_replacement(opts, r):
                    if sum(c[2] for c in ch) != 260: continue
                    if usepi1 and not pi1_ok([c[1] for c in ch], d): continue
                    fs = [c[3] for c in ch]
                    for es in itertools.product(range(1, 9), repeat=r):
                        need = {}
                        for e in es: need[e] = need.get(e, 0) + 1
                        if any(need[e] > CP[e] for e in need): continue
                        if all(T[k] <= sum(f - 1 for f, e in zip(fs, es) if k % e == 0)
                               for k in range(1, 8)):
                            sig.add((tuple(c[0] for c in ch),
                                     tuple(c[4] for c in ch), tuple(fs)))
                            break
            tag = f"HA={'Y' if hasse else 'N'} pi1={'Y' if usepi1 else 'N'}"
            print(f"  d={d:3d} {tag}: {len(sig)} type(s)  "
                  + "; ".join(f"{s[0]}u={s[1]}" for s in sorted(sig)))
    print()
