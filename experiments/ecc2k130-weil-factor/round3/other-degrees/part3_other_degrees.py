#!/usr/bin/env python3
"""Part 3: the remaining degrees n | 131 * 263 * p2.

Pure-Python exact integer arithmetic.  No CAS.

Standing facts used (proved in REPORT.md of this directory):

  (P1) WLOG f : C -> E is optimal, deg f = n | 131*263*p2, n > 1, n odd.
  (P2) Riemann-Hurwitz: sum_v delta_v * deg(v) = 2*131-2 = 260, for every n.
  (P3) delta_v >= n - f_v  (the i=0 term of the conductor, by Burnside),
       hence sum_v (n - f_v) <= 260.
  (P4) support bound: an inertia group I_v with orbit sizes o_1..o_{f_v}
       moves  sum_{o>=2} o <= 2*sum_{o>=2}(o-1) = 2(n-f_v) <= 2*delta_v
       points, so the TOTAL support of all inertia groups is <= 520.
  (P5) G_arith is PRIMITIVE (no block systems): blocks give an intermediate
       curve C' with Jac(C') ~ E^a x A^b, a=1, b in {0,1}; b=0 makes
       C' -> E an isogeny (excluded by optimality), b=1 makes C -> C'
       unramified of degree 1.
"""

from math import gcd, isqrt

p2 = 146505763881528721
BOUND = 131 * 263 * p2
TOTAL = 260
SUPPORT = 2 * TOTAL

print("=" * 72)
print("PART 3 -- the remaining degrees")
print("=" * 72)
print("corrected gluing bound  131*263*p2 =", BOUND)

divs = []
for a in (1, 131):
    for b in (1, 263):
        for c in (1, p2):
            divs.append(a * b * c)
divs = sorted(divs)
print("its divisors:", divs)
print("all odd:", all(d % 2 for d in divs), " squarefree by construction")
print()

# ------------------------------------------------------- affine, prime degree
def delta_affine(n, m, u):
    num = (n - 1) * (m - 1 + u)
    assert num % m == 0
    return num // m

print("-" * 72)
print("(A) Affine monodromy Z/n : U_d, n prime.")
print("    Admissible inertia: C_m (m | d, m>1, u>=1 iff m even) or Z/n.")
print("    delta = (n-1)(m-1+u)/m  and  delta(Z/n) = n-1.")
print("    m odd  >= 3 : delta >= (2/3)(n-1)")
print("    m even      : delta = (n-1)(m-1+u)/m >= (n-1)  since u >= 1")
print("    so delta_min >= (2/3)(n-1) for ANY d, and a ramified cover needs")
print("    (2/3)(n-1) <= 260, i.e. n <= 391.")
for n in (131, 263, p2):
    lb = 2 * (n - 1) // 3
    print("      n = %-20d  (2/3)(n-1) = %-20d  %s"
          % (n, lb, "<= 260 (possible)" if lb <= 260 else "> 260  -> EXCLUDED"))
print("    n = p2: every branch point would need delta >= %d >> 260."
      % (2 * (p2 - 1) // 3))
print("    An unramified cover of E is an isogeny, so g_C = 1 != 131.")
print("    VERDICT: affine monodromy at degree p2 is IMPOSSIBLE.")
print("             (131 and 263 were handled in round 3 and in Part 2.)")
print()

# ----------------------------------------------- primitivity -> O'Nan-Scott
print("-" * 72)
print("(B) Composite degrees: G is primitive (P5), so O'Nan-Scott applies.")

def is_perfect_power(n):
    for e in range(2, n.bit_length() + 1):
        r = round(n ** (1.0 / e)) if n < 2 ** 50 else None
        lo, hi = 1, 1 << ((n.bit_length() // e) + 2)
        while lo < hi:
            mid = (lo + hi) // 2
            if mid ** e < n:
                lo = mid + 1
            else:
                hi = mid
        if lo ** e == n:
            return (lo, e)
    return None

for n in [d for d in divs if d not in (1, 131, 263, p2)]:
    print("  n = %d" % n)
    print("     odd            : %s  -> no diagonal / twisted-wreath type"
          % (n % 2 == 1))
    print("       (those have degree |T|^(k-1) or |T|^k with |T| = 0 mod 4)")
    print("     prime power    : %s  -> no affine type" % False)
    print("     perfect power  : %s  -> no product action" % (is_perfect_power(n) or False))
    print("     => almost simple.")
print()

# --------------------------------------------- minimal degree / Jordan bounds
print("-" * 72)
print("(C) Minimal-degree bounds against the support bound 520.")
print("  Babai (CFSG-free): a primitive G of degree n not containing A_n has")
print("  minimal degree >= (sqrt(n)-1)/2.")
print("  Liebeck-Saxl (CFSG): minimal degree >= n/3 unless G is STANDARD,")
print("  i.e. G <= S_m wr S_r in the product action on (k-subsets of m)^r,")
print("  with (A_m)^r normal in G and n = C(m,k)^r.")
print()
print("   n                         (sqrt n -1)/2        n/3")
for n in divs[1:]:
    print("   %-24d  %-20d %-24d" % (n, (isqrt(n) - 1) // 2, n // 3))
print()
print("  Support bound: every inertia group moves <= 520 points in total,")
print("  and a nontrivial cover must have SOME nontrivial inertia.")
print("  So minimal degree of G must be <= 520.")
for n in divs[1:]:
    if n in (131, 263, p2):
        continue
    b = (isqrt(n) - 1) // 2
    print("   n = %-22d Babai bound %-22d %s"
          % (n, b, "> 520 -> G contains A_n (CFSG-free)" if b > 520
             else "<= 520 -> need Liebeck-Saxl"))
print()

# ------------------------------------------- standard groups: n = C(m,k)^r
def binom(m, k):
    r = 1
    for i in range(k):
        r = r * (m - i) // (i + 1)
    return r

def as_binomial(n):
    """all (m,k) with 2 <= k <= m/2 and C(m,k) = n."""
    out = []
    k = 2
    while binom(2 * k, k) <= n:
        lo, hi = 2 * k, 2
        while binom(hi, k) < n:
            hi *= 2
        while lo < hi:
            mid = (lo + hi) // 2
            if binom(mid, k) < n:
                lo = mid + 1
            else:
                hi = mid
        if binom(lo, k) == n:
            out.append((lo, k))
        k += 1
    return out

print("  Standard groups need n = C(m,k)^r.  r >= 2 needs n a perfect power;")
print("  all our n are squarefree > 1, so r = 1 and n = C(m,k).")
print("  k = 1 is the natural action (G contains A_n).  k >= 2:")
for n in divs[1:]:
    print("   n = %-24d C(m,k) with k>=2 :" % n, as_binomial(n) or "none")
print()

print("  Minimal degree of S_m acting on k-subsets is 2*C(m-2,k-1),")
print("  attained by a transposition.  Lower-bound proof used below:")
print("  if g != 1 moves s >= 2 of the m letters, the k-subsets it fixes are")
print("  at most C(m-s,k) + (k-subsets inside the moved part fixed by g),")
print("  so for k = 2 the support is >= C(m,2) - C(m-s,2) - s/2.")

def support_lb_2sets(m, s):
    return binom(m, 2) - binom(m - s, 2) - s // 2

for (n, (m, k)) in [(x, y) for x in divs[1:] for y in as_binomial(x)]:
    print("   n = %d = C(%d,%d):" % (n, m, k))
    if k == 2:
        vals = [(s, support_lb_2sets(m, s)) for s in range(2, 9)]
        print("     support lower bounds by s = #moved letters:", vals)
        mn = min(v for _, v in vals)
        print("     transposition support 2*C(%d,1) = %d" % (m - 2, 2 * (m - 2)))
        print("     minimal degree = %d  %s 520  -> %s"
              % (2 * (m - 2), ">" if 2 * (m - 2) > 520 else "<=",
                 "EXCLUDED (no admissible inertia)" if 2 * (m - 2) > 520
                 else "survives"))
    else:
        md = 2 * binom(m - 2, k - 1)
        print("     minimal degree 2*C(%d,%d) = %d" % (m - 2, k - 1, md))
print()

print("  General lemma: for a standard group with r=1, k>=2 the minimal degree")
print("  is 2*C(m-2,k-1).  Since C(m,k)/C(m-2,k-1) = m(m-1)/(k(m-k)) <= m")
print("  (because k(m-k) >= m-1), minimal degree <= 520 forces")
print("  C(m-2,k-1) <= 260, hence n = C(m,k) <= m*260 and m-2 <= C(m-2,k-1)")
print("  <= 260, so n <= 262*260 = %d." % (262 * 260))
for n in divs[1:]:
    if n in (131, 263, p2):
        continue
    print("   n = %-24d > %d : %s" % (n, 262 * 260, n > 262 * 260))
print()

# ---------------------------------------------------------- Theorem 5 angle
print("-" * 72)
print("(D) Theorem 5 (round 3) cross-check on imprimitive actions.")
print("  If G had a block system with b blocks, 1 < b < n, the block")
print("  stabiliser K gives C -> C' -> E with deg(C'->E) = b.")
print("  Ind_K^G 1 is a summand of Ind_H^G 1, so every constituent of")
print("  Jac(C') is a constituent of Jac(C).  Theorem 5 says the only")
print("  ramified nontrivial constituent has L = P_A, degree 260,")
print("  multiplicity 1.  Hence either")
print("    - C' -> E is unramified, so it is an isogeny of elliptic curves,")
print("      contradicting optimality of f; or")
print("    - Jac(C') ~ E x A, g_{C'} = 131, and Riemann-Hurwitz for C -> C'")
print("      gives 260 = deg(C->C')*260 + delta >= 260*deg, so deg = 1.")
print("  Same conclusion as (P5), by a second route.")
print()

# ------------------------------------------------------------- RH consistency
print("-" * 72)
print("(E) Is 'almost everywhere unramified' self-consistent?")
print("  Yes.  The base has genus 1, so Riemann-Hurwitz reads")
print("      2g_C - 2 = n*(2*1-2) + sum delta_v = sum delta_v,")
print("  with NO n on the right.  g_C = 131 therefore costs exactly 260")
print("  whatever n is: there is no Riemann-Hurwitz obstruction to huge n.")
print("  What it does force:")
print("    - at most 260 branch points;")
print("    - no totally ramified point once n > 260;")
print("    - every inertia group moves <= 520 of the n points (P4);")
print("    - the normal closure N of all inertia groups satisfies HN = G")
print("      (otherwise D/HN -> E is a connected etale cover of E, i.e. an")
print("      isogeny of degree [G:HN] > 1 through which f factors, against")
print("      optimality), so N is transitive; and G/N is a quotient of")
print("      pi_1(E), hence abelian.")
print("  For G containing A_n these are all satisfiable combinatorially, so")
print("  the obstruction at huge degree has to be arithmetic, not topological.")
print()

print("-" * 72)
print("SUMMARY TABLE")
print("-" * 72)
rows = [
    (131, "affine Z/131:U_d", "CLOSED (round 3, Theorems 2-4 + open d in {10,26,130} subcases)"),
    (131, "A_131 / S_131", "OPEN"),
    (263, "affine Z/263:U_d", "CLOSED (Part 2, two independent proofs)"),
    (263, "A_263 / S_263", "OPEN"),
    (p2, "affine Z/p2:U_d", "CLOSED (delta_min >= 2(p2-1)/3 >> 260)"),
    (p2, "A_p2 / S_p2", "OPEN"),
    (131 * 263, "imprimitive", "CLOSED (P5)"),
    (131 * 263, "affine", "CLOSED (not a prime power)"),
    (131 * 263, "standard, (m,k)=(263,2)", "CLOSED (min degree 522 > 520)"),
    (131 * 263, "A_n / S_n", "OPEN"),
    (131 * p2, "everything but A_n/S_n", "CLOSED (Babai bound %d > 520)" % ((isqrt(131 * p2) - 1) // 2)),
    (263 * p2, "everything but A_n/S_n", "CLOSED (Babai bound %d > 520)" % ((isqrt(263 * p2) - 1) // 2)),
    (BOUND, "everything but A_n/S_n", "CLOSED (Babai bound %d > 520)" % ((isqrt(BOUND) - 1) // 2)),
]
for n, what, st in rows:
    print("  n = %-23d %-26s %s" % (n, what, st))
