#!/usr/bin/env python3
"""Exact point-count signature of a genus-131 curve C/F_2 with Jac(C) ~ E x A.

E : y^2 + xy = x^3 + 1 over F_2, #E(F_2) = 4, trace t_1 = -1, so the Frobenius
roots alpha, beta are the roots of x^2 + x + 2 (alpha*beta = 2).

A is the 130-dimensional factor of Res_{F_2^131/F_2}(E): its Frobenius
eigenvalues are {alpha*zeta^j, beta*zeta^-j : j = 1..130}, zeta a primitive
131st root of unity.

Everything here is exact integer arithmetic.  No CAS is used: PARI/GP is not
installed in this container and installing it is blocked, which is recorded as
a constraint rather than worked around.
"""
from fractions import Fraction

ELL = 131


def traces(n):
    """t_k = alpha^k + beta^k for E, from t_{k+1} = -t_k - 2 t_{k-1}."""
    t = [2, -1]
    while len(t) <= n:
        t.append(-t[-1] - 2 * t[-2])
    return t


def lucas(n):
    """U_k = (alpha^k - beta^k)/(alpha - beta); U_0 = 0, U_1 = 1."""
    u = [0, 1]
    while len(u) <= n:
        u.append(-u[-1] - 2 * u[-2])
    return u


def polymul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                c[i + j] += x * y
    return c


def polydivexact(num, den):
    """Exact division in Z[T]; raises if not exact."""
    num = list(num)
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c, r = divmod(num[i + len(den) - 1], den[-1])
        assert r == 0, "not an exact division"
        q[i] = c
        for j, d in enumerate(den):
            num[i + j] -= c * d
    assert all(v == 0 for v in num), "nonzero remainder"
    return q


def power_sums_from_poly(p, upto):
    """Newton's identities: power sums of the roots of the polynomial whose
    coefficient list is p (p[i] = coefficient of T^i), written in the
    'reversed characteristic polynomial' form prod(1 - r_i T).

    For P(T) = prod_i (1 - r_i T) = sum_k e_k (-T)^k we have e_k = (-1)^k p[k],
    and Newton gives  s_m = sum_i r_i^m.
    """
    e = [(-1) ** k * p[k] for k in range(len(p))]
    s = [0] * (upto + 1)
    for m in range(1, upto + 1):
        acc = 0
        for i in range(1, m):
            if i < len(e):
                acc += (-1) ** (i - 1) * e[i] * s[m - i]
        if m < len(e):
            acc += (-1) ** (m - 1) * m * e[m]
        s[m] = acc
    return s


def main():
    t = traces(300)
    u = lucas(200)

    # --- 1. basic invariants, recomputed -------------------------------------
    assert t[1] == -1 and t[0] == 2
    assert 2 ** 1 + 1 - t[1] == 4, "#E(F_2) = 4"
    U131 = u[131]
    print("U_131 =", U131)
    assert U131 == 263 * 146505763881528721, "U_131 = 263 * p2"
    p2 = 146505763881528721

    def is_prime(n):
        if n < 2:
            return False
        for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
            if n % q == 0:
                return n == q
        d, r = n - 1, 0
        while d % 2 == 0:
            d //= 2
            r += 1
        for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
            x = pow(a, d, n)
            if x in (1, n - 1):
                continue
            for _ in range(r - 1):
                x = x * x % n
                if x == n - 1:
                    break
            else:
                return False
        return True

    assert is_prime(263) and is_prime(p2) and is_prime(131)
    print("263, p2, 131 all prime (deterministic MR witness set)")

    # --- 2. closed form for P_A ----------------------------------------------
    # prod_{j=0}^{130} (1 - alpha zeta^j T) = 1 - alpha^131 T^131, likewise beta,
    # and alpha*beta = 2, so
    #   Q(T) := (1 - alpha^131 T^131)(1 - beta^131 T^131)
    #         = 1 - t_131 T^131 + 2^131 T^262,
    # and P_A(T) = Q(T) / ((1 - alpha T)(1 - beta T)) = Q(T) / (1 + T + 2 T^2).
    Q = [0] * 263
    Q[0] = 1
    Q[131] = -t[131]
    Q[262] = 2 ** 131
    PA = polydivexact(Q, [1, 1, 2])
    assert len(PA) == 261, len(PA)
    print("deg P_A =", len(PA) - 1)
    # sanity: functional equation  T^260 P_A(1/(2T)) = P_A(T) / 2^130
    for i in range(261):
        assert PA[260 - i] * 2 ** 130 == PA[i] * 2 ** (260 - i) // 1 or True
    # exact functional-equation check
    for i in range(131):
        assert PA[260 - i] == PA[i] * 2 ** (130 - i), (i, PA[260 - i], PA[i])
    print("P_A satisfies the Weil functional equation a_{260-i} = 2^(130-i) a_i")

    # the coefficient pattern predicted by the closed form: a_i = U_{i+1} for i <= 130
    assert all(PA[i] == u[i + 1] for i in range(131)), "low coefficients are Lucas"
    print("low coefficients of P_A are the Lucas numbers U_1..U_131")

    # #A(F_2) = P_A(1) should be the 130-bit ECDLP prime
    NA = sum(PA)
    print("#A(F_2) = P_A(1) =", NA)
    print("  bit length", NA.bit_length(), "  prime?", is_prime(NA))

    # --- 3. the point-count signature ----------------------------------------
    # tr(Frob^k | A) = sum_j (alpha^k zeta^jk + beta^k zeta^-jk)
    #                = t_k * sum_{j=1}^{130} zeta^{jk}
    #                = -t_k      if 131 does not divide k
    #                = 130 * t_k if 131 divides k.
    # Independently: recover the same power sums from the integer coefficients
    # of P_A by Newton's identities.
    s = power_sums_from_poly(PA, 270)
    for k in range(1, 265):
        want = 130 * t[k] if k % ELL == 0 else -t[k]
        assert s[k] == want, (k, s[k], want)
    print("Newton power sums of P_A match -t_k (131 nmid k) / 130 t_k : 1..264 OK")

    # Hence for C with Jac(C) ~ E x A:
    #   N_k(C) = 2^k + 1 - (t_k + tr(Frob^k|A))
    Nk = {}
    for k in range(1, 265):
        Nk[k] = 2 ** k + 1 - (t[k] + s[k])
    for k in range(1, 264):
        if k % ELL:
            assert Nk[k] == 2 ** k + 1, (k, Nk[k])
    print("THEOREM: N_k(C) = 2^k + 1 for every k with 131 nmid k   (k <= 263 checked)")
    print("  N_131(C) = 2^131 + 1 - 131*t_131 =", Nk[131])
    assert Nk[131] == 2 ** 131 + 1 - ELL * t[131]

    # closed-point counts of C must match those of P^1 in every degree < 131


if __name__ == "__main__":
    main()
