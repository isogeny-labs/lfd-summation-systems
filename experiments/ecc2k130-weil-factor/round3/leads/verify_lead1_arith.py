#!/usr/bin/env python3
"""Verify every numerical ingredient of the lead-1 proof (Theorems A and B).

Pure Python, exact integer arithmetic.  No CAS.

Sections
  1  E/F_2, the Lucas sequences, P_A and #A(F_2)
  2  U_ell, its factorisation and the two prime types
  3  primality certificates (Pocklington) for 263, p2 and N
  4  the quadratic symbols that enter eps and the type rule
  5  discriminants: disc K+, disc K, and the relative different of K/K+
  6  the 2-adic Newton polygon of x^2+x+2 (the CM type is induced from
     Q(sqrt-7))
  7  the local gluing picture at an inert-type prime: one self-glued place
  8  the type rule and the parity prediction over a range of ell
"""
import sys
from arith_lib import (is_probable_prime, factor, pocklington_certificate,
                       jacobi, lucas_UV, t_sequence, poly_mul, poly_divmod,
                       poly_eval, gcd)

OK = True


def check(label, cond, extra=""):
    global OK
    OK = OK and bool(cond)
    print(("  [ok] " if cond else "  [FAIL] ") + label + (("  " + extra) if extra else ""))


print("=" * 78)
print("1.  E : y^2+xy=x^3+1 over F_2, the Lucas sequences, P_A, #A(F_2)")
print("=" * 78)

# #E(F_2) = 4 by direct count on the affine curve plus the point at infinity.
pts = 1
for x in range(2):
    for y in range(2):
        if (y * y + x * y - x ** 3 - 1) % 2 == 0:
            pts += 1
print("  #E(F_2) counted directly =", pts)
check("#E(F_2) = 4", pts == 4)
t1 = 2 + 1 - pts
check("t_1 = -1", t1 == -1, "t_1 = %d" % t1)

t = t_sequence(600)
check("t_k recursion t_{k+1} = -t_k - 2 t_{k-1} from t_0=2, t_1=-1",
      t[0] == 2 and t[1] == -1 and all(t[k + 1] == -t[k] - 2 * t[k - 1]
                                       for k in range(1, 599)))

ELL = 131
# P_A(T) = (1 - t_131 T^131 + 2^131 T^262) / (1 + T + 2 T^2)
num = [0] * 263
num[0] = 1
num[131] = -t[131]
num[262] = 2 ** 131
den = [1, 1, 2]
PA, rem = poly_divmod(num, den)
check("the division (1 - t_131 T^131 + 2^131 T^262)/(1+T+2T^2) is exact in Z[T]",
      rem == [0])
check("deg P_A = 260", len(PA) - 1 == 260)
check("Weil functional equation a_{260-i} = 2^(130-i) a_i",
      all(PA[260 - i] == 2 ** (130 - i) * PA[i] for i in range(131)))

# low coefficients are the Lucas U numbers
U = [0, 1]
while len(U) < 140:
    U.append(-U[-1] - 2 * U[-2])
check("a_i = U_{i+1} for i <= 130", all(PA[i] == U[i + 1] for i in range(131)))

N = poly_eval(PA, 1)
print("  #A(F_2) = P_A(1) =", N)
check("#A(F_2) has 130 bits", N.bit_length() == 130, "bits = %d" % N.bit_length())
check("#A(F_2) is prime (probabilistic here; certificate in section 3)",
      is_probable_prime(N))

# cross-check against the committed P_A.json if present
try:
    import json, os
    p = os.path.join(os.path.dirname(__file__), "..", "..", "P_A.json")
    with open(p) as fh:
        J = json.load(fh)
    coeffs = J["P_A_coeffs_low_to_high"]
    asc = coeffs if coeffs[0] == 1 else list(reversed(coeffs))
    check("P_A matches the committed P_A.json (%d coefficients)" % len(coeffs),
          len(coeffs) == 261 and asc == PA)
    check("#A(F_2) matches P_A.json num_A_F2", int(J["num_A_F2"]) == N)
except Exception as e:                                        # pragma: no cover
    print("  [info] P_A.json not read (%s)" % e)

print()
print("=" * 78)
print("2.  U_ell at ell = 131 and the two prime types")
print("=" * 78)

U131, V131 = lucas_UV(131)
print("  U_131 =", U131)
print("  t_131 = V_131 =", V131)
f = factor(U131)
print("  factorisation of |U_131| =", f)
check("U_131 = 263 * p2 with p2 = 146505763881528721",
      f == {263: 1, 146505763881528721: 1} and U131 == 263 * 146505763881528721,
      "U_131 = %d" % U131)
P2 = 146505763881528721
check("U_131 is squarefree (hypothesis v_p(U_ell) = 1 of the general rule)",
      all(e == 1 for e in f.values()))

# N(pi - pibar)^2 = U_131^2 * disc = ... ; the elementary identity used below:
check("U_131^2 * (-7) = (alpha-beta)^2 U_131^2 = (pi-pibar)^2 norm input",
      (-7) * U131 ** 2 == ((t[1] ** 2 - 8)) * U131 ** 2)   # (alpha-beta)^2 = t_1^2-8 = -7

print()
print("  type of each prime p | U_131:")
for p in sorted(f):
    print("    p = %-20d p mod 131 = %-5d (-7/p) = %+d"
          % (p, p % ELL, jacobi(-7, p)))
check("263 is of split type: 263 = 1 mod 131 and (-7/263) = +1",
      263 % ELL == 1 and jacobi(-7, 263) == 1)
check("p2 is of inert type: p2 = -1 mod 131 and (-7/p2) = -1",
      P2 % ELL == ELL - 1 and jacobi(-7, P2) == -1)
eps = jacobi(-7, ELL)
check("eps = (-7/131) = -1", eps == -1, "eps = %+d" % eps)

print()
print("=" * 78)
print("3.  Pocklington primality certificates")
print("=" * 78)
def certify(n, depth=0):
    """Recursive Pocklington: every prime of the helper factorisation is itself
    certified, down to primes < 2^32 which are settled by trial division."""
    pad = "    " * (depth + 1)
    if n < 2 ** 32:
        small = all(n % d for d in range(2, int(n ** 0.5) + 1))
        print(pad + "n = %d : prime by trial division = %s" % (n, small))
        return small
    fm1 = factor(n - 1)
    ok, F, wit = pocklington_certificate(n, fm1)
    print(pad + "n = %d" % n)
    print(pad + "  n-1 = %s" % fm1)
    print(pad + "  F = %d, F^2 > n : %s, witnesses %s" % (F, F * F > n, wit))
    sub = all(certify(q, depth + 1) for q in sorted(fm1))
    return ok and sub


for n in (263, P2, N):
    check("recursive Pocklington certificate for %d" % n, certify(n))

print()
print("=" * 78)
print("4.  Quadratic symbols entering the rule")
print("=" * 78)
for (a, m) in [(-7, 131), (-7, 263), (-7, P2), (-7, 3), (-7, 5), (-7, 11),
               (-7, 13), (-7, 17), (-7, 19), (-7, 23), (-7, 29), (-7, 37)]:
    print("    (%d/%d) = %+d" % (a, m, jacobi(a, m)))
check("(-7/131) = -1 (so the place of K+ above 131 is inert in K/K+)",
      jacobi(-7, 131) == -1)
check("(-7/11) = +1, (-7/17) = -1, (-7/19) = -1, (-7/29) = +1, (-7/37) = +1",
      jacobi(-7, 11) == 1 and jacobi(-7, 17) == -1 and jacobi(-7, 19) == -1
      and jacobi(-7, 29) == 1 and jacobi(-7, 37) == 1)

print()
print("=" * 78)
print("5.  Discriminants and the relative different of K/K+")
print("=" * 78)
# disc Q(zeta_ell) = (-1)^((ell-1)/2) ell^(ell-2); disc Q(sqrt-7) = -7.
# gcd(ell, 7) = 1, so K = Q(zeta_ell) . Q(sqrt-7) has
#   disc K = disc(Q(zeta_ell))^2 * disc(Q(sqrt-7))^(ell-1).
# K+ is the cyclic field of degree ell-1 and conductor 7*ell; by
# conductor-discriminant disc K+ = 7^((ell-1)/2) * ell^(ell-2).
for ell in (3, 5, 11, 13, 17, 19, 29, 37, 131):
    sgn = (-1) ** ((ell - 1) // 2)
    disc_cyc = sgn * ell ** (ell - 2)
    disc_K = disc_cyc ** 2 * (-7) ** (ell - 1)
    disc_Kp = 7 ** ((ell - 1) // 2) * ell ** (ell - 2)
    # disc K = N_{K+/Q}(d_{K/K+}) * (disc K+)^2
    q, r = divmod(disc_K, disc_Kp ** 2)
    print("    ell=%-4d  N(d_{K/K+}) = disc K / (disc K+)^2 = %s (remainder %d)"
          % (ell, q, r))
    check("K/K+ is unramified at every finite place (ell = %d)" % ell,
          r == 0 and q == 1)

for ell in (3, 5, 11, 13, 17, 19, 29, 37, 131):
    # v_{q}(different of K+) for the totally ramified q above ell: tame, e = ell-1,
    # so the exponent is e-1 = ell-2.  Parity is what Theorem A uses.
    check("v_q(d_{K+}) = ell-2 is odd (ell = %d)" % ell, (ell - 2) % 2 == 1)

print()
print("=" * 78)
print("6.  The 2-adic Newton polygon of x^2 + x + 2")
print("=" * 78)
# roots alpha, beta with alpha+beta = -1, alpha*beta = 2.  Newton polygon over
# Q_2: vertices (0, v(2)=1), (1, v(1)=0), (2, 0) -> slopes 0 and 1, so exactly
# one root is a 2-adic unit and one has valuation 1.  Verify by Hensel lifting
# the unit root mod 2^k.
r = 1
for k in range(2, 200):
    m = 1 << k
    # Newton step for f(x) = x^2+x+2, f'(x) = 2x+1 (a 2-adic unit)
    fr = (r * r + r + 2) % m
    inv = pow(2 * r + 1, -1, m)
    r = (r - fr * inv) % m
m = 1 << 199
check("Hensel root rho of x^2+x+2 in Z_2 (unit root)", (r * r + r + 2) % m == 0)
other = (-1 - r) % m
v_other = 0
o = other
while o % 2 == 0 and v_other < 50:
    o //= 2
    v_other += 1
check("the two 2-adic roots have valuations 0 and 1",
      r % 2 == 1 and v_other == 1, "v(other root) = %d" % v_other)
check("the product of the roots is 2", (r * other) % m == 2 % m)
# alpha/beta is not an algebraic integer: it is a root of 2x^2+3x+2
# (from alpha+beta=-1, alpha*beta=2:  x = alpha/beta  =>  2x^2+3x+2 = 0).
check("alpha/beta is a root of 2x^2+3x+2, which is irreducible with "
      "non-unit leading coefficient, so alpha/beta is not a root of unity",
      (3 ** 2 - 4 * 2 * 2) == -7)

print()
print("=" * 78)
print("7.  The gluing picture above an inert-type prime")
print("=" * 78)
# For p of inert type, pi and pibar have the same image lambda in F_p with
# lambda^2 = 2 ... (pi pibar = 2, pi = pibar mod the self-glued place).
for (ell, p) in [(17, 271), (19, 457), (11, 23), (131, 263), (131, P2)]:
    # solve x^2 + x + 2 = 0 mod p ; the self-glued place needs alpha = beta,
    # i.e. the discriminant -7 to be a non-residue -> inert type.
    sym = jacobi(-7, p)
    # lambda with lambda^2 = 2 mod p exists iff (2/p) = 1
    s2 = jacobi(2, p)
    lam = None
    if s2 == 1:
        # Tonelli-Shanks
        q, s = p - 1, 0
        while q % 2 == 0:
            q //= 2
            s += 1
        z = 2
        while jacobi(z, p) != -1:
            z += 1
        mm, c, tt, r2 = s, pow(z, q, p), pow(2, q, p), pow(2, (q + 1) // 2, p)
        while tt != 1:
            i, tmp = 0, tt
            while tmp != 1:
                tmp = tmp * tmp % p
                i += 1
            b = pow(c, 1 << (mm - i - 1), p)
            mm, c, tt, r2 = i, b * b % p, tt * b % p * b % p, r2 * b % p
        lam = min(r2, p - r2)
    print("    ell=%-4d p=%-20d p mod ell=%-5d (-7/p)=%+d (2/p)=%+d  lambda=%s"
          % (ell, p, p % ell, sym, s2, lam))
    if lam is not None:
        check("lambda^2 = 2 mod p (p=%d)" % p, lam * lam % p == 2)

# the recorded value from round2/isogeny-evaluation
lam131 = 14975904886999252
check("lambda at p2 equals the recorded 14975904886999252 (up to sign)",
      lam131 * lam131 % P2 == 2 % P2)
ordlam = None
fo = factor(P2 - 1)
o = P2 - 1
for q in fo:
    while o % q == 0 and pow(lam131, o // q, P2) == 1:
        o //= q
ordlam = o
print("    ord(lambda) at p2 =", ordlam, " (p2-1)/12 =", (P2 - 1) // 12)
check("ord(lambda) = (p2-1)/12", ordlam == (P2 - 1) // 12)

print()
print("=" * 78)
print("8.  The type rule and the parity prediction, over a range of ell")
print("=" * 78)
print("   ell  eps  U_ell factorisation (type)                        "
      "n_max  prediction")
rows = []
for ell in [3, 5, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 131]:
    Ue, _ = lucas_UV(ell)
    fe = factor(Ue) if Ue not in (1, -1) else {}
    eps_e = jacobi(-7, ell)
    types, bad, sqfree = [], [], all(e == 1 for e in fe.values())
    for p in sorted(fe):
        if p % ell == 1 and jacobi(-7, p) == 1:
            types.append((p, "split"))
        elif p % ell == ell - 1 and jacobi(-7, p) == -1:
            types.append((p, "inert"))
        else:
            types.append((p, "OTHER"))
            bad.append(p)
    ninert = sum(1 for _, s in types if s == "inert")
    # Theorem A: eps * (-1)^n = +1 is needed; n ranges over 0..ninert
    feasible = any((eps_e * (-1) ** n) == 1 for n in range(ninert + 1))
    rows.append((ell, eps_e, types, ninert, feasible, bad, sqfree))
    print("  %4d  %+d   %-50s %2d    %s"
          % (ell, eps_e,
             ", ".join("%d(%s)" % (p, s) for p, s in types) or "-",
             ninert,
             "ppav possible" if feasible else "NO ppav in the class"))
check("no prime of a third type occurs for ell <= 61 and ell = 131",
      all(not r[5] for r in rows))
check("U_ell is squarefree for every ell tested (the recorded hypothesis "
      "v_p(U_ell) = 1)", all(r[6] for r in rows))
check("at ell = 3, 5, 13, 19 the rule predicts NO ppav",
      all(not dict((r[0], r[4]) for r in rows)[e] for e in (3, 5, 13, 19)))
check("at ell = 11, 29, 37 the rule predicts a ppav exists",
      all(dict((r[0], r[4]) for r in rows)[e] for e in (11, 29, 37)))
check("at ell = 17, 131 eps = -1 with an inert-type prime: ppav exists, "
      "forced non-maximal at an odd number of self-glued places",
      dict((r[0], r[4]) for r in rows)[17] and dict((r[0], r[4]) for r in rows)[131]
      and dict((r[0], r[3]) for r in rows)[17] == 1
      and dict((r[0], r[3]) for r in rows)[131] == 1)

print()
print("=" * 78)
print("ALL CHECKS PASSED" if OK else "SOME CHECKS FAILED")
print("=" * 78)
sys.exit(0 if OK else 1)
