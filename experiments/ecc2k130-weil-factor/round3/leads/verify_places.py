#!/usr/bin/env python3
"""Verify the local place / gluing combinatorics above p | U_ell.

This is the input to the place-by-place bookkeeping in Theorem A: how many
places of K+ lie above p, which of them are inert in K/K+, and which maximal
ideals of R_0 = Z[pi, pibar] they lie over (the "gluing").

Model.  Let p | U_ell, so alpha^ell = beta^ell in F_p-bar, i.e. beta/alpha is
an ell-th root of unity.  A place of K above p is a Frobenius orbit of pairs
(zeta -> zeta_0^i, alpha -> alpha or beta).

  * inert type (p = -1 mod ell, (-7/p) = -1):  alpha, beta lie in F_{p^2}\F_p
    with beta = alpha^p, and zeta_0 in F_{p^2} with zeta_0^p = zeta_0^-1.
    Frobenius identifies (i, +) with (-i, -), so the places are indexed by
    i in (Z/ell)^x -- exactly ell-1 of them, all with residue degree 2, all
    fixed by complex conjugation, hence all INERT in K/K+.
    Two places i, i' lie over the same maximal ideal of R_0 iff the pairs
    (pi, pibar) agree up to Frobenius, which happens iff i' = -i + j where
    zeta_0^j = beta/alpha.  That involution of Z/ell has one fixed point
    i = j/2 (the SELF-GLUED place v0), sends i = j to 0 which is not a place
    (the FREE place), and pairs up the remaining ell-3 labels.

  * split type (p = 1 mod ell, (-7/p) = +1): everything lies in F_p, there are
    2(ell-1) places of residue degree 1, and conjugation has no fixed place.

Pure Python; F_{p^2} is built by hand as F_p[x]/(x^2+x+2).
"""
import sys
from arith_lib import jacobi, lucas_UV, factor

OK = True


def check(label, cond, extra=""):
    global OK
    OK = OK and bool(cond)
    print(("  [ok] " if cond else "  [FAIL] ") + label + (("  " + extra) if extra else ""))


class F2p:
    """F_{p^2} = F_p[x]/(x^2 + x + 2), elements (a, b) = a + b*x."""

    def __init__(self, p):
        assert jacobi(-7, p) == -1, "x^2+x+2 must be irreducible mod p"
        self.p = p

    def mul(self, u, v):
        p = self.p
        a, b = u
        c, d = v
        # (a+bx)(c+dx) = ac + (ad+bc) x + bd x^2 ; x^2 = -x-2
        hi = b * d % p
        return ((a * c - 2 * hi) % p, (a * d + b * c - hi) % p)

    def pow(self, u, e):
        r = (1, 0)
        while e:
            if e & 1:
                r = self.mul(r, u)
            u = self.mul(u, u)
            e >>= 1
        return r

    def inv(self, u):
        # u^(p^2-1) = 1
        return self.pow(u, self.p * self.p - 2)


print("=" * 78)
print("Place and gluing structure above p | U_ell")
print("=" * 78)

CASES = [(11, 23), (17, 271), (19, 457), (29, 8641), (37, 73), (37, 2663),
         (131, 263), (131, 146505763881528721)]

for ell, p in CASES:
    Ue, _ = lucas_UV(ell)
    typ = ("inert" if (p % ell == ell - 1 and jacobi(-7, p) == -1)
           else "split" if (p % ell == 1 and jacobi(-7, p) == 1) else "OTHER")
    print()
    print("ell = %d, p = %d   (%s type)" % (ell, p, typ))
    check("p divides U_%d" % ell, Ue % p == 0)
    if typ == "inert":
        F = F2p(p)
        alpha = (0, 1)                       # x, a root of x^2+x+2
        beta = F.pow(alpha, p)
        check("beta = alpha^p is the other root (alpha+beta = -1, alpha*beta = 2)",
              tuple((a + b) % p for a, b in zip(alpha, beta)) == ((p - 1) % p, 0)
              and F.mul(alpha, beta) == (2 % p, 0))
        ratio = F.mul(beta, F.inv(alpha))
        check("beta/alpha is an ell-th root of unity (because p | U_ell)",
              F.pow(ratio, ell) == (1, 0))
        # a primitive ell-th root of unity in F_{p^2}: ell | p+1 here
        check("ell divides p+1 (p = -1 mod ell), so mu_ell lies in F_{p^2} "
              "and zeta_0^p = zeta_0^-1", (p + 1) % ell == 0)
        z0 = None
        g = (1, 1)
        while z0 is None:
            cand = F.pow(g, (p * p - 1) // ell)
            if cand != (1, 0):
                z0 = cand
            g = (g[0] + 1, g[1])
        check("zeta_0 is a primitive ell-th root of unity",
              F.pow(z0, ell) == (1, 0) and z0 != (1, 0))
        check("zeta_0^p = zeta_0^-1", F.pow(z0, p) == F.inv(z0))
        j = None
        cur = (1, 0)
        for e in range(ell):
            if cur == ratio:
                j = e
                break
            cur = F.mul(cur, z0)
        print("    beta/alpha = zeta_0^j with j =", j)
        check("j is found and j != 0 (alpha != beta)", j is not None and j != 0)
        # the involution i -> -i + j on Z/ell, restricted to the ell-1 places
        labels = [i for i in range(1, ell)]
        selfglued = [i for i in labels if (-i + j) % ell == i]
        free = [i for i in labels if (-i + j) % ell == 0]
        paired = [i for i in labels if i not in selfglued and i not in free]
        print("    places of K above p (= places of K+, all inert in K/K+): %d"
              % len(labels))
        print("    self-glued: %s   free: %s   in glued pairs: %d (%d pairs)"
              % (selfglued, free, len(paired), len(paired) // 2))
        check("exactly one self-glued place v0", len(selfglued) == 1)
        check("exactly one free place", len(free) == 1)
        check("the remaining ell-3 places form (ell-3)/2 glued pairs",
              len(paired) == ell - 3 and len(paired) % 2 == 0)
        check("number of places = ell - 1 = 1 + 1 + 2*(ell-3)/2",
              len(labels) == ell - 1 == 1 + 1 + (ell - 3))
        check("local index [O_K : R_0]_p = p^(1 + 2*(ell-3)/2) = p^(ell-2)",
              1 + 2 * ((ell - 3) // 2) == ell - 2)
        # at the self-glued place, pi = pibar and the common value lies in F_p
        i0 = selfglued[0]
        zi = F.pow(z0, i0)
        pi_res = F.mul(alpha, zi)
        pibar_res = F.mul(beta, F.inv(zi))
        check("at v0 the residues of pi and pibar coincide",
              pi_res == pibar_res)
        check("that common residue lies in F_p (so R_0/m = F_p while "
              "O_K/v0 = F_{p^2}: local index p)", pi_res[1] == 0)
        check("the common residue lambda satisfies lambda^2 = 2 mod p",
              F.mul(pi_res, pi_res) == (2 % p, 0))
        print("    lambda = pi = pibar mod v0 :", pi_res[0])
        # at a glued place the residue is NOT in F_p
        if paired:
            i1 = paired[0]
            z1 = F.pow(z0, i1)
            check("at a glued (non-self-glued) place the residue of pi is not "
                  "in F_p", F.mul(alpha, z1)[1] != 0)
    else:
        check("p = 1 mod ell and (-7/p) = +1: p splits completely in K, "
              "giving 2(ell-1) places of residue degree 1",
              p % ell == 1 and jacobi(-7, p) == 1)
        print("    all places above p are split in K/K+, so every local "
              "Hilbert symbol (r,-7)_v there is +1")

print()
print("=" * 78)
print("Two auxiliary facts used in the corollaries at ell = 131")
print("=" * 78)
# Z[pi, pibar, zeta] = O_K : pi = alpha*zeta so alpha = pi*zeta^{-1}, and
# O_K = Z[zeta_ell] (x) Z[alpha] because disc(Q(zeta_ell)) and disc(Q(sqrt-7))
# are coprime.
for ell in (11, 17, 19, 29, 37, 131):
    d1 = ell ** (ell - 2)
    d2 = 7
    from math import gcd
    check("gcd(disc Q(zeta_%d), disc Q(sqrt-7)) = 1, so O_K = Z[zeta] (x) Z[alpha] "
          "and Z[pi, pibar, zeta] = O_K  (ell = %d)" % (ell, ell),
          gcd(d1, d2) == 1)
# the real places contribute +1 in total because ell - 1 is even
for ell in (3, 5, 11, 13, 17, 19, 29, 37, 131):
    check("K+ has ell-1 real places and ell-1 is even (ell = %d): a totally "
          "negative r contributes (-1)^(ell-1) = +1" % ell, (ell - 1) % 2 == 0)

print()
print("=" * 78)
print("ALL CHECKS PASSED" if OK else "SOME CHECKS FAILED")
print("=" * 78)
sys.exit(0 if OK else 1)
