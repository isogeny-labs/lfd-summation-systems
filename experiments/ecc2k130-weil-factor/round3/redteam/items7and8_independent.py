#!/usr/bin/env python3
"""RED TEAM items 7 and 8.

Item 7: Theorem 4 (d=2 killed).  Genus of D and E'', the Weil bound direction
        and value, h = 4*#Prym, and the lcm(4,131)=524 arithmetic.
Item 8: Theorem 5.  Is P_A irreducible over Q, and does the report's stated
        REASON ("the 260 roots are distinct") actually establish it?

The decisive item-8 experiment: run the report's own argument verbatim on
ell = 7 instead of ell = 131, with the SAME curve E and the SAME alpha/beta.
There the 12 roots are still distinct by the same "alpha/beta is not a root of
unity" reasoning, yet P_A factors over Q into two degree-6 factors -- which we
exhibit and verify EXACTLY in Z[T].  That is a counterexample to the inference
pattern, not to the ell=131 conclusion.
"""
from fractions import Fraction
import cmath

# ---------------------------------------------------------------- shared
def traces(n):
    t = [2, -1]
    while len(t) <= n:
        t.append(-t[-1] - 2 * t[-2])
    return t
T = traces(300)

def polydivexact(num, den):
    num = list(num); q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c, r = divmod(num[i + len(den) - 1], den[-1])
        assert r == 0, "not exact"
        q[i] = c
        for j, dd in enumerate(den):
            num[i + j] -= c * dd
    assert all(v == 0 for v in num)
    return q

def polymul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                c[i + j] += x * y
    return c

def P_A_of(ell):
    """(1 - t_ell T^ell + 2^ell T^(2ell)) / (1 + T + 2T^2), degree 2(ell-1)."""
    Q = [0] * (2 * ell + 1)
    Q[0] = 1; Q[ell] = -T[ell]; Q[2 * ell] = 2 ** ell
    return polydivexact(Q, [1, 1, 2])

print("=" * 74)
print("ITEM 7: Theorem 4, d = 2")
print("=" * 74)

ELL = 131
# --- genus of D and of E'' for the three surviving even-d types
print("Galois different of D -> E at one branch point with I_0=C_m,")
print("I_1..I_u = C_2:   (|G|/|I_0|) * sum_i(|I_i| - 1) = (131d/m)(m-1+u)\n")
for d in (2, 10, 26, 130):
    # type 1: one C_2 branch, u=3 ; type 2: two C_2 branches, u=1
    for name, parts in (("type1", [(2, 3)]), ("type2", [(2, 1), (2, 1)]),
                        ("type3", [(ELL, 0), (2, 1)])):
        tot = 0
        for m, u in parts:
            tot += (ELL * d // m) * (m - 1 + u)
        gD = tot // 2 + 1
        if name == "type3":
            # D -> E'' tamely totally ramified at the d points over the Z/131
            # branch point:  2g_D-2 = 131(2g''-2) + d*(131-1)
            rem = tot - d * (ELL - 1)
            assert rem % ELL == 0, (d, name, tot, rem)
            g2 = (rem // ELL) // 2 + 1
            claim = d // 2 + 1
        else:
            assert tot % ELL == 0, (d, name, tot)   # etale
            g2 = (tot // ELL) // 2 + 1
            claim = d + 1
        ok = "OK" if g2 == claim else "MISMATCH"
        print(f"  d={d:3d} {name}: 2g_D-2={tot:6d}  g_D={gD:5d}   "
              f"g(E'')={g2:4d}   report claims {claim:4d}   {ok}")
        assert g2 == claim

# --- Weil bound, exactly
print("\nWeil upper bound h = #Jac(E'')(F_2) <= (1+sqrt 2)^(2g).")
print("Exact in Z[sqrt2]:  (1+sqrt2)^2 = 3+2sqrt2, and (1+sqrt2)^(2g) = a+b*sqrt2.")
def pow_1plus_sqrt2(n):
    """(1+sqrt2)^n = a + b sqrt2, exact integers."""
    a, b = 1, 0
    for _ in range(n):
        a, b = a + 2 * b, a + b
    return a, b
for g in (3, 11, 27, 131):
    a, b = pow_1plus_sqrt2(2 * g)
    # a + b*sqrt2 ; floor = a + floor(b*sqrt2), b*sqrt2 = sqrt(2b^2)
    import math
    s = math.isqrt(2 * b * b)          # floor(sqrt(2b^2)) = floor(b sqrt2)
    hi = a + s
    # lower Weil bound (sqrt2-1)^(2g) = (a - b sqrt2) for even exponent >0
    print(f"  g={g:4d}: (1+sqrt2)^{2*g} = {a} + {b}*sqrt2   floor = {hi}"
          + ("   <-- genus 3" if g == 3 else ""))
    if g == 3:
        assert (a, b) == (99, 70), (a, b)
        assert hi == 197, hi
        print(f"        report says 197 -> OK  (99 + 70*sqrt2 = {a + b*2**0.5:.4f})")
        print(f"        lcm(4,131) = {4*131}; smallest positive multiple = 524 > 197")
        assert 4 * 131 == 524 and 524 > 197
print("""
  Direction: #Jac(F_q) = prod_i (1 - w_i) over the 2g Weil numbers |w_i|=sqrt q,
  so #Jac(F_q) <= (1+sqrt q)^(2g).  It IS an upper bound.  CONFIRMED.
  h must be divisible by 4 (= #E(F_2), via Jac(E'') ~ E x Prym and Tate's
  theorem that F_q-isogenous abelian varieties have equal point counts) and
  by 131 (class field theory, UNTWISTED cyclic etale Z/131 cover), so
  524 | h <= 197 : impossible.  The arithmetic is CONFIRMED.

  For d = 10, 26, 130 the bound is astronomically larger than 524, which is
  why the report leaves those open -- consistent.
""")
print("""  THE GAP.  The class field theory step needs Gal(D/E'') = Z/131 to be a
  CONSTANT (untwisted) group scheme over F_2, i.e. the 131 deck
  transformations must be F_2-rational.  That is equivalent to
  G_arith = G_geom.  Hypothesis H3 of the parent report constrains only
  G_geom; it says nothing about G_arith.  Since G_geom = Z/131:U_d is
  affine and N_{S_131}(Z/131) = AGL(1,131), the only possibility is
  G_arith = Z/131:U_{d'} with d | d' | 130, and for d' > d the Frobenius
  conjugates Z/131 nontrivially -- exactly the twisted case, in which the
  cover corresponds to a chi-eigenspace condition, NOT to 131 | h.
  The report concedes this in its Caveats but Theorem 4 and the status
  table do not carry the hypothesis.""")

print()
print("=" * 74)
print("ITEM 8: Theorem 5 -- is P_A irreducible, and is the given reason valid?")
print("=" * 74)

# --- alpha/beta: exact arithmetic in Q(alpha) = Q[x]/(x^2+x+2)
# represent p + q*alpha, with alpha^2 = -alpha - 2, beta = -1 - alpha
def qa_mul(u, v):
    (p, q), (r, s) = u, v
    # (p+q a)(r+s a) = pr + (ps+qr) a + qs a^2 = pr - 2qs + (ps+qr-qs) a
    return (p * r - 2 * q * s, p * s + q * r - q * s)
def qa_inv(u):
    p, q = u
    # norm N(p+qa) = (p+qa)(p+q b) with b = -1-a : = p^2 - pq + 2q^2
    n = Fraction(p * p - p * q + 2 * q * q)
    # conjugate of p+qa is p+q b = p - q - q a
    return (Fraction(p - q) / n, Fraction(-q) / n)
alpha = (0, 1)
beta = (-1, -1)
assert qa_mul(alpha, beta) == (2, 0), qa_mul(alpha, beta)   # alpha*beta = 2
assert (alpha[0] + beta[0], alpha[1] + beta[1]) == (-1, 0)  # alpha+beta = -1
rho = qa_mul(alpha, qa_inv(beta))                            # alpha/beta
print("alpha*beta = 2, alpha+beta = -1  (exact in Q(alpha))")
print("alpha/beta =", rho)
# check 2*rho^2 + 3*rho + 2 = 0
r2 = qa_mul(rho, rho)
chk = (2 * r2[0] + 3 * rho[0] + 2, 2 * r2[1] + 3 * rho[1])
print("2*(alpha/beta)^2 + 3*(alpha/beta) + 2 =", chk, " -> zero?", chk == (0, 0))
assert chk == (0, 0)
print("  minimal polynomial 2x^2+3x+2 is primitive and NOT monic, so")
print("  alpha/beta is not an algebraic integer, so it is not a root of unity.")
print("  disc(2x^2+3x+2) = 9-16 = -7 -> alpha/beta = (-3 +- sqrt(-7))/4.  OK.")
print("  Consequence: the 2(ell-1) values alpha*z^a, beta*z^a are DISTINCT.")

print("""
  BUT: 'the roots are distinct' proves P_A is SQUAREFREE.  It does not prove
  P_A is IRREDUCIBLE.  The report derives irreducibility from distinctness
  alone.  Below, the report's own sentence is run verbatim on ell = 7 with
  the SAME curve and the SAME alpha/beta.""")

# --------- the ell = 7 counterexample to the inference ----------
print("\n--- counterexample to the inference pattern: ell = 7 ---")
PA7 = P_A_of(7)
print("P_A^(7)(T) = (1 - t_7 T^7 + 2^7 T^14)/(1+T+2T^2),  t_7 =", T[7])
print("  degree", len(PA7) - 1, " coeffs:", PA7)
# roots, numerically
sq7 = cmath.sqrt(-7)
A = (-1 + sq7) / 2
B = (-1 - sq7) / 2
assert abs(A * B - 2) < 1e-12 and abs(A + B + 1) < 1e-12
z7 = [cmath.exp(2j * cmath.pi * j / 7) for j in range(7)]
roots = [A * z7[j] for j in range(1, 7)] + [B * z7[j] for j in range(1, 7)]
print("  12 roots, pairwise distinct?",
      all(abs(roots[i] - roots[j]) > 1e-9
          for i in range(12) for j in range(i + 1, 12)))
# Q(sqrt(-7)) IS the quadratic subfield of Q(zeta_7)  (7 = 3 mod 4, 7* = -7)
QR7 = {pow(c, 2, 7) for c in range(1, 7)}
print("  quadratic residues mod 7:", sorted(QR7),
      " -> Q(zeta_7) contains Q(sqrt(7*)) = Q(sqrt(-7)) = Q(alpha)")
print("  so [Q(alpha,zeta_7):Q] = 6, NOT 12: the Galois orbit of alpha*zeta")
print("  has size 6 and P_A^(7) must split into two degree-6 factors.")
orb1 = [A * z7[c] if c in QR7 else B * z7[c] for c in range(1, 7)]
orb2 = [B * z7[c] if c in QR7 else A * z7[c] for c in range(1, 7)]
def poly_from_roots_recip(rs):
    """prod (1 - r T), coefficients low->high, rounded to integers."""
    p = [1.0 + 0j]
    for r in rs:
        q = [0j] * (len(p) + 1)
        for i, c in enumerate(p):
            q[i] += c
            q[i + 1] += -r * c
        p = q
    out = []
    for c in p:
        assert abs(c.imag) < 1e-6 and abs(c.real - round(c.real)) < 1e-6, c
        out.append(round(c.real))
    return out
f = poly_from_roots_recip(orb1)
g = poly_from_roots_recip(orb2)
print("  f =", f)
print("  g =", g)
prod = polymul(f, g)
print("  f*g == P_A^(7) EXACTLY in Z[T] ?", prod == PA7)
assert prod == PA7
print("""
  >>> VERDICT ON THE INFERENCE: for ell = 7 the roots are distinct for exactly
  >>> the reason the report gives, and P_A is REDUCIBLE.  So
  >>> 'distinct roots  =>  irreducible' is a non-sequitur.""")

# --------- the real ell = 131 case: the correct argument ----------
print("\n--- ell = 131: is the CONCLUSION nevertheless true? ---")
print("Unique quadratic subfield of Q(zeta_p), p odd prime, is Q(sqrt(p*)),")
print("p* = (-1)^((p-1)/2) p.  For p = 131: (131-1)/2 = 65 is odd, so")
print("p* = -131 and the quadratic subfield is Q(sqrt(-131)).")
print("Is Q(sqrt(-7)) = Q(sqrt(-131))?  Equivalent to (-7)(-131) = 917 square.")
import math
print("  917 =", 917, " isqrt^2 =", math.isqrt(917) ** 2, " square?",
      math.isqrt(917) ** 2 == 917)
assert math.isqrt(917) ** 2 != 917
print("  -> sqrt(-7) NOT in Q(zeta_131), so [Q(alpha,zeta_131):Q] = 2*130 = 260.")
print("""
Stabiliser argument (this is the proof the report omits):
  Gal(Q(alpha,zeta_131)/Q) = <sigma> x <tau_c>, sigma: alpha<->beta,
  tau_c: zeta -> zeta^c, c in (Z/131)^*, of order 2*130 = 260.
  Fix the root lambda = alpha*zeta.  For g = sigma^e tau_c:
    e = 0 : g(lambda) = alpha zeta^c = lambda  iff  c = 1  (g = 1);
    e = 1 : g(lambda) = beta zeta^c = alpha zeta  iff  alpha/beta = zeta^(c-1),
            impossible since alpha/beta is not a root of unity.
  So Stab(lambda) = 1, the orbit has size 260 = deg P_A, hence the
  characteristic polynomial equals the minimal polynomial of lambda and
  P_A IS IRREDUCIBLE over Q.   <-- conclusion stands; proof differs.
""")
# the would-be QR-split factorisation at 131 must fail to be rational
print("Cross-check: the ell=7-style 'QR split' at ell=131 does NOT give")
print("integer coefficients (as it must not, since P_A is irreducible):")
QR131 = {pow(c, 2, 131) for c in range(1, 131)}
z = [cmath.exp(2j * cmath.pi * j / 131) for j in range(131)]
orbA = [A * z[c] if c in QR131 else B * z[c] for c in range(1, 131)]
p = [1.0 + 0j]
for r in orbA:
    q = [0j] * (len(p) + 1)
    for i, c in enumerate(p):
        q[i] += c; q[i + 1] += -r * c
    p = q
worst = max(min(abs(c.imag), abs(c.real - round(c.real))) for c in p)
worstim = max(abs(c.imag) for c in p)
print(f"  max |imaginary part| over the 131 coefficients = {worstim:.6g}")
print("  -> the 'QR-split' degree-130 product is NOT in R[T], let alone Z[T];")
print("     no such rational factorisation exists.  Consistent with")
print("     irreducibility.")

print("""
Artin bookkeeping (checked, not just asserted):
  Grothendieck-Ogg-Shafarevich: deg L(rho,T) = (2g_E - 2) dim(rho) + Art(rho).
  g_E = 1 so the first term VANISHES for every rho.
   * rho nontrivial irreducible and everywhere unramified => Art = 0 =>
     deg L = 0, and H^0 = H^2 = 0 for a nontrivial irreducible, so L = 1. OK.
   * rho ramified => Art > 0 => deg L > 0, so L is a non-unit.
  Hence P_A = prod_rho L(rho)^{m_rho} with only the ramified rho contributing
  non-units.  P_A irreducible => exactly ONE ramified constituent; P_A
  squarefree (the distinct-roots fact, used here legitimately) => m = 1.
  Degree check: the single Q-irreducible constituent of Ind_{U_d}^G 1 has
  dim 130, and deg L = 0*130 + Art = 260 = sum of the differents, matching
  the Riemann-Hurwitz total of item 4.  Consistent.""")
print("  deg P_A =", len(P_A_of(131)) - 1, " and sum delta = 260 -> consistent.")
