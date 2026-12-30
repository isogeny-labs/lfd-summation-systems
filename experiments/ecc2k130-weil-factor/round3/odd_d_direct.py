#!/usr/bin/env python3
"""Independent exclusion of odd d, WITHOUT the prime-to-2 pi_1 relation.

For G = Z/131 : U_d with d odd, every inertia group in char 2 is cyclic of
ODD order (Z/131 or C_m, m | d odd), hence TAME.  So the whole cover C -> E is
tamely ramified.  Then:

  * every different delta_v = sum_i (|I_i|/|I_0|)(131 - orb) with only i=0
    nonzero, i.e. delta(Z/131)=130, delta(C_m)=130 - 130/m (m odd, m|d);
  * Riemann-Hurwitz: sum delta_v = 260.

We scan, for each odd d|130 (d in {1,5,13,65}), every multiset of these tame
differents summing to 260 and every assignment of branch-point degrees e<=8,
and apply ONLY the point-count filter from Theorem 1 (no pi_1 relation):

    for k<=7, 131 nmid k:  t_k <= sum over F_(2^k)-rational branch points (f_i-1).

If nothing survives, odd d is excluded by point counts alone.
"""
import itertools

ELL = 131
T = [2, -1]
while len(T) <= 10:
    T.append(-T[-1] - 2 * T[-2])

def divisors(n):
    return [x for x in range(1, n + 1) if n % x == 0]

CP = {1: 4, 2: 2, 3: 0, 4: 2, 5: 8, 6: 8, 7: 16, 8: 34}   # closed pts of E

def tame_inertia(d):
    opts = [("Z/131", ELL, 1, 130)]
    for m in divisors(d):
        if m > 1:
            assert m % 2 == 1, "d odd => m odd"
            opts.append((f"C_{m}", m, 1 + 130 // m, 130 - 130 // m))
    return opts

def scan(d):
    opts = tame_inertia(d)
    for r in range(1, 4):           # delta>=104 forces <=2, but check up to 3
        for choice in itertools.combinations_with_replacement(opts, r):
            if sum(o[3] for o in choice) != 260:
                continue
            fs = [o[2] for o in choice]
            for es in itertools.product(range(1, 9), repeat=r):
                need = {}
                for e in es:
                    need[e] = need.get(e, 0) + 1
                if any(e <= 8 and need[e] > CP[e] for e in need):
                    continue
                ok = True
                for k in range(1, 8):
                    if 2 ** k + 1 >= ELL:
                        continue
                    if T[k] > sum(f - 1 for f, e in zip(fs, es) if k % e == 0):
                        ok = False
                        break
                if ok:
                    return (tuple(o[0] for o in choice), es)
    return None

for d in divisors(130):
    if d % 2 == 0:
        continue
    r = scan(d)
    print(f"d={d:3d} (odd): " + ("SURVIVES " + str(r) if r else "EXCLUDED by point counts alone"))
