#!/usr/bin/env python3
"""The E^ell Schottky question: reduction + which obstructions can apply.

Main computational facts (Tate's theorem: for abelian varieties over a finite
field, rank_Z Hom(A,B) = number of common Frobenius eigenvalues counted with
the right multiplicity; equivalently the pairing of their Frobenius actions):

  * Over F_2: Hom(A, E_0) = 0 and Hom(E_0 x A, E_0) = O_{-7} (rank 2 over Z).
  * Over F_{2^131} (= F_2-bar for this purpose): Hom(A, E_0) has rank 130 over
    O_{-7}; A ~ E_0^130, E_0 x A ~ E_0^131.

Consequence (Abel-Jacobi): any curve C/F_2 with Jac(C) ~ E_0 x A is a cover of
E_0 OVER F_2; any curve C'/F_2 with Jac(C') ~ A is a cover of E_0 over F_2-bar
(a twisted cover). So the window question, in BOTH forms, is the cover-of-E_0
question -- there is no separate "A is a Jacobian with no cover structure" case.

This file verifies the Hom ranks from the eigenvalues. Exact; no CAS.
"""

ELL = 131


def traces(n):
    t = [2, -1]
    while len(t) <= n:
        t.append(-t[-1] - 2 * t[-2])
    return t


def hom_rank_over_F2ek(k):
    """rank_Z Hom(A, E_0) over F_{2^k}, via shared Frobenius eigenvalues.

    A's eigenvalues: {alpha zeta^j, beta zeta^-j : j=1..130}.
    E_0's eigenvalues: {alpha, beta}.
    Over F_{2^k} every eigenvalue is raised to the k-th power.  A shares an
    eigenvalue with E_0 over F_{2^k} iff (alpha zeta^j)^k in {alpha^k, beta^k}
    (and the beta-part symmetrically).  Count such coincidences; rank_Z Hom is
    that count (each coincidence contributes, Tate).
    """
    # work in the group of eigenvalue "symbols": an eigenvalue is
    #   alpha^a beta^b zeta^c  with (a,b) in {(1,0),(0,1)} and c in Z/131.
    # raising to k multiplies exponents by k mod (order).  alpha,beta are
    # multiplicatively independent except alpha*beta=2 (a scalar, != root of
    # unity), so alpha^k = beta^k never (|arg| differs), and
    # (alpha zeta^j)^k = alpha^k zeta^{jk}; equals alpha^k iff 131 | jk.
    cnt = 0
    for j in range(1, ELL):               # A's alpha-part
        if (j * k) % ELL == 0:            # (alpha zeta^j)^k == alpha^k
            cnt += 1
    for j in range(1, ELL):               # A's beta-part (beta zeta^{-j})
        if (j * k) % ELL == 0:
            cnt += 1
    return cnt                            # = rank over Z of Hom(A,E_0)/F_{2^k}


def main():
    t = traces(300)
    print("=" * 70)
    print("Hom(A, E_0) rank over F_{2^k} from shared Frobenius eigenvalues")
    print("=" * 70)
    for k in [1, 2, 3, 5, 65, 130, 131, 262]:
        r = hom_rank_over_F2ek(k)
        note = ""
        if k == 1:
            note = "  <- over F_2: NO map A -> E_0"
        if k == 131:
            note = "  <- over F_2^131 = F_2-bar: A ~ E_0^130"
        print(f"  k={k:4d}:  rank_Z Hom(A,E_0) = {r:3d}{note}")
    assert hom_rank_over_F2ek(1) == 0
    assert hom_rank_over_F2ek(131) == 260   # 130 (alpha) + 130 (beta) = 2*130

    print()
    print("=" * 70)
    print("The reduction (rigorous)")
    print("=" * 70)
    print("""  CASE (a): Jac(C) ~ E_0 x A over F_2.
     Hom(E_0 x A, E_0) over F_2 = Hom(E_0,E_0) + Hom(A,E_0) = O_{-7} + 0 != 0.
     So there is a surjection phi: Jac(C) ->> E_0 over F_2.  C has an
     F_2-rational point (N_1(C)=3), so Abel-Jacobi C -> Jac(C) is defined over
     F_2; phi o (Abel-Jacobi) is a NON-CONSTANT map C -> E_0 over F_2 (its image
     generates Jac(C)).  => C is a cover of E_0 over F_2.

  CASE (b): Jac(C') ~ A over F_2  (A alone a genus-130 Jacobian; the
     "no map to E_0" case, since Hom(A,E_0)=0 over F_2).
     Over F_2-bar, Hom(A, E_0) has rank 260 != 0, so Jac(C') ~ E_0^130 maps
     onto E_0; C' is a cover of E_0 OVER F_2-bar (a twisted cover, not
     necessarily descending to F_2).

  THEOREM (unification).  Every curve whose Jacobian is isogenous to A or to
  E_0 x A is, over F_2-bar, a cover of E_0.  The window question -- in both
  forms, and including the former "general / no cover structure" case -- IS the
  cover-of-E_0 question.  Its one open residue is A_n/S_n monodromy (round 3).
  There is no separate Schottky problem for a "structureless" A.""")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
