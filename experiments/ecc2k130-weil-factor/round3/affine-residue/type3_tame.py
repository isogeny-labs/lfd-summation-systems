#!/usr/bin/env python3
"""Round 3, affine residue, TYPE 3, every even d.

TYPE 3 = one branch point B_1 of E with inertia Z/131 (fibre size f = 1,
delta = 130) and one branch point B_2 with inertia C_2, Hasse-Arf break u = 1
(f = 66, delta = 130).  D -> E'' is cyclic of degree 131, TAMELY and TOTALLY
ramified over B_1 and etale elsewhere; geometrically g(E'') = d/2 + 1.

Four threads, all exact integer arithmetic (no CAS available; installs blocked):

 1. 2 is a primitive root mod 131, so a tame totally ramified cyclic degree-131
    extension at a place v needs 130 | deg v.
 2. BRANCH DEGREES ARE FORCED TO 1, not large: every admissible different
    degree is >= 104 and they sum to 260, so there are at most two geometric
    branch points; in type 3 the two have different inertia type, so Frobenius
    cannot swap them and both are F_2-RATIONAL.  This removes the "deg(B_1)
    must be large" escape route entirely.
 3. ARITHMETIC MONODROMY: Frobenius acts on the tame inertia at B_1 by
    x -> x^(2^deg B_1) = x^2, so its image in Aut(Z/131) is 2.  As 2 is a
    primitive root, U_{d'} contains <2> = U_130, i.e. d' = 130 ALWAYS, and
    e := [G_arith : G_geom] = 130/d.  Class field theory is then satisfied,
    not violated (reported honestly below) -- the kill comes from point counts.
 4. POINT COUNTS kill every even d.
"""
ELL = 131


def traces(n):
    t = [2, -1]
    while len(t) <= n:
        t.append(-t[-1] - 2 * t[-2])
    return t


T = traces(20)


def nE(k):
    return 2 ** k + 1 - T[k]


def divisors(n):
    return sorted(x for x in range(1, n + 1) if n % x == 0)


def order_mod(a, p):
    o, x = 1, a % p
    while x != 1:
        x = x * a % p
        o += 1
    return o


def thread1():
    print("=" * 74)
    print("1. 2 is a primitive root mod 131; tame conductor condition")
    print("=" * 74)
    assert all(131 % q for q in range(2, 12)), "131 prime"
    o = order_mod(2, ELL)
    print(f"  ord_131(2) = {o}   (131 - 1 = 130)   primitive root: {o == 130}")
    assert o == 130
    print("  A cyclic degree-131 extension of F_(q_v)((t)) that is tame and")
    print("  totally ramified is Galois over the base with ABELIAN group, so")
    print("  Frobenius must act trivially on the inertia Z/131; Frobenius acts")
    print("  on tame inertia by x -> x^(q_v).  Hence 131 | q_v - 1, i.e.")
    print("  ord_131(2) = 130 divides deg v.")
    print("  2^k - 1 mod 131 for k | 130:",
          {k: (2 ** k - 1) % ELL for k in divisors(130)})
    assert (2 ** 130 - 1) % ELL == 0
    assert all((2 ** k - 1) % ELL != 0 for k in divisors(130) if k != 130)
    print("  -> every place v of E'' above B_1 has 130 | deg_{F_2} v.")
    print()


def thread2():
    print("=" * 74)
    print("2. the branch points of C -> E are F_2-RATIONAL (degree 1)")
    print("=" * 74)

    def delta(m, u):
        if m == ELL:
            return 130
        return 130 - 130 // m + (130 * u) // m

    mins = []
    for m in divisors(130):
        if m == 1:
            continue
        if m % 2:
            mins.append((f"C_{m} tame", delta(m, 0)))
        else:
            mins.append((f"C_{m} u=1", delta(m, 1)))
    mins.append(("Z/131", 130))
    print("  smallest different degree per inertia type:")
    for lab, dl in sorted(mins, key=lambda z: z[1]):
        print(f"      {lab:<12} delta = {dl}")
    lo = min(dl for _, dl in mins)
    print(f"  minimum delta over all admissible inertia = {lo};"
          f" Riemann-Hurwitz total = 260")
    print(f"  => at most {260 // lo} geometric branch points.")
    assert 260 // lo == 2
    print("  Type 3 has exactly two geometric branch points, of DIFFERENT")
    print("  inertia type (Z/131 vs C_2).  Frobenius permutes geometric branch")
    print("  points preserving inertia type up to conjugacy, so each is a")
    print("  Frobenius orbit of size 1:  deg B_1 = deg B_2 = 1.")
    print()
    print("  Consequence for thread 1: the fibre of E'' -> E over B_1 is etale")
    print("  (the Z/131 inertia lies in N = Gal(D/E''), so its image in")
    print("  Gal(E''/E) is trivial), of degree [E'':E]; the closed points above")
    print("  B_1 have degrees summing to [E'':E]*deg B_1 = [E'':E].  Each needs")
    print("  130 | deg, so [E'':E] >= 130, i.e. [E'':E] = 130.")
    print()


def thread3():
    print("=" * 74)
    print("3. arithmetic monodromy: the Frobenius congruence at B_1")
    print("=" * 74)
    print("  Frobenius conjugation on the tame inertia I_{B_1} = Z/131 is")
    print("  x -> x^(2^deg B_1) = x^2 (deg B_1 = 1 by thread 2).  Inside")
    print("  G_arith = Z/131 : U_{d'} conjugation by (x -> ax+b) sends the")
    print("  translation tau_c to tau_{ac}, so the image of Frobenius in")
    print("  U_{d'} <= (Z/131)^* is the residue 2.")
    print(f"  <2> = (Z/131)^* since ord_131(2) = {order_mod(2, ELL)}, so")
    print("  U_{d'} = U_130 and d' = [E'':E] = 130 for EVERY even d --")
    print("  in agreement with thread 2, by a completely different route.")
    print(f"{'d':>6}{'e=[G_ar:G_ge]':>16}{'const fld of E''':>18}"
          f"{'g(E'') geom':>13}{'deg_{F_q} v':>13}{'res fld of v':>15}")
    for d in (2, 10, 26, 130):
        e = 130 // d
        print(f"{d:>6}{e:>16}{'F_2^' + str(e):>18}{d//2+1:>13}{d:>13}"
              f"{'F_2^130':>15}")
    print()
    print("  Class field theory does NOT obstruct type 3.  Over the constant")
    print("  field F_q, q = 2^(130/d), the ray class group of E'' with modulus")
    print("  v sits in  1 -> F_(q^d)^* / F_q^* -> Cl_v^0 -> Pic^0(E'') -> 1 and")
    print("  #(F_(q^d)^*/F_q^*) = (2^130 - 1)/(2^(130/d) - 1), which is")
    print("  divisible by 131 for every d | 130:")
    for d in (2, 10, 26, 130):
        q = 2 ** (130 // d)
        n = (2 ** 130 - 1) // (q - 1)
        print(f"      d={d:>4}: (2^130-1)/(2^{130//d}-1) mod 131 = {n % ELL}")
        assert n % ELL == 0
    print("  So a tame totally ramified cyclic Z/131 cover of E'' at v always")
    print("  EXISTS as far as CFT can see.  Type 3 must be killed elsewhere.")
    print()


def thread4():
    print("=" * 74)
    print("4. point counts kill type 3 for every even d")
    print("=" * 74)
    print("  Fibre values over an F_(2^k)-rational point of E (G_arith <=")
    print("  AGL(1,131)):  unramified -> fix(g) in {0,1,131}; B_1 (inertia")
    print("  Z/131, totally ramified) -> exactly 1; B_2 (inertia C_2) ->")
    print("  exactly 1 or exactly 66.  For k <= 7, 131 is impossible because")
    print("  N_k(C) = 2^k + 1 < 131.")
    print("  Frobenius image in U_130 is 2 (thread 3); the coset")
    print("  phi^k G_geom is trivial iff 2^k in U_d iff (130/d) | k.")
    print()
    closed = {}
    for d in (2, 10, 26, 130):
        e = 130 // d
        print(f"  --- d = {d}, e = 130/d = {e} ---")
        verdict = None
        for k in (1, 2, 3):
            pts = nE(k)
            unram = pts - 2          # B_1, B_2 are F_2-rational
            target = 2 ** k + 1
            trivial_coset = (k % e == 0)
            if not trivial_coset:
                # every unramified fibre contributes EXACTLY 1
                need = target - unram - 1          # B_1 gives exactly 1
                ok = need in (1, 66)
                print(f"      k={k}: 2^k={2**k} not in U_d (coset nontrivial)."
                      f"  #E(F_2^{k})={pts}, unramified={unram},"
                      f" each contributes exactly 1.")
                print(f"            forced contribution of B_2 = "
                      f"{target} - {unram} - 1 = {need};"
                      f" admissible values are 1 or 66 -> "
                      f"{'OK' if ok else 'CONTRADICTION'}")
                if not ok:
                    verdict = f"CLOSED at k={k} (B_2 would need {need} points)"
                    break
            else:
                # m_k split fibres (impossible for k<=7), z_k with a=1,b!=0
                print(f"      k={k}: 2^k in U_d (coset trivial)."
                      f"  #E(F_2^{k})={pts}, unramified={unram}.")
                sols = []
                for m_k in range(0, unram + 1):
                    if m_k and ELL > target:
                        continue       # a split fibre needs 131 <= N_k(C)
                    for z_k in range(0, unram - m_k + 1):
                        for cB2 in (1, 66):
                            tot = (ELL * m_k + 0 * z_k
                                   + (unram - m_k - z_k) + 1 + cB2)
                            if tot == target:
                                sols.append((m_k, z_k, cB2))
                print(f"            solutions (m_k split, z_k empty, c_B2) = "
                      f"{sols if sols else 'NONE -> CONTRADICTION'}")
                if not sols:
                    verdict = f"CLOSED at k={k} (no fibre assignment sums to " \
                              f"{target})"
                    break
        closed[d] = verdict or "NOT closed by k <= 3"
        print(f"      => d = {d}: {closed[d]}")
        print()
    print("  SUMMARY, type 3:")
    for d, v in closed.items():
        print(f"      d = {d:>4}: {v}")
    assert all(v.startswith("CLOSED") for v in closed.values())
    print()
    print("  TYPE 3 IS CLOSED FOR EVERY EVEN d.")


def main():
    thread1()
    thread2()
    thread3()
    thread4()


if __name__ == "__main__":
    main()
