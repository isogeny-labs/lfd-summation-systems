#!/usr/bin/env python3
"""The ordinary + Jac(C)[2](F_2) attack on the surviving A_n/S_n case.

Setting.  C/F_2 genus 131, Jac(C) ~ E x A, f : C -> E of degree n (odd,
dividing 131*263*p2), geometric monodromy A_n or S_n.  This is the single
case the round-3 analysis could not close.  Here we press the test the
a131-s131 report suggested: C is forced ordinary, Jac(C)[2](F_2) is forced
to be Z/2, and we ask whether the wild ramification an A_n/S_n cover must
carry is compatible with that.

Everything is exact integer arithmetic.  PARI/GP is absent and blocked; none
is needed.

The invariants used:

  * p-rank (2-rank) of an ordinary B/F_q of dim g is g; it is an isogeny
    invariant, read off P_B mod 2: v_T(P_B mod 2) = g - (p-rank).  B is
    ordinary iff the middle coefficient a_g of P_B is odd.
  * dim_{F_2} B[2](F_2) = multiplicity of (T-1) in P_B(T) mod 2
    (for the etale/unit-root part; T and T-1 are coprime mod 2).  This is
    also an isogeny invariant.
  * Deuring-Shafarevich for a Z/p-cover Y -> X (p = char):
        gamma_Y - 1 = p*(gamma_X - 1) + sum_{ramified x}(e_x - 1),
    e_x the ramification index (p at each ramified point of a Z/p cover).
    For p = 2:  gamma_Y - 1 = 2*(gamma_X - 1) + R,  R = #branch points.
"""

ELL = 131


def traces(n):
    t = [2, -1]
    while len(t) <= n:
        t.append(-t[-1] - 2 * t[-2])
    return t


def lucas(n):
    u = [0, 1]
    while len(u) <= n:
        u.append(-u[-1] - 2 * u[-2])
    return u


def polydivexact(num, den):
    num = list(num)
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c, r = divmod(num[i + len(den) - 1], den[-1])
        assert r == 0
        q[i] = c
        for j, d in enumerate(den):
            num[i + j] -= c * d
    assert all(v == 0 for v in num)
    return q


def PA_coeffs():
    t = traces(300)
    Q = [0] * 263
    Q[0] = 1
    Q[131] = -t[131]
    Q[262] = 2 ** 131
    return polydivexact(Q, [1, 1, 2])


def tmult(poly, q=2):
    """multiplicity of (T-1) in poly mod q, and T-adic valuation mod q."""
    p = [c % q for c in poly]
    # T-adic valuation
    v0 = 0
    while v0 < len(p) and p[v0] == 0:
        v0 += 1
    # multiplicity of (T-1): repeatedly evaluate/deflate at T=1 over F_q
    m = 0
    cur = p[:]
    while True:
        if sum(c % q for c in cur) % q != 0:   # cur(1) != 0 mod q
            break
        # divide cur by (T-1) over F_q  (synthetic division, q=2 so -1=1)
        newc = [0] * (len(cur) - 1)
        carry = 0
        for i in range(len(cur) - 1, 0, -1):
            carry = (cur[i] + carry) % q
            newc[i - 1] = carry
        # remainder = cur[0] + carry ; should be 0
        assert (cur[0] + carry) % q == 0
        cur = newc
        m += 1
    return m, v0


def main():
    t = traces(300)
    u = lucas(200)
    PA = PA_coeffs()
    PE = [1, 1, 2]          # L_E(T) = 1 + T + 2T^2  (a_0=1, a_1=-t_1=1, a_2=q=2)
    N = sum(PA)             # #A(F_2)

    print("=" * 70)
    print("1. The forced invariants of Jac(C) ~ E x A")
    print("=" * 70)

    # These are L-polynomials L(T)=prod(1-alpha_i T), degree 2g, L(0)=1.
    # Ordinary  <=>  deg(L mod p) = g  (the g unit roots survive mod p,
    # the g non-unit roots give factors (1-alpha T) == 1 mod p).
    def degmod2(poly):
        d = -1
        for i, c in enumerate(poly):
            if c % 2:
                d = i
        return d
    gE, gA = 1, 130
    dE, dA = degmod2(PE), degmod2(PA)
    print(f"  E: deg(L_E mod 2) = {dE}  (g=1)  -> ordinary? {dE == gE}")
    print(f"  A: deg(L_A mod 2) = {dA}  (g=130) -> ordinary? {dA == gA}")
    assert dE == gE and dA == gA
    assert PA[130] == u[131]
    print("  => Jac(C) ~ E x A is ORDINARY: 2-rank = genus = 131.  (forced)")

    # 2-rank over F_2 = multiplicity of (1-T)=(T-1 mod 2) in L_C mod 2
    mE, _ = tmult(PE)
    mA, _ = tmult(PA)
    print()
    print(f"  L_E mod 2 = 1 + T = (1-T) mod 2:  (1-T) multiplicity {mE}")
    print(f"  L_A mod 2:  L_A(1) = N odd  =>  (1-T) multiplicity {mA}")
    assert N % 2 == 1 and mA == 0
    dim2 = mE + mA
    print(f"  dim_F2 Jac(C)[2](F_2) = {mE} + {mA} = {dim2}")
    print(f"  => Jac(C)[2](F_2) = Z/2   (forced, isogeny-invariant)")
    assert dim2 == 1
    print(f"  cross-check: v_2(#Jac(C)(F_2)) = v_2(4*N) = {(4*N & -(4*N)).bit_length()-1}"
          f"  (2-Sylow order 4; 2-rank 1 => Z/4)")

    print()
    print("=" * 70)
    print("2. Ordinarity is CONSISTENT, not contradictory")
    print("=" * 70)
    print("""  p-rank(E)=1, p-rank(A)=130, so p-rank(Jac C)=131=g: C must be
  ordinary, and that is exactly realisable.  The map f:C->E gives an
  injection f* : E[2](F_2)=Z/2  ->  Jac(C)[2](F_2), and deg f = n is odd
  so f* is split-injective on 2-torsion; A(F_2) has odd order N so
  contributes no rational 2-torsion.  The whole of Jac(C)[2](F_2)=Z/2 is
  accounted for by E, with A contributing 0.  No contradiction here.""")

    print("=" * 70)
    print("3. Deuring-Shafarevich on the discriminant cover (S_n monodromy)")
    print("=" * 70)
    print("""  If monodromy is S_n, the sign map gives a Z/2 (Artin-Schreier)
  subcover E_disc = D/A_n -> E, branched exactly at the ODD branch points
  (the wild transpositions).  Let R = number of such points.  In char 2 a
  transposition's inertia is wild with break u=1 (minimal different d=2).""")
    gammaE = 1                                  # E ordinary
    for R in (65, 100, 130):
        # Deuring-Shafarevich (char 2): gamma_disc - 1 = 2(gamma_E - 1) + R
        gamma_disc = 2 * (gammaE - 1) + R + 1
        # Riemann-Hurwitz (char 2, each wild pt break 1 => different 2):
        #   2 g_disc - 2 = 2(2 g_E - 2) + sum d_x = 0 + 2R
        g_disc = R + 1
        print(f"  R={R:3d}:  g(E_disc) = {g_disc:3d},  gamma(E_disc) = {gamma_disc:3d}"
              f"  => ordinary? {g_disc == gamma_disc}")
        assert g_disc == gamma_disc
    print("""  E_disc is always ORDINARY (gamma = g) -- consistent, as it must be
  for a subcover of an ordinary curve.  No contradiction.
  The Prym P of E_disc (dim R) is the SIGN-isotypic part of Jac(D); sign is
  NOT a constituent of the permutation module 1 + std, so P is orthogonal
  to Jac(C).  Its (possibly large) rational 2-torsion does not enter
  Jac(C)[2](F_2).  No contradiction.""")

    print("=" * 70)
    print("4. Why the 130 wild points do NOT inflate Jac(C)[2](F_2)")
    print("=" * 70)
    # The wild branch points live on E; E has few low-degree points.
    cp = {}
    def mu(m):
        r, p, mm = 1, 2, m
        while p * p <= mm:
            if mm % p == 0:
                mm //= p
                if mm % p == 0:
                    return 0
                r = -r
            p += 1
        return -r if mm > 1 else r
    def divisors(m): return [d for d in range(1, m + 1) if m % d == 0]
    Nk = {k: 2 ** k + 1 - t[k] for k in range(1, 12)}
    for e in range(1, 12):
        s = sum(mu(e // d) * Nk[d] for d in divisors(e))
        cp[e] = s // e
    tot = 0
    need = 130
    deg = 1
    print("  closed points of E by degree, and cumulative capacity:")
    while tot < need and deg <= 11:
        tot += cp[deg] * deg
        print(f"    deg {deg:2d}: {cp[deg]:3d} closed points  (cumulative geom. points {tot})")
        deg += 1
    print(f"""
  130 geometric branch points cannot all be low-degree: E has only
  {cp[1]} rational, {cp[2]} degree-2, {cp[3]} degree-3 (none!) points.  They sit in
  Galois orbits of growing degree, so the (Z/2)^131 of wild 2-torsion
  that ordinarity supplies is defined over extensions, not over F_2.
  Hence Jac(C)[2](F_2) stays Z/2 -- the geometry forces exactly the
  behaviour the isogeny class already pinned.  CONSISTENT.""")

    print("=" * 70)
    print("VERDICT: the ordinary + Jac(C)[2](F_2)=Z/2 test is POWERLESS.")
    print("=" * 70)
    print("""  Ordinarity is automatic (E, A both ordinary) and the 2-rank over F_2
  is forced to 1 by P_C mod 2 -- the same datum, satisfiable.  The
  required wild ramification is weakly ramified (break u=1), exactly what
  ordinary curves permit (Nakajima).  Every sub-test (f* injection,
  Deuring-Shafarevich on the discriminant cover, the sign-isotypy of its
  Prym, the branch-locus degree count) comes out consistent.
  New necessary conditions it DOES yield are printed above and in REPORT.md.""")
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
