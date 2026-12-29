#!/usr/bin/env python3
"""Round 3, affine residue, TYPES 1 and 2 (the etale branch), d in {2,10,26,130}.

Four independent things are done here, all in exact integer / rational
arithmetic (no CAS: PARI/GP, Sage, Magma are unavailable and installing them is
blocked).

(A) RAMIFICATION OF E'' -> E AND g(E''), INDEPENDENTLY.
    E'' = D/(Z/131), Gal(E''/E) = G/N = U_d = Z/d (N = Z/131 is the unique
    Sylow-131 of G, hence characteristic, hence normal in G and in G_arith).
    In types 1,2 the inertia I = C_2 meets N trivially, so I maps isomorphically
    onto the unique order-2 subgroup of Z/d.  Herbrand: the upper-numbering
    break of the C_2-quotient equals the upper break of D_w/E_v, which for a
    group with I_0 = ... = I_u = C_2 is phi(u) = u.  Hence E'' -> E is a Z/d
    cover with inertia C_2 and break u at each branch point; the local different
    exponent is u+1 and there are d/2 points of E'' over each branch point.
    Riemann-Hurwitz over the genus-1 base then recomputes g(E'') with no input
    from round 3.

(B) THE COVER E''/(C_2) IS AN ISOGENY OF E.
    All inertia subgroups of Gal(E''/E) = Z/d equal the unique C_2, so the
    intermediate curve E_1 = E''^{C_2} is an ETALE cyclic cover of E of degree
    d/2, i.e. an elliptic curve isogenous to E.  E'' -> E_1 is an Artin-Schreier
    Z/2 cover.  Deuring-Shafarevich then pins the 2-rank of E''.

(C) IS THE ETALE Z/131 COVER TWISTED?  Verified/refuted below, rigorously.

(D) THE POINT-COUNT SIGNATURE TRANSPORTED TO E''.
    Artin formalism for the Galois cover D -> E with group G = Z/131 : U_d:
    the irreducibles are the d characters of G/N = Z/d and 130/d faithful-on-N
    representations sigma_i of dimension d, and
        Ind_{U_d}^G 1 = 1 + sum_i sigma_i,        so  prod_i L(sigma_i) = P_A,
        P_D = prod_psi L(psi) * prod_i L(sigma_i)^d = P_{E''} * P_A^d.
    Since D -> E'' is etale cyclic of degree 131, every fibre over an
    F_(2^k)-point of E'' carries 131 or 0 rational points, so
        131 | #D(F_(2^k)) = #E''(F_(2^k)) + d * t_k    (131 nmid k).
    That is a congruence on the Prym of E''/E, which this script searches
    against the Weil/moment conditions.
"""
from fractions import Fraction
import itertools

ELL = 131


def traces(n):
    t = [2, -1]
    while len(t) <= n:
        t.append(-t[-1] - 2 * t[-2])
    return t


T = traces(40)


# ---------------------------------------------------------------- (A) + (B)
def part_A_B():
    print("=" * 74)
    print("(A) ramification of E'' -> E and g(E''), recomputed from scratch")
    print("=" * 74)
    print("Gal(E''/E) = Z/d, inertia C_2 at each branch point, break u.")
    print("local different exponent at a point of E'' = sum_i (|I_i| - 1)"
          " = (u+1)*(2-1) = u+1")
    print("number of points of E'' over one branch point of E = d/2")
    print("Riemann-Hurwitz, base genus 1:  2g''-2 = d*(2*1-2) + "
          "sum over branch pts of (d/2)*(u+1)")
    print()
    hdr = f"{'type':<8}{'d':>5}{'#branch':>9}{'u':>4}{'2g''-2':>9}{'g(E'')':>9}" \
          f"{'round3 g''':>12}{'match':>7}"
    print(hdr)
    for typ, nbr, u in (("1", 1, 3), ("2", 2, 1)):
        for d in (2, 10, 26, 130):
            tot = nbr * (d // 2) * (u + 1)
            assert tot % 2 == 0
            g2 = tot // 2 + 1
            print(f"{typ:<8}{d:>5}{nbr:>9}{u:>4}{tot:>9}{g2:>9}{d+1:>12}"
                  f"{str(g2 == d + 1):>7}")
    print()
    print("Consistency cross-check through D:  2g_D - 2 = 131*(2g''-2) since")
    print("D -> E'' is etale of degree 131; and directly from the Galois")
    print("different of D -> E, (|G|/|I_0|)*sum_i(|I_i|-1) per branch point.")
    print(f"{'type':<8}{'d':>5}{'2g_D-2 via E''':>16}{'2g_D-2 direct':>16}"
          f"{'g_D':>9}{'131d+1':>9}")
    for typ, nbr, u in (("1", 1, 3), ("2", 2, 1)):
        for d in (2, 10, 26, 130):
            g2 = d + 1
            via = 131 * (2 * g2 - 2)
            direct = nbr * (131 * d // 2) * (2 - 1 + u)
            assert via == direct, (typ, d, via, direct)
            print(f"{typ:<8}{d:>5}{via:>16}{direct:>16}{via//2+1:>9}"
                  f"{131*d+1:>9}")
            assert via // 2 + 1 == 131 * d + 1
    print()
    print("=" * 74)
    print("(B) E_1 = E''^(C_2) is an etale cyclic degree-d/2 cover of E")
    print("=" * 74)
    print("All inertia subgroups of Gal(E''/E) = Z/d are THE unique C_2, so")
    print("E_1 -> E is everywhere unramified: E_1 is an elliptic curve")
    print("isogenous to E (E is ordinary: t_1 = -1 is odd).  E'' -> E_1 is a")
    print("degree-2 Artin-Schreier cover ramified at r points.")
    print("Deuring-Shafarevich (p=2): gamma('')-1 = 2*(gamma(E_1)-1) + r,"
          " gamma(E_1)=1")
    print(f"{'type':<8}{'d':>5}{'r':>5}{'2-rank g''a':>12}{'g(E'')':>9}"
          f"{'ordinary?':>11}")
    for typ, nbr, u in (("1", 1, 3), ("2", 2, 1)):
        for d in (2, 10, 26, 130):
            r = nbr * (d // 2)
            gam = 2 * (1 - 1) + r + 1
            print(f"{typ:<8}{d:>5}{r:>5}{gam:>12}{d+1:>9}"
                  f"{str(gam == d+1):>11}")
    print()


# -------------------------------------------------------------------- (C)
def part_C():
    print("=" * 74)
    print("(C) IS THE ETALE Z/131 COVER TWISTED?")
    print("=" * 74)
    print("""
Round 2's claim, as relayed: "Frobenius acts on Gal(D/E'') = Z/131 by
conjugation by some u in Aut(Z/131) = U_130; if u != 1 the 130 eigen-pieces of
Prym(D/E'') are permuted with no fixed piece, which forces the relevant trace
to be 0."

VERDICT, split into the linear algebra and the geometry.

 * LINEAR ALGEBRA: TRUE, and trivially so.  If V = sum_chi V_chi and a linear
   map F satisfies F(V_chi) = V_{chi o u^{-1}} with chi -> chi o u^{-1}
   fixed-point-free on the index set, then in block form F has every diagonal
   block zero, so tr(F) = 0.  More precisely tr(F^k) = 0 whenever u^k != 1.
   This needs no Hecke algebra and is not a sketch.  (Checked numerically on
   random block-permutation matrices below.)

 * GEOMETRY: THE PREMISE u != 1 CANNOT OCCUR, so the branch is empty.
   N = Z/131 is the unique Sylow-131 of G_geom = Z/131 : U_d, hence
   characteristic in G_geom, hence normal in G_arith.  Therefore E'' = D/N is
   defined over F_2 AND the Z/131-action on D is by F_2-automorphisms.  The
   geometric Frobenius commutes with every F_2-automorphism of D, so it acts
   trivially on Gal(D/E''): u = 1, ALWAYS.  Equivalently: there is no
   "Frobenius element" of Gal(D/E'') to conjugate by.

   What round 2 was groping for is the genuinely different phenomenon
   G_arith = Z/131 : U_{d'} with d | d' | 130 strictly bigger than G_geom.
   Then [E'' : E] = d', not d, and the constant field of D and of E'' is
   F_(2^e) with e = d'/d; the cover is untwisted over F_(2^e) and class field
   theory applies there.  The "no fixed piece" statement degenerates into
   "a curve whose constant field is F_(2^e) has no points over F_(2^k) when
   e nmid k".

 * AND IN TYPES 1 AND 2, e = 1 IS FORCED (proof below), so the whole twisted
   branch is empty and the untwisted class-field-theory form is the only one.
""")
    # e = 1 from the k = 1 fibre count.
    print("Proof that e = 1 in types 1 and 2, from N_1(C) = 3 and #E(F_2) = 4:")
    print("  If e > 1 the coset phi^1 G_geom is nontrivial, so every")
    print("  Frob_P = (x -> ax+b) over an unramified rational P has a not in")
    print("  U_d; in particular a != 1, so fix(Frob_P) = 1 exactly.")
    print("  A C_2 branch fibre contributes 1 or 66 (fibre quantisation).")
    for typ, nbr in (("1", 1), ("2", 2)):
        unram = (2 ** 1 + 1 - T[1]) - nbr
        print(f"   type {typ}: #E(F_2) = 4, {nbr} ramified, {unram} unramified")
        tot_min = unram * 1 + nbr * 1
        print(f"     forced total = {unram} + (branch contributions, each >= 1)"
              f" >= {tot_min}  vs  N_1(C) = 3")
        assert tot_min > 3, (typ, tot_min)
        print(f"     {tot_min} > 3  ->  CONTRADICTION, so e = 1. "
              " G_arith = G_geom = Z/131 : U_d.")
    print()
    # numerical sanity check of the block-permutation trace lemma
    import random
    random.seed(20261229)
    for trial in range(3):
        n, bs = 5, 3           # 5 blocks of size 3, cyclic shift
        M = [[0] * (n * bs) for _ in range(n * bs)]
        for blk in range(n):
            tgt = (blk + 1) % n
            for i in range(bs):
                for j in range(bs):
                    M[tgt * bs + i][blk * bs + j] = random.randint(-9, 9)
        tr = sum(M[i][i] for i in range(n * bs))
        print(f"  block-permutation trace lemma, random trial {trial}: tr = {tr}")
        assert tr == 0
    print("  (fixed-point-free block permutation => trace 0: verified)")
    print()


# -------------------------------------------------------------------- (D)
def s_coeffs(K):
    """Coefficients of s_k(x) with s_0=2, s_1=x, s_k = x s_{k-1} - 2 s_{k-2}.

    p_k = sum_i s_k(beta_i) where beta_i = alpha_i + 2/alpha_i.
    """
    S = [[2], [0, 1]]
    for k in range(2, K + 1):
        prev, prev2 = S[k - 1], S[k - 2]
        c = [0] * (k + 1)
        for j, v in enumerate(prev):
            c[j + 1] += v
        for j, v in enumerate(prev2):
            c[j] -= 2 * v
        S.append(c)
    return S


def det_frac(M):
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    det = Fraction(1)
    for i in range(n):
        piv = None
        for r in range(i, n):
            if A[r][i] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            det = -det
        det *= A[i][i]
        inv = A[i][i]
        for r in range(i + 1, n):
            f = A[r][i] / inv
            if f:
                for c in range(i, n):
                    A[r][c] -= f * A[i][c]
    return det


def moments_ok(m):
    """Necessary conditions for m_j = sum beta_i^j with all beta_i in
    [-2sqrt2, 2sqrt2] and m_0 = d points: Hankel(m) PSD and Hankel(8m - m'') PSD.
    Only leading principal minors are tested (a valid necessary condition)."""
    L = len(m) - 1
    n1 = L // 2
    for n in range(n1 + 1):
        M = [[m[i + j] for j in range(n + 1)] for i in range(n + 1)]
        if det_frac(M) < 0:
            return False
    n2 = (L - 2) // 2
    for n in range(n2 + 1):
        M = [[8 * m[i + j] - m[i + j + 2] for j in range(n + 1)]
             for i in range(n + 1)]
        if det_frac(M) < 0:
            return False
    return True


def part_D(depth_cap=11, report_candidates=True):
    print("=" * 74)
    print("(D) the congruence 131 | #E''(F_2^k) + d*t_k  and the Prym")
    print("=" * 74)
    print("P_D = P_{E''} * P_A^d   (Artin formalism; see docstring)")
    print("tr(Frob^k | A) = -t_k for 131 nmid k   (round 3, Theorem 1)")
    print("=> #D(F_2^k) = #E''(F_2^k) + d*t_k, and D -> E'' etale cyclic of")
    print("   degree 131 forces 131 | #D(F_2^k).")
    print("Writing Jac(E'') ~ E x Prym with dim Prym = g''-1 = d and")
    print("p_k = tr(Frob^k | Prym):  #E''(F_2^k) = 2^k+1-t_k-p_k, so")
    print("   p_k == 2^k + 1 + (d-1) t_k   (mod 131),   |p_k| <= 2d*2^(k/2).")
    print()
    S = s_coeffs(depth_cap + 2)
    for d in (2, 10, 26, 130):
        print(f"--- d = {d}, g(E'') = {d+1}, dim Prym = {d} "
              f"{'-'*28}")
        cands = {}
        for k in range(1, depth_cap + 1):
            if k % ELL == 0:
                continue
            res = (2 ** k + 1 + (d - 1) * T[k]) % ELL
            bnd2 = 4 * d * d * (2 ** k)          # (2d 2^(k/2))^2
            lo = -int(bnd2 ** 0.5) - 2
            hi = int(bnd2 ** 0.5) + 2
            vals = [p for p in range(lo, hi + 1)
                    if p * p <= bnd2 and p % ELL == res
                    and 2 ** k + 1 - T[k] - p >= 0          # #E''(F_2^k) >= 0
                    and 2 ** k + 1 + (d - 1) * T[k] - p >= 0]  # #D >= 0
            cands[k] = vals
            if report_candidates and k <= 6:
                print(f"    k={k}: p_k in {vals}" if len(vals) <= 6
                      else f"    k={k}: {len(vals)} candidates")
            if not vals:
                print(f"    k={k}: NO admissible p_k  ->  d = {d}, types 1-2:"
                      f"  CLOSED by the congruence alone")
                break
        else:
            # depth-first over the candidate lists with the moment test
            found = _search(cands, d, S, depth_cap)
            if found is None:
                print(f"    exhaustive search to k = {depth_cap} with the "
                      f"moment (Hankel) test: NO admissible Prym  -> CLOSED")
            else:
                print(f"    search to k = {depth_cap}: surviving power-sum "
                      f"vector(s) remain, e.g. p = {found}")
                print(f"    -> the congruence alone does NOT close d = {d};"
                      f" see fibre_quantisation.py, which does")
        print()


def _search(cands, d, S, depth_cap, node_cap=400000):
    ks = sorted(cands)
    nodes = [0]

    def rec(idx, m):
        if nodes[0] > node_cap:
            return "ABORT"
        if idx == len(ks):
            return list(m[1:])
        k = ks[idx]
        for p in cands[k]:
            nodes[0] += 1
            # m_k = p_k - sum_{j<k} c_{k,j} m_j   (c_{k,k} = 1)
            c = S[k]
            acc = p - sum(c[j] * m[j] for j in range(min(len(c) - 1, len(m))))
            m2 = m + [acc]
            if not moments_ok(m2):
                continue
            r = rec(idx + 1, m2)
            if r is not None:
                return r
        return None

    out = rec(0, [d])
    if out == "ABORT":
        return ["(search aborted at node cap)"]
    return out


def self_test():
    """Validate the p_k <-> m_j conversion and the Hankel necessary condition.

    Both the d = 26 and d = 130 kills rest on `moments_ok`, so it is checked
    against genuine Weil numbers (accept) and against planted violations
    (reject).
    """
    print("=" * 74)
    print("SELF-TEST of the power-sum / moment machinery")
    print("=" * 74)
    S = s_coeffs(16)

    def p_from_betas(betas, K):
        return [None] + [sum(sum(S[k][j] * (b ** j) for j in range(k + 1))
                             for b in betas) for k in range(1, K + 1)]

    def m_from_p(p, d, K):
        m = [d]
        for k in range(1, K + 1):
            m.append(p[k] - sum(S[k][j] * m[j] for j in range(k)))
        return m

    # E itself: one beta = t_1 = -1; power sums must be the t_k.
    p = p_from_betas([-1], 8)
    print("  E as a 1-dim'l 'Prym', beta = -1:  p_k =", p[1:],
          " t_k =", T[1:9], " match:", p[1:] == T[1:9])
    assert p[1:] == T[1:9]
    m = m_from_p(p, 1, 8)
    print("  recovered m_j = sum beta^j:", m, " expected:",
          [1] + [(-1) ** k for k in range(1, 9)])
    assert m == [1] + [(-1) ** k for k in range(1, 9)]
    assert moments_ok(m)

    # genuine in-range integer beta sets must be accepted
    import random
    random.seed(7)
    ok_all = True
    for _ in range(40):
        d0 = random.randint(2, 8)
        betas = [random.randint(-2, 2) for _ in range(d0)]   # |beta| <= 2 < 2sqrt2
        m = m_from_p(p_from_betas(betas, 10), d0, 10)
        if not moments_ok(m):
            ok_all = False
            print("  FALSE REJECTION on", betas)
    print("  40 random in-range beta-multisets, all accepted:", ok_all)
    assert ok_all

    # planted violations (one beta = 3 > 2sqrt2 = 2.828...) must be rejected
    rej = 0
    for _ in range(40):
        d0 = random.randint(2, 8)
        betas = [3] + [random.randint(-2, 2) for _ in range(d0 - 1)]
        m = m_from_p(p_from_betas(betas, 10), d0, 10)
        if not moments_ok(m):
            rej += 1
    print(f"  40 planted out-of-range multisets, rejected: {rej}/40")
    assert rej == 40
    print()


def main():
    self_test()
    part_A_B()
    part_C()
    part_D()
    print("=" * 74)
    print("SUMMARY OF THIS SCRIPT")
    print("=" * 74)
    print("* g(E'') = d+1 recomputed independently for types 1 and 2 (A).")
    print("* E'' is an Artin-Schreier Z/2 cover of an elliptic curve isogenous")
    print("  to E; in type 2 it is ordinary, in type 1 its 2-rank is d/2+1 (B).")
    print("* The etale Z/131 cover is NEVER twisted: u = 1 is forced because")
    print("  Z/131 is characteristic in G_geom, so it acts by F_2-automorphisms")
    print("  and Frobenius commutes with it.  Round 2's trace-0 lemma is true")
    print("  as linear algebra but its hypothesis is vacuous here; the real")
    print("  phenomenon is G_arith > G_geom, and e = [G_arith:G_geom] = 1 is")
    print("  forced in types 1 and 2 by the k=1 point count (C).")
    print("* 131 | #E''(F_2^k) + d*t_k for all 131 nmid k is a new, sharp")
    print("  necessary condition; it closes d = 2 on its own (D).")


if __name__ == "__main__":
    main()
