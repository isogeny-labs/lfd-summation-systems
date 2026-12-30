#!/usr/bin/env python3
"""Part 2: degree n = 263 covers C -> E with Jac(C) ~ E x A.

Pure-Python exact integer arithmetic.  No CAS.

Conventions follow round3/REPORT.md.  g_C = 131, g_E = 1, so
Riemann-Hurwitz on C -> E reads

    2*131 - 2 = 260 = n*(2*1-2) + sum_v delta_v * deg(v)
              =>  sum_v delta_v * deg(v) = 260

for every degree n.  The different exponent delta_v of the degree-n
(non-Galois) cover at v is the Artin conductor of the permutation
character of the inertia at v:

    delta = sum_{i>=0} (1/|I_0|) * ( n*|I_i| - sum_{s in I_i} fix(s) ).

The i = 0 term is n - (#orbits of I_0) = n - f_v   (Burnside), so
delta_v >= n - f_v always.
"""

from itertools import combinations_with_replacement
from math import gcd

# ------------------------------------------------------------------ E data
def lucas_t(n):
    t = [2, -1]
    for k in range(1, n):
        t.append(-t[k] - 2 * t[k - 1])
    return t

T = lucas_t(40)
NE = [None] + [2 ** k + 1 - T[k] for k in range(1, 20)]   # #E(F_{2^k})
print("=" * 72)
print("PART 2 -- degree 263")
print("=" * 72)
print("t_k   , k=1..8 :", T[1:9])
print("#E(F_2^k), k=1..8 :", NE[1:9])
print("required N_k(C) = 2^k+1 (Theorem 1, 131 nmid k):",
      [2 ** k + 1 for k in range(1, 9)])
print()

# ------------------------------------------- transitive groups of degree 263
# Burnside: a transitive group of prime degree p is 2-transitive or
# solvable (<= AGL(1,p)).  CFSG lists the 2-transitive groups of prime
# degree p as: affine, A_p, S_p, PSL_d(q) with p = (q^d-1)/(q-1),
# PSL_2(11) and M_11 (p=11), M_23 (p=23).
def prime_powers(limit):
    out = []
    for q in range(2, limit):
        n, p = q, None
        for r in range(2, int(q ** 0.5) + 1):
            if q % r == 0:
                p = r
                break
        if p is None:
            out.append(q)                      # q prime
            continue
        m = q
        while m % p == 0:
            m //= p
        if m == 1:
            out.append(q)                      # q = p^a
    return out

P = 263
hits = []
for q in prime_powers(300):
    d, val = 2, q + 1
    while val <= P:
        if val == P:
            hits.append((q, d))
        d += 1
        val = (q ** d - 1) // (q - 1)
print("263 = (q^d-1)/(q-1) with d>=2 and q a prime power <300 :", hits or "NONE")
print("263 is not 11 and not 23 -> no PSL_2(11), M_11, M_23.")
print("=> transitive degree-263 groups: Z/263 : U_d (d | 262 = 2*131), A_263, S_263.")
print()

# ------------------------------------------------------ the conductor formula
def delta_affine(n, m, u):
    """Inertia C_m inside a point stabiliser of Z/n : U_d, wild breaks
    I_1 = ... = I_u = C_2 (u = 0 iff m odd).  Returns the different exponent.
    Derivation (see docstring): delta = (n-1)*(m-1+u)/m."""
    num = (n - 1) * (m - 1 + u)
    assert num % m == 0, (n, m, u)
    return num // m

def delta_translations(n):
    """Inertia the full translation group Z/n (tame, n odd): delta = n-1."""
    return n - 1

# regression check against round3/REPORT.md (degree 131)
assert delta_affine(131, 1, 0) == 0
assert delta_translations(131) == 130
chk = {(m, u): delta_affine(131, m, u) for m in (2, 5, 10, 13, 26, 65, 130)
       for u in range(0, 4) if (m % 2 == 1) == (u == 0)}
print("regression, degree 131 (round 3 formula delta = 130 - 130/m + 130u/m):")
print("  (m,u)->delta :", {k: v for k, v in sorted(chk.items())})
assert delta_affine(131, 5, 0) == 104 and delta_affine(131, 10, 3) == 156
assert delta_affine(131, 2, 3) == 260 and delta_affine(131, 2, 1) == 130
print("  matches Theorem 3 inputs (104, 156, 260, 130).  OK")
print()

# ---------------------------------------------------- admissible inertia, n=263
N = 263
TOTAL = 260
print("Admissible inertia subgroups of G = Z/263 : U_d  (d | 262):")
print("  A subgroup either contains Z/263 or (Schur-Zassenhaus) is conjugate")
print("  into U_d, hence cyclic C_m with m | d.")
print("  In char 2 inertia is P : C with P a *normal* 2-subgroup and C cyclic.")
print("  Z/263 : C_m with m > 1 has O_2 = 1 and is non-cyclic  -> inadmissible.")
print("  So: C_m (m | d) and the full Z/263 (tame, cyclic).")
print()

rows = []
for d in (1, 2, 131, 262):
    opts = []
    for m in (1, 2, 131, 262):
        if d % m:
            continue
        if m == 1:
            continue
        if m % 2 == 1:
            us = [0]
        else:
            us = list(range(1, 400))
        for u in us:
            dl = delta_affine(N, m, u)
            if dl > TOTAL:
                break
            f = 1 + (N - 1) // m
            opts.append(("C_%d,u=%d" % (m, u), dl, f))
    dl = delta_translations(N)
    if dl <= TOTAL:
        opts.append(("Z/263", dl, 1))
    rows.append((d, opts))

for d, opts in rows:
    print("d = %-4d admissible branch types with delta <= 260:" % d,
          opts if opts else "NONE")
print()
print("Full delta table (all admissible types, any size):")
for m in (2, 131, 262):
    for u in ([0] if m % 2 else [1, 2, 3]):
        print("   C_%-4d u=%d  delta = %6d   fibre size f = %d"
              % (m, u, delta_affine(N, m, u), 1 + (N - 1) // m))
print("   Z/263       delta = %6d   fibre size f = 1" % delta_translations(N))
print()

# ------------------------------------------------------- exhaustive RH search
print("Exhaustive search: multisets of branch points with sum delta*deg(v) = 260.")
solutions = {}
for d, opts in rows:
    sols = []
    # at most 260 branch points, but min positive delta is 260 for d in {131,262}
    # and 262 otherwise, so at most one.  Search up to 3 anyway.
    pool = [(nm, dl, f) for (nm, dl, f) in opts if dl > 0]
    for r in range(1, 4):
        for combo in combinations_with_replacement(pool, r):
            s = sum(c[1] for c in combo)
            if s == TOTAL:
                sols.append(combo)
            # deg(v) >= 2 variants
            for degs in range(2, 5):
                pass
    # also allow deg(v) > 1 weights
    for r in range(1, 3):
        for combo in combinations_with_replacement(pool, r):
            for w in range(2, 5):
                if sum(c[1] for c in combo) * w == TOTAL:
                    sols.append(tuple(list(combo) + [("deg=%d" % w,)]))
    solutions[d] = sols
    print("  d = %-4d : %s" % (d, sols if sols else "NO ramification configuration"))
print()

# ------------------------------------------------------------- the 260 < 263 bite
print("260 < 263 = n.  Since delta_v >= n - f_v, every branch point has")
print("f_v >= 263 - 260 = 3 : NO point of a degree-263 cover of E with g_C=131")
print("is totally ramified, for ANY monodromy group.  In the affine case this")
print("alone kills inertia Z/263 (f=1).")
print()

# ------------------------------------------------- filter: prime-to-2 pi_1
print("Filter A (prime-to-2 fundamental group).")
print("  One branch point v, inertia generator sigma with [a,b]*sigma = 1 in")
print("  pi_1^{(2')}(E - v); abelianising, the image of sigma in the prime-to-2")
print("  part of G^ab must be trivial.")
for d in (131, 262):
    print("  d = %d : [G,G] = Z/263 (U_d abelian, acts faithfully), G^ab = Z/%d,"
          % (d, d))
    print("          prime-to-2 part Z/131; sigma has order 131 in U_d, so its")
    print("          image has order 131 != 1.  CONTRADICTION.")
print()

# ------------------------------------------------- filter: point counts
print("Filter B (Theorem 1 point counts).")
print("  Surviving configuration: one branch point, inertia C_131, delta=260,")
print("  fibre {e=1, e=131, e=131} so f = 3 rational-at-most points above it.")
print("  delta = 260 and sum delta*deg(v) = 260 force deg(v) = 1: the branch")
print("  point is F_2-rational, hence F_8-rational.")
print("  fix(g) in {0,1,263} for g in Z/263 : U_d, and 263 > 2^k+1 for k <= 8,")
print("  so an unramified F_{2^k}-point of E carries at most 1 point of C.")
for k in (1, 2, 3, 4):
    bound = (NE[k] - 1) * 1 + 3
    print("    k=%d: #E(F_2^%d) = %2d  ->  N_%d(C) <= (%d-1)*1 + 3 = %2d ; required %d  %s"
          % (k, k, NE[k], k, NE[k], bound, 2 ** k + 1,
             "OK" if bound >= 2 ** k + 1 else "CONTRADICTION"))
print()
print("  k = 3 is the kill: #E(F_8) = 4 (E has no closed point of degree 3),")
print("  so N_3(C) <= 3*1 + 3 = 6, while Theorem 1 forces N_3(C) = 9.")
print()

print("Filter C (Hasse-Arf): the only surviving inertia C_131 is tame (131 odd),")
print("  so there is no wild break and Hasse-Arf is vacuous at degree 263.")
print()
print("VERDICT per d:")
print("  d = 1   : no admissible delta <= 260 at all (min 262)  -> excluded")
print("  d = 2   : no admissible delta <= 260 at all (min 262)  -> excluded")
print("  d = 131 : unique config (C_131, delta=260) -> killed twice (A and B)")
print("  d = 262 : unique config (C_131, delta=260) -> killed twice (A and B)")
print("  A_263 / S_263 : untouched (fix is unconstrained); OPEN")
