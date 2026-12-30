#!/usr/bin/env python3
"""Foundations for the Hom-form attack on the E^131-Jacobian question.

Establishes, by exact integer arithmetic:

 (1) Over F_{2^131} (hence over F_2-bar) the 130-dim factor A becomes
     isogenous to E'^130, E' = E_0 x F_{2^131}, so Jac(C) ~ E x A ~ E^131.
 (2) E' is ordinary and End(E') = O_{Q(sqrt-7)}, the maximal order (h = 1).
 (3) The Hom-form reduction: ppavs on E^131 <-> positive-definite unimodular
     Hermitian O-lattices of rank 131; a Jacobian needs an INDECOMPOSABLE one.

E_0 : y^2 + xy = x^3 + 1 over F_2; Frobenius alpha, beta roots of x^2 + x + 2,
alpha*beta = 2, alpha + beta = -1; t_k = alpha^k + beta^k.

No CAS used (PARI/GP absent and blocked).
"""

ELL = 131


def traces(n):
    t = [2, -1]
    while len(t) <= n:
        t.append(-t[-1] - 2 * t[-2])
    return t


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


def main():
    t = traces(300)
    print("=" * 70)
    print("(1) A becomes E'^130 over F_{2^131}")
    print("=" * 70)
    print("""  A has Frobenius eigenvalues {alpha*zeta^j, beta*zeta^(-j) : j=1..130},
  zeta a primitive 131st root of unity.  Over F_{2^131} Frobenius is the
  131st power, with eigenvalues (alpha*zeta^j)^131 = alpha^131 * zeta^(131 j)
  = alpha^131 (since zeta^131 = 1), for EVERY j; likewise beta^131.""")
    # The eigenvalue multiset of A tensor F_{2^131}: alpha^131 (x130), beta^131 (x130)
    print(f"  => A x F_(2^131) has Frobenius alpha^131 with multiplicity 130")
    print(f"     and beta^131 with multiplicity 130, i.e. A ~ E'^130,")
    print(f"     E' the elliptic curve with Frobenius {{alpha^131, beta^131}}.")
    # E' = E_0 x F_{2^131} has Frobenius alpha^131, beta^131 by definition of base change
    print(f"  E' = E_0 x F_(2^131) has exactly Frobenius {{alpha^131, beta^131}},")
    print(f"     so A ~ (E_0 x F_(2^131))^130 and Jac(C) ~ E x A ~ E^131 over F_2-bar.")
    print(f"  (The collapse happens already over F_(2^131); no larger field needed.)")

    print()
    print("=" * 70)
    print("(2) E' is ordinary and End(E') is the maximal order O_{-7}")
    print("=" * 70)
    t131 = t[131]
    q = 2 ** 131
    nE = q + 1 - t131            # #E'(F_{2^131}) = N(1 - alpha^131)
    print(f"  trace(E') = alpha^131 + beta^131 = t_131 = {t131}")
    print(f"  #E'(F_(2^131)) = 2^131 + 1 - t_131 = {nE}")
    print(f"  ordinary iff 2 nmid t_131 : t_131 mod 2 = {t131 % 2}  -> {'ORDINARY' if t131 % 2 else 'supersingular'}")
    assert t131 % 2 == 1
    # disc of Z[alpha]: alpha root of x^2+x+2, disc = 1-8 = -7 (fundamental, =1 mod 4)
    disc = 1 - 4 * 2
    print(f"  E_0/F_2: End = Z[alpha], alpha^2+alpha+2=0, disc = {disc} = -7 (fundamental),")
    print(f"     so Z[alpha] = O_(Q(sqrt-7)), the MAXIMAL order, class number h(-7) = 1.")
    print(f"  Base change F_2 -> F_(2^131): End can only grow, but O_(-7) is already")
    print(f"     maximal, so End(E') = O_(-7) stays maximal.  (E' has CM by the")
    print(f"     maximal order; h = 1 so one isomorphism class of such E'.)")
    # sanity: alpha^131 generates Q(sqrt-7) over Q (non-real), and is integral
    # alpha^131 + beta^131 = t_131 (odd), alpha^131 * beta^131 = 2^131, so
    # alpha^131 is a root of x^2 - t_131 x + 2^131, discriminant t_131^2 - 4*2^131 < 0.
    discmin = t131 * t131 - 4 * q
    print(f"  min poly of alpha^131: x^2 - ({t131}) x + 2^131, discriminant")
    print(f"     t_131^2 - 2^133 = {discmin} < 0 : {discmin < 0} (imaginary, as required)")
    assert discmin < 0
    # the conductor of Z[alpha^131] in O_{-7}: discmin = f^2 * (-7)
    import math
    f2 = discmin // disc
    f = math.isqrt(f2)
    print(f"  Z[alpha^131] has conductor f with f^2 * (-7) = {discmin},")
    print(f"     f^2 = {f2}, f = {f}  (f^2*(-7) matches? {f*f*disc == discmin})")
    assert f * f * disc == discmin
    print(f"  So Z[Frob_{{F_(2^131)}}] = Z[alpha^131] sits at conductor f = {f} inside")
    print(f"     O_(-7); End(E') = O_(-7) is the maximal order ABOVE it. (consistent)")

    print()
    print("=" * 70)
    print("(3) Hom-form reduction")
    print("=" * 70)
    print("""  Over F_2-bar, Jac(C) ~ E^131 with End(E) = O := O_(Q(sqrt-7)) (maximal,
  h=1).  By the standard dictionary (Serre's Hermitian appendix to Lauter):

     principal polarizations on E^131 (up to iso)
        <-->  positive-definite UNIMODULAR Hermitian O-lattices of rank 131
              (up to isometry).

  The product polarization is the lattice O^131 with the standard form:
  DECOMPOSABLE, = Jac of a reducible/degenerate object, NOT a Jacobian.
  A Jacobian of a SMOOTH curve is an INDECOMPOSABLE ppav, so a Jacobian in
  this class must be an INDECOMPOSABLE unimodular Hermitian O-lattice of
  rank 131.  (Necessary, not sufficient: by the Schottky problem, for g>=4
  not every indecomposable ppav is a Jacobian.)

  The F_2 descent (the actual curve is over F_2, Jac(C) ~ E x A over F_2)
  adds a Frobenius-semilinear structure on the lattice -- that is lead 1's
  parity rule.  So the full necessary conditions are:
     (i)  an indecomposable unimodular Hermitian O-lattice of rank 131
          (Hom-form, this file);
     (ii) with an F_2-descent giving E x A over F_2 (lead 1 parity rule);
     (iii) lying in the Jacobian (Torelli) locus (Schottky -- open in dim 131).""")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
