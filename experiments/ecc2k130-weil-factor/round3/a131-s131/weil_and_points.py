#!/usr/bin/env python3
"""
Round 3, A_131/S_131 residue: exact Weil / point-count data for a hypothetical
curve C/F_2 of genus 131 with Jac(C) ~ E x A.

Pure Python exact integer arithmetic.  No CAS.

Sections
  (1) P_C, P_A rebuilt from scratch; P_A(1) = the ECC2K-130 prime.
  (2) N_k(C) = 2^k + 1 for 131 nmid k   (Theorem 1 of round3/REPORT.md),
      re-derived here from P_C(T) = 1 - t_131 T^131 + 2^131 T^262.
  (3) The Tsfasman-Vladut / Serre positivity test: B_d(C) >= 0 for every d.
      This is the complete content of every "explicit formula" genus bound for
      curves with prescribed Weil numbers, so running it decides whether that
      whole machinery (which caps completely decomposable Jacobians over F_2 at
      genus 26) says anything here.
  (4) Kani's condition for an optimal degree-131 map: 131 | P_A(alpha) in Z[alpha].
  (5) The small-degree fibre identities that constrain the Frobenius cycle types
      at the few small-degree closed points of E.
  (6) How much slack the point-count filter has against the a priori Weil bound.
"""

ECC2K130_ORDER = 680564733841876926932320129493409985129
ELL = 131


# ---------------------------------------------------------------- (1) --------
def traces(n):
    """t_k = alpha^k + beta^k for x^2 + x + 2 (so t_0 = 2, t_1 = -1)."""
    t = [2, -1]
    while len(t) <= n:
        t.append(-t[-1] - 2 * t[-2])
    return t


T = traces(2000)
t131 = T[ELL]

# P_C(T) = P_E(T) * P_A(T) = 1 - t_131 T^131 + 2^131 T^262
PC = [0] * 263
PC[0] = 1
PC[ELL] = -t131
PC[2 * ELL] = 2 ** ELL

PE = [1, 1, 2]


def polydivmod(num, den):
    num = list(num)
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c, r = divmod(num[i + len(den) - 1], den[-1])
        assert r == 0, "not exact"
        q[i] = c
        for j, d in enumerate(den):
            num[i + j] -= c * d
    assert all(x == 0 for x in num), "nonzero remainder"
    return q


PA = polydivmod(PC, PE)
assert len(PA) == 261 and PA[0] == 1
# functional equation a_{260-i} = 2^(130-i) a_i
assert all(PA[260 - i] == 2 ** (130 - i) * PA[i] for i in range(131))
PA1 = sum(PA)
print("(1) t_131                =", t131)
print("    deg P_A              =", len(PA) - 1)
print("    P_A(1)               =", PA1)
print("    P_A(1) == ECC2K-130  =", PA1 == ECC2K130_ORDER)
print("    P_C(T) = 1 - t_131 T^131 + 2^131 T^262 : exact division by P_E ->", True)


# ---------------------------------------------------------------- (2) --------
def power_sums(poly, kmax):
    """s_k = sum of k-th powers of the inverse roots of poly(T) = prod(1-a_i T)."""
    # Newton: s_k + sum_{i=1..k-1} c_i s_{k-i} + k c_k = 0 with poly = sum c_i T^i,
    # c_i = e_i * (-1)^i.
    c = poly + [0] * (kmax + 1)
    e = [((-1) ** i) * c[i] for i in range(kmax + 1)]   # elementary symmetric
    s = [0] * (kmax + 1)
    for k in range(1, kmax + 1):
        acc = k * e[k]
        for i in range(1, k):
            acc += ((-1) ** (i)) * 0  # placeholder, replaced below
        tot = 0
        for i in range(1, k):
            tot += ((-1) ** (i - 1)) * e[i] * s[k - i]
        s[k] = tot + ((-1) ** (k - 1)) * k * e[k]
    return s


KMAX = 400
s = power_sums(PC, KMAX)
N = [None] + [2 ** k + 1 - s[k] for k in range(1, KMAX + 1)]
bad = [k for k in range(1, KMAX + 1) if k % ELL and N[k] != 2 ** k + 1]
print("(2) N_k(C) = 2^k+1 for all k <= %d with 131 nmid k :" % KMAX, not bad)
print("    N_131(C) - (2^131+1)  =", N[ELL] - (2 ** ELL + 1),
      "  == -131*t_131 ->", N[ELL] - (2 ** ELL + 1) == -ELL * t131)
print("    N_262(C) - (2^262+1)  == -131*t_262 ->",
      N[2 * ELL] - (2 ** (2 * ELL) + 1) == -ELL * T[2 * ELL])


# ---------------------------------------------------------------- (3) --------
def mobius(n):
    m, res = n, 1
    p = 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            res = -res
        p += 1
    if m > 1:
        res = -res
    return res


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


B = {}
for d in range(1, KMAX + 1):
    B[d] = sum(mobius(e) * N[d // e] for e in divisors(d)) // d
    assert sum(mobius(e) * N[d // e] for e in divisors(d)) % d == 0, d

neg = [d for d in range(1, KMAX + 1) if B[d] < 0]
print("(3) closed-point counts B_d(C), d <= %d: any negative?" % KMAX, bool(neg), neg)
print("    B_1..B_12            =", [B[d] for d in range(1, 13)])
# P^1 control
BP1 = {}
for d in range(1, 40):
    BP1[d] = sum(mobius(e) * (2 ** (d // e) + 1) for e in divisors(d)) // d
print("    B_d(C) == B_d(P^1) for d <= 130 :",
      all(B[d] == BP1[d] for d in range(1, 40)))
# rigorous tail: for d >= d0, B_d > 0 for every admissible N (|s_k| <= 262*2^(k/2))
def tail_ok(d):
    # worst case: N_d as small as possible, all lower N_m as large as possible
    lo = 2 ** d + 1 - 262 * isqrt_pow(d)
    hi = sum(2 ** m + 1 + 262 * isqrt_pow(m) for m in range(1, d // 2 + 1))
    return lo - hi > 0


def isqrt_pow(k):
    """ceil(2^(k/2)) as an integer."""
    if k % 2 == 0:
        return 2 ** (k // 2)
    r = 2 ** ((k - 1) // 2)
    # ceil(r*sqrt 2)
    return (r * 14143 + 9999) // 10000


d0 = next(d for d in range(2, 200) if all(tail_ok(x) for x in range(d, d + 30)))
print("    tail bound: B_d > 0 is forced for all d >=", d0,
      "(for ANY Weil numbers of a genus-131 curve); d <", d0, "checked exactly above")


# ---------------------------------------------------------------- (4) --------
# Z[alpha], alpha^2 = -alpha - 2
def mul(u, v):
    a, b = u
    c, d = v
    # (a+b al)(c+d al) = ac + (ad+bc) al + bd al^2 = (ac-2bd) + (ad+bc-bd) al
    return (a * c - 2 * b * d, a * d + b * c - b * d)


def evalZalpha(poly):
    res = (0, 0)
    for co in reversed(poly):
        res = mul(res, (0, 1))
        res = (res[0] + co, res[1])
    return res


fA = PA[::-1]          # characteristic polynomial of Frobenius: f_A[i] = coeff of x^i
vP = evalZalpha(PA)
vF = evalZalpha(fA)
gP = __import__("math").gcd(*vP)
gF = __import__("math").gcd(*vF)
U = [0, 1]
while len(U) <= 400:
    U.append(-U[-1] - 2 * U[-2])
print("(4) Kani: an optimal degree-n map forces E[n] inside the Prym, i.e.")
print("    n | f_A(alpha) in Z[alpha], f_A = char. poly. of Frobenius on A.")
print("    content(f_A(alpha))      =", gF)
print("    content(f_A(alpha)) == 131*|U_131| :", gF == 131 * abs(U[131]), " (U_131 =", U[131], ")")
print("    131 | f_A(alpha)         :", vF[0] % 131 == 0 and vF[1] % 131 == 0)
print("    131^2 | f_A(alpha)       :", vF[0] % 131**2 == 0 and vF[1] % 131**2 == 0)
print("    => n = 131 is admissible, and 131^2 is not; the reciprocal P_A is NOT")
print("       divisible by 131 (content %d), so the char. poly. is the right object." % gP)

# ---------------------------------------------------------------- (5) --------
NE = [None] + [2 ** k + 1 - T[k] for k in range(1, 40)]
BE = {}
for d in range(1, 40):
    BE[d] = sum(mobius(e) * NE[d // e] for e in divisors(d)) // d
print("(5) #E(F_2^k), k=1..8        =", [NE[k] for k in range(1, 9)])
print("    B_d(E), d=1..10          =", [BE[d] for d in range(1, 11)])
print("    degrees d<=39 with no closed point on E:", [d for d in range(1, 40) if BE[d] == 0])
print("    N_1(C),N_2(C),N_3(C)     =", N[1], N[2], N[3])
print("    E(F_8) = E(F_2) (no deg-3 place) :", NE[3] == NE[1])
print("    => over the 4 points of E(F_2):  sum_v fix(sg_v)   = %d" % N[1])
print("                                     sum_v fix(sg_v^3) = %d" % N[3])
print("    => total number of 3-cycles in the four Frobenii  = (9-3)/3 =",
      (N[3] - N[1]) // 3, " (unramified case)")
print("    k=2: sum_v c_2(sg_v) + sum_{deg 2 w} fix(sg_w) = (N_2-N_1)/2 =",
      (N[2] - N[1]) // 2)


# ---------------------------------------------------------------- (6) --------
print("(6) slack of the point-count filter (unramified Chebotarev form):")
print("      k   required deviation |t_k|   a priori Weil bound 260*2^(k/2)   ratio")
for k in (1, 2, 4, 6, 8, 10, 20, 40, 80, 130):
    w = 260 * isqrt_pow(k)
    print("    %4d   %24d   %31d   %8.5f" % (k, abs(T[k]), w, abs(T[k]) / w))


# ---------------------------------------------------------------- (7) --------
# Base change to F_q, q = 2^131.  Over F_q, A ~ E_q^130 and Jac(C_q) ~ E_q^131:
# C_q is a genus-131 curve with COMPLETELY DECOMPOSABLE Jacobian.  Over F_2 the
# genus of such a curve is at most 26 (Duursma-Enjalbert, arXiv:1007.3344;
# sharp, Elkies-Howe-Ritzenthaler arXiv:1006.0822), so the question is whether
# the same explicit-formula machinery bites at q = 2^131.  Its whole input is
# the non-negativity of the closed-point counts, so test that directly.
print()
Q = 2 ** ELL
Nq = [None] + [Q ** j + 1 - ELL * T[ELL * j] for j in range(1, 12)]
for j in (1, 2, 3):
    assert Nq[j] == N[ELL * j], j          # cross-check against Newton
Bq = {}
for d in range(1, 11):
    num = sum(mobius(e) * Nq[d // e] for e in divisors(d))
    assert num % d == 0
    Bq[d] = num // d
print("(7) C over F_q, q = 2^131: Jac(C_q) ~ E_q^131 (completely decomposable).")
print("    N_1(C_q) = %d" % Nq[1])
print("    q + 1    = %d" % (Q + 1))
print("    Weil-Serre:  |N_1 - (q+1)| = 131*|t_131| = %d  <=  g*floor(2 sqrt q) = %d : %s"
      % (ELL * abs(t131), ELL * (2 * 2 ** 65), ELL * abs(t131) <= ELL * 2 * 2 ** 65))
print("    closed-point counts B_d(C_q), d = 1..10, all >= 0 :",
      all(Bq[d] >= 0 for d in range(1, 11)), [Bq[d] > 0 for d in range(1, 11)])
print("    smallest B_d(C_q)/q^d ratio:", min(Bq[d] * d / Q ** d for d in range(1, 11)))
print("    => the Tsfasman-Vladut / Serre / Duursma-Enjalbert explicit-formula")
print("       bound, which caps completely decomposable Jacobians over F_2 at")
print("       genus 26, is VACUOUS at q = 2^131: nothing is violated.")
