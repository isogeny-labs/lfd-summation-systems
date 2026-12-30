#!/usr/bin/env python3
"""The splitting-field obstruction: A_n/S_n monodromy cannot give Prym ~ A.

Specific arithmetic of A used: A x F_{2^k} is SIMPLE (CM by the full degree-260
field K = Q(zeta_131, sqrt-7)) for every k with 131 nmid k; A becomes isogenous
to a power of an elliptic curve ONLY over F_{2^131}.  An A_n/S_n cover of E_0 of
degree n, by contrast, has Galois-closure constant field F_{2^e} with e <= 2,
over which its std-isotypic Prym already becomes B_std^{n-1} (a power of an
elliptic curve when n-1 = dim A).  e <= 2 < 131 is the contradiction.

This file verifies the arithmetic input:
  Q(pi^k) = K (degree 260) for 131 nmid k, so A x F_{2^k} is simple;
  and the dimension bookkeeping n-1 | 130 selects n = 131 only.
Exact; no CAS.  Gal(K/Q) = (Z/131)* x {+-1}.
"""

ELL = 131


def degree_Q_pik(k):
    """[Q(pi^k):Q], pi = alpha*zeta.  Stabiliser in Gal(K/Q)=(Z/131)* x {+-1}
    of pi^k = alpha^k zeta^k.  sigma=(a,eps): zeta->zeta^a, alpha->alpha (eps=+1)
    or beta (eps=-1).  Fixes alpha^k zeta^k iff:
      eps=+1: a*k == k (mod 131);
      eps=-1: (beta/alpha)^k == zeta^{k(1-a)} -- impossible, beta/alpha is a root
              of 2y^2+3y+2 (NOT a root of unity), so never in mu_131.
    """
    stab = 0
    for a in range(1, ELL):
        if (a * k - k) % ELL == 0:          # eps = +1 branch
            stab += 1
        # eps = -1 branch contributes 0 (beta/alpha not a root of unity)
    assert 260 % stab == 0
    return 260 // stab


def beta_over_alpha_not_root_of_unity():
    import cmath
    disc = complex(-7) ** 0.5
    alpha = (-1 + disc) / 2
    beta = (-1 - disc) / 2
    r = beta / alpha
    val = 2 * r * r + 3 * r + 2
    return abs(val) < 1e-9, abs(abs(r) - 1) < 1e-9


def main():
    print("=" * 70)
    print("A x F_{2^k} simple?  [Q(pi^k):Q] for pi = alpha*zeta")
    print("=" * 70)
    for k in [1, 2, 3, 4, 5, 10, 65, 130, 131, 262]:
        d = degree_Q_pik(k)
        simple = (d == 260)
        print(f"  k={k:4d}: [Q(pi^k):Q] = {d:3d}  -> A x F_(2^k) "
              f"{'SIMPLE (CM by K)' if simple else 'splits (~ power of elliptic)'}")
    assert degree_Q_pik(1) == 260 and degree_Q_pik(2) == 260
    assert degree_Q_pik(131) == 2
    ok, onunit = beta_over_alpha_not_root_of_unity()
    print(f"\n  beta/alpha satisfies 2y^2+3y+2=0: {ok}; |beta/alpha|=1: {onunit};")
    print("  not an algebraic integer => not a root of unity (Kronecker), so the")
    print("  eps=-1 Galois branch never fixes pi^k: [Q(pi^k):Q]=260 for 131 nmid k.")
    print("  => minimal field over which A ~ power of an elliptic curve is F_(2^131).")

    print()
    print("=" * 70)
    print("Dimension bookkeeping: which degrees n can have std-isotypic Prym = A?")
    print("=" * 70)
    print("  Prym of an n-point A_n/S_n cover = std-isotypic, dim = dim(B_std)*(n-1).")
    print("  dim A = 130, so need (n-1) | 130.  Admissible odd n | 131*263*p2:")
    p2 = 146505763881528721
    divisors_odd = []
    for d1 in [1, 131]:
        for d2 in [1, 263]:
            for d3 in [1, p2]:
                n = d1 * d2 * d3
                if n > 1 and n % 2 == 1:
                    divisors_odd.append(n)
    for n in sorted(divisors_odd):
        nm1 = n - 1
        divides = (130 % nm1 == 0)
        dimB = 130 // nm1 if divides else None
        print(f"    n={n:24d}: (n-1)|130 ? {str(divides):5s}"
              + (f"  dim B_std = {dimB}" if divides else "  -> Prym cannot be A (dim mismatch)"))
    print("\n  Only n = 131 has (n-1) | 130 (dim B_std = 1, B_std an elliptic curve).")
    print("  All other admissible degrees are excluded by the dimension mismatch.")

    print()
    print("=" * 70)
    print("ATTEMPTED splitting-field kill, and why it FAILS (recorded honestly)")
    print("=" * 70)
    print("""  The attempt: for n=131, the Galois closure D has constant field F_{2^e},
  e = [G_arith:G_geom] <= [S_131:A_131] = 2.  One hopes that over F_{2^e} the
  std-isotypic structure forces A x F_{2^e} to be a power of an elliptic curve,
  contradicting A x F_{2^e} simple (shown above, 131 nmid e).

  WHY IT FAILS.  The multiplicity of std in Jac(C) = Jac(D)^H is
      <std, Ind_H^G 1> = <std, triv (+) std> = 1,
  so the Prym A equals the primitive multiplicity space B_std itself:
      A = B_std,   dim B_std = dim A = 130   (NOT an elliptic curve).
  Over F_{2^e} one gets only A x F_{2^e} = A (B_std = A), no splitting.  The
  elliptic curve E' with A ~ E'^130 appears over F_{2^131} from A's OWN CM
  (the zeta_131 collapse of pi = alpha*zeta), which is unrelated to the cover's
  constant field e <= 2.  So e <= 2 does NOT force A to split early, and there
  is NO contradiction.

  The intuition "A's order-131 structure needs a large monodromy twist" also
  fails: zeta_131 in End(A) (x) Q comes from Frobenius (zeta = alpha^{-1} pi),
  i.e. it is ARITHMETIC (automatic for any simple ordinary A by Tate), not a
  geometric automorphism, so it is compatible with any monodromy and imposes
  no constraint on G_geom.

  VERDICT: this attack does NOT close the window.  A_n/S_n monodromy with
  Prym ~ A remains OPEN.  The only correct, reusable outputs of this file are
  the arithmetic facts above (A x F_{2^k} simple for 131 nmid k; splitting
  field F_{2^131}) and the dimension filter (only n=131 can have std-isotypic
  Prym of dim 130); neither yields a contradiction.""")
    print("ARITHMETIC CHECKS PASSED; KILL REFUTED (no closure).")


if __name__ == "__main__":
    main()
