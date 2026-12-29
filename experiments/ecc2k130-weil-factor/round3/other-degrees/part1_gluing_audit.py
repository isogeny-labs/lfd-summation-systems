#!/usr/bin/env python3
"""Part 1: audit of the gluing-degree constraint  n | 131 * 263 * p2.

Pure-Python exact integer arithmetic.  No CAS.

E : y^2 + xy = x^3 + 1 over F_2, #E(F_2) = 4, t_1 = -1.
Frobenius char poly  f_E(x) = x^2 + x + 2,  roots alpha, beta,
alpha + beta = -1, alpha*beta = 2.  K = Q(sqrt(-7)), O_K = Z[alpha].

A = the 130-dimensional simple ordinary factor of Res_{F_2^131/F_2}(E);
f_A(x) = (x^262 - t_131 x^131 + 2^131) / (x^2 + x + 2)   (exact in Z[x]).

Two *different* invariants are computed and compared:

  (R)  the reduced resultant  Res_red(f_E, f_A)
         = positive generator of  (f_E, f_A) Z[x]  cap  Z
         = positive generator of  (f_A(alpha)) O_K cap Z.
       This is the Howe-Zhu bound: it kills A cap B inside any ambient
       abelian variety.

  (D)  the largest rational integer n with  n | f_A(alpha)  in O_K,
       i.e.  f_A(alpha) / n  in O_K.
       This is the Kani bound: f_A(pi) kills E cap P = E[n], and an
       endomorphism of E killing E[n] lies in n*End(E) = n*O_K.

(D) is what the gluing constraint needs; (R) is strictly weaker here.
"""

# ---------------------------------------------------------------- Z[alpha]
# alpha^2 = -alpha - 2.  Elements are pairs (u, v) meaning u + v*alpha.

def mul(p, q):
    (a, b), (c, d) = p, q
    # (a+b A)(c+d A) = ac + (ad+bc) A + bd A^2 ,  A^2 = -A-2
    return (a * c - 2 * b * d, a * d + b * c - b * d)

def add(p, q):
    return (p[0] + q[0], p[1] + q[1])

def smul(k, p):
    return (k * p[0], k * p[1])

def powa(p, e):
    r = (1, 0)
    while e:
        if e & 1:
            r = mul(r, p)
        p = mul(p, p)
        e >>= 1
    return r

def conj(p):
    # conj(alpha) = beta = -1 - alpha
    a, b = p
    return (a - b, -b)

def norm(p):
    a, b = p
    # N(a + b alpha) = (a + b alpha)(a + b beta) = a^2 + ab(alpha+beta) + b^2 (alpha beta)
    return a * a - a * b + 2 * b * b

ALPHA = (0, 1)

# ---------------------------------------------------------------- Lucas data
def lucas_t(n):
    """t_k = alpha^k + beta^k, t_0 = 2, t_1 = -1, t_{k+1} = -t_k - 2 t_{k-1}."""
    t = [2, -1]
    for k in range(1, n):
        t.append(-t[k] - 2 * t[k - 1])
    return t

def lucas_U(n):
    """U_k = (alpha^k - beta^k)/(alpha-beta), U_0=0, U_1=1, U_{k+1} = -U_k - 2U_{k-1}."""
    U = [0, 1]
    for k in range(1, n):
        U.append(-U[k] - 2 * U[k - 1])
    return U

T = lucas_t(300)
U = lucas_U(300)
t131, U131 = T[131], U[131]

print("=" * 72)
print("PART 1 -- gluing-degree constraint audit")
print("=" * 72)
print("t_131  =", t131)
print("U_131  =", U131, " (|U_131| =", abs(U131), ")")
print("U_131 mod 2   =", U131 % 2, "   -> U_131 is", "odd" if U131 % 2 else "even")
print("U_131 mod 131 =", U131 % 131)

p2 = 146505763881528721
print("263 * p2       =", 263 * p2)
print("|U_131| == 263*p2 :", abs(U131) == 263 * p2)

def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

for q in (131, 263, p2):
    print("  is_prime(%d) = %s" % (q, is_prime(q)))

# ---------------------------------------------------------------- f_A in Z[x]
# numerator x^262 - t131 x^131 + 2^131 ; divide by x^2 + x + 2 (exact).
num = [0] * 263
num[262] = 1
num[131] = -t131
num[0] = 2 ** 131

den = [2, 1, 1]  # 2 + x + x^2, little-endian

def polydivmod(a, b):
    a = a[:]
    qd = len(a) - len(b)
    q = [0] * (qd + 1)
    for i in range(qd, -1, -1):
        c = a[i + len(b) - 1]
        assert c % b[-1] == 0
        q[i] = c // b[-1]
        for j in range(len(b)):
            a[i + j] -= q[i] * b[j]
    return q, a

fA, rem = polydivmod(num, den)
print()
print("deg f_A =", len(fA) - 1, " remainder of the division zero:", all(c == 0 for c in rem))

# independent sanity: P_A(1) = reciprocal evaluated -> the ECC2K-130 order
# P_A(T) = T^260 f_A(1/T); P_A(1) = sum of coefficients of f_A = f_A(1)
order = sum(fA)
print("f_A(1) = #A(F_2) =", order)
print("  bit length", order.bit_length(), " prime:", is_prime(order))

# low coefficients of f_A are the reversed Weil coefficients; check the
# functional equation a_{260-i} = 2^(130-i) a_i on P_A, i.e. on reversed f_A.
PA = fA[::-1]
fe = all(PA[260 - i] == 2 ** (130 - i) * PA[i] for i in range(0, 131))
print("Weil functional equation on P_A holds:", fe)

# ---------------------------------------------------------------- f_A(alpha)
val = (0, 0)
for c in reversed(fA):
    val = add(mul(val, ALPHA), (c, 0))
u, v = val
print()
print("f_A(alpha) = u + v*alpha with")
print("  u =", u)
print("  v =", v)

# closed form check:  alpha^130 * 131 * U_131
closed = smul(131 * U131, powa(ALPHA, 130))
print("closed form alpha^130 * 131 * U_131 ==  f_A(alpha) :", closed == val)

# ---------------------------------------------------------------- invariant D
from math import gcd
D = gcd(abs(u), abs(v))
print()
print("(D)  largest rational n with n | f_A(alpha) in O_K  =  gcd(u,v) =", D)
print("     131 * |U_131| =", 131 * abs(U131))
print("     equal:", D == 131 * abs(U131))
print("     D odd:", D % 2 == 1)
print("     factorisation of D: 131 *", abs(U131), "= 131 * 263 *", p2)

# ---------------------------------------------------------------- invariant R
# smallest positive m with m/f_A(alpha) in O_K  (i.e. m in the ideal).
N = norm(val)
cu, cv = conj(val)
R = N // gcd(N, gcd(abs(cu), abs(cv)))
print()
print("(R)  reduced resultant Res_red(f_E, f_A) = smallest positive m in (f_A(alpha))")
print("     N(f_A(alpha)) =", N)
print("     R =", R)
expected_R = 2 ** 130 * 131 * abs(U131)
print("     2^130 * 131 * |U_131| =", expected_R)
print("     equal:", R == expected_R)
print("     v_2(R) =", (R & -R).bit_length() - 1)

print()
print("ratio R / D =", R // D, "= 2^%d" % ((R // D).bit_length() - 1))

# ---------------------------------------------------------------- 2-adic detail
print()
print("Why the 2-part drops in (D) but not in (R):")
print("  (2) = (alpha)(beta) in O_K, two distinct primes (2 splits, disc -7).")
print("  v_beta(f_A(alpha)) = v_beta(alpha)^130 + v_beta(131*U_131)")
print("    v_beta(alpha) = 0 ;  131*U_131 odd  =>  v_beta(131*U_131) = 0.")
print("  So v_beta(f_A(alpha)) = 0 and 2 does not divide f_A(alpha) in O_K.")
print("  Direct check: f_A(alpha)/2 in O_K ?", (u % 2 == 0 and v % 2 == 0))
print("  (R) instead asks for the smallest *rational* multiple lying in the")
print("  ideal, which must absorb v_alpha = 130, giving the spurious 2^130.")

# parity of the whole Lucas sequence, to show U_k is odd for all k>=1
print()
print("U_k mod 2 for k = 1..20:", [U[k] % 2 for k in range(1, 21)])
print("all U_k odd for 1<=k<=300:", all(U[k] % 2 == 1 for k in range(1, 301)))

# ---------------------------------------------------------------- small-ell control
print()
print("Control: same computation for Res_{F_2^ell/F_2}(E), ell small prime.")
print(" ell |  gcd(u,v) (Kani bound)      |  ell*|U_ell|  | reduced resultant / Kani")
for ell in (3, 5, 7, 11, 13, 19, 23):
    n2 = [0] * (2 * ell + 1)
    n2[2 * ell] = 1
    n2[ell] = -T[ell]
    n2[0] = 2 ** ell
    f, r = polydivmod(n2, den)
    assert all(c == 0 for c in r)
    w = (0, 0)
    for c in reversed(f):
        w = add(mul(w, ALPHA), (c, 0))
    d_ = gcd(abs(w[0]), abs(w[1]))
    Nn = norm(w)
    cw = conj(w)
    r_ = Nn // gcd(Nn, gcd(abs(cw[0]), abs(cw[1])))
    print("  %2d | %-26d | %-13d | 2^%d" % (ell, d_, ell * abs(U[ell]),
                                            (r_ // d_).bit_length() - 1))
print()
print("In every control the Kani bound is exactly ell*|U_ell| (odd) and the")
print("reduced resultant is 2^(ell-1) times it.")
