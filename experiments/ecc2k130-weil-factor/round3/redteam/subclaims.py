#!/usr/bin/env python3
"""RED TEAM: two precise sub-claims of Theorem 3 / section 2e.

(i)  "in every case the C_2 branch point is F_2-rational"  -- for type 2 there
     are TWO C_2 branch points; must BOTH be rational, or only one?
(ii) "(2f) kills exactly the d = 10 configuration"  -- which configurations
     does Hasse-Arf actually remove, over all even d?
(iii) "a configuration with no F_2-rational branch point cannot satisfy
      k = 3, 4, 7 at once" -- is k=3 alone already enough?
"""
import itertools
from fractions import Fraction

ELL = 131
T = [2, -1]
while len(T) <= 12:
    T.append(-T[-1] - 2 * T[-2])

def divisors(n):
    return [x for x in range(1, n + 1) if n % x == 0]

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
print("closed points of E by degree:", CP, "  t_1..t_10:", T[1:11])

def delta(m, u):
    if m == ELL: return 130
    v = Fraction(130) - Fraction(130, m) + Fraction(130 * u, m)
    assert v.denominator == 1
    return int(v)

def opts(d, hasse):
    o = [("Z/131", ELL, 130, 1, 0)]
    for m in divisors(d):
        if m == 1: continue
        f = 1 + 130 // m
        if m % 2:
            o.append((f"C_{m}", m, 130 - 130 // m, f, 0))
        else:
            for u in range(1, 400):
                if hasse and (2 * u) % m: continue
                dl = delta(m, u)
                if dl > 260: break
                o.append((f"C_{m}", m, dl, f, u))
    return o

def pc_ok(fs, es):
    return all(T[k] <= sum(f - 1 for f, e in zip(fs, es) if k % e == 0)
               for k in range(1, 8))

print("\n" + "=" * 70)
print("(iii) is k=3 alone enough to force an F_2-rational branch point?")
print("=" * 70)
print("branch point of degree e is F_2^k-rational iff e | k.")
print("for k=3: e must divide 3, so e in {1,3}; E has", CP[3], "degree-3 points.")
print("so with no degree-1 branch point, sum(f_i-1) over e|3 is 0, while")
print("t_3 =", T[3], "> 0  ->  k=3 ALONE forces a rational branch point.")
print("The report's 'cannot satisfy k=3,4,7 at once' is therefore weaker than")
print("what is true (k=3 by itself does it); the conclusion is correct.")

print("\n" + "=" * 70)
print("(i) which branch-degree assignments survive, per surviving type?")
print("=" * 70)
for d in (2, 10, 26, 130):
    O = opts(d, True)
    seen = {}
    for r in (1, 2, 3):
        for ch in itertools.combinations_with_replacement(O, r):
            if sum(c[2] for c in ch) != 260: continue
            fs = [c[3] for c in ch]
            good = []
            for es in itertools.product(range(1, 9), repeat=r):
                need = {}
                for e in es: need[e] = need.get(e, 0) + 1
                if any(need[e] > CP[e] for e in need): continue
                if pc_ok(fs, es):
                    good.append(es)
            if good:
                key = (tuple(c[0] for c in ch), tuple(c[4] for c in ch))
                seen.setdefault(key, []).extend(good)
    print(f"\n  d = {d}")
    for key, good in sorted(seen.items()):
        degsets = sorted(set(good))
        # how many of the branch points are forced to be degree 1?
        nb = len(key[0])
        forced = [i for i in range(nb)
                  if all(es[i] == 1 for es in degsets)]
        atleast1 = all(1 in es for es in degsets)
        print(f"    inertia {key[0]} breaks {key[1]}")
        print(f"       admissible branch-degree tuples: "
              f"{degsets[:8]}{' ...' if len(degsets) > 8 else ''}  "
              f"({len(degsets)} total)")
        print(f"       branch points FORCED to be F_2-rational (index): {forced}")
        print(f"       at least one F_2-rational in every case: {atleast1}")

print("\n" + "=" * 70)
print("(ii) exactly which configurations does Hasse-Arf (2f) remove?")
print("=" * 70)
def survivors(d, hasse):
    O = opts(d, hasse)
    out = set()
    for r in (1, 2, 3):
        for ch in itertools.combinations_with_replacement(O, r):
            if sum(c[2] for c in ch) != 260: continue
            fs = [c[3] for c in ch]
            for es in itertools.product(range(1, 9), repeat=r):
                need = {}
                for e in es: need[e] = need.get(e, 0) + 1
                if any(need[e] > CP[e] for e in need): continue
                if pc_ok(fs, es):
                    out.add((tuple(c[0] for c in ch), tuple(c[4] for c in ch)))
                    break
    return out

for d in (2, 10, 26, 130):
    a, b = survivors(d, False), survivors(d, True)
    killed = sorted(a - b)
    print(f"  d={d:3d}: {len(a)} -> {len(b)} types; Hasse-Arf removes "
          f"{len(killed)}: {killed}")
print("""
  So (2f) removes configurations at d = 10, d = 26 AND d = 130, not only
  'exactly the d = 10 configuration'.  It removes nothing at d = 2.
  (The removed types are precisely those using inertia C_10, C_26 or C_130
  with a break u that is not a multiple of m/2.)""")

print("\n" + "=" * 70)
print("is the pi_1 filter (2d) load-bearing ANYWHERE?")
print("=" * 70)
print("  from item6_independent.py: with Hasse-Arf on, the survivor set is")
print("  the same 3 types for every even d whether or not (2d) is applied;")
print("  and odd d is excluded by Riemann-Hurwitz + point counts alone.")
print("  -> (2d) is redundant in the final result.")

print("\n" + "=" * 70)
print("why k >= 8 cannot be used (report caveat), checked")
print("=" * 70)
for k in range(1, 13):
    split = "fibre CAN split completely" if 2 ** k + 1 >= ELL else "cannot split"
    print(f"  k={k:3d}: 2^k+1 = {2**k+1:6d}  t_k = {T[k]:5d}   {split}")
print("  k>=8 allows 131 <= 2^k+1, so the 'at most 1 rational point per")
print("  unramified rational fibre' step fails; the report is right to stop")
print("  at k=7.  Note t_10 = 57 > 0 is a constraint that is therefore LEFT")
print("  UNUSED -- a missed strengthening, not an error.")
