#!/usr/bin/env python3
"""Verify the quadratic root-membership lift of SCREEN.md.

The screen asserts two things and leaves both unchecked:

  (1) F(g,z) = x(z)^2 + e1(g) x(z) + e2(g) has Boolean degree at most TWO
      in (g,z), with no g_i g_j and no z_i z_j terms;
  (2) its solutions project onto exactly the LRF relations -- the g for
      which both roots of Z^2 + e1(g) Z + e2(g) lie in V.

Both are checked here against the native LRF path in csd.ic_rootfind, on
real targets, by exact computation over F_2.

Claim (1) is checked by extracting the multilinear coefficients from
evaluations and then re-evaluating at random points: an exact identity
test, not a sample of agreement.

Claim (2) is checked by brute force over z for every g, independently of
the root formula LRF uses.
"""
import argparse
import random
import sys

sys.path.insert(0, ".")
from csd import ic_rootfind as rf          # noqa: E402
from csd import ic_dreg as I               # noqa: E402

TAILS = {17: (1 << 3) | 1, 19: (1 << 5) | (1 << 2) | (1 << 1) | 1,
         23: (1 << 5) | 1, 29: (1 << 2) | 1, 31: (1 << 3) | 1}


def build(n, k, seed):
    F = I.GF2n(n, (1 << n) | TAILS[n])
    rng = random.Random(seed)
    b = rng.randrange(1, 1 << n)
    E = I.BinaryCurve(F, 0, b)
    basis = [1 << i for i in range(k)]
    return F, E, basis, rf.Solver(E, basis), rng


def system(F, E, S, basis, k, T):
    """The LRF affine solution space for target T, or None."""
    Qf = lambda x: rf._apply(S.Q, x)
    pif = lambda x: rf._apply(S.pi, x)
    top = S.w - 1
    xT, yT = T
    if xT == 0:
        return None
    ym = yT ^ xT
    c1 = E.a ^ xT
    c2 = F.mul(F.sq(ym) ^ E.b, F.inv(xT))
    cols = [pif(F.mul(xT, Qf(v) ^ v)) | (F.trace(v) << top) for v in basis] + [pif(xT)]
    rhs = pif(F.mul(xT, Qf(c1) ^ c1)) ^ 0
    rhs = pif(F.mul(xT, Qf(c1) ^ c1) ^ c2) | (F.trace(c1) << top)
    sol = I._f2_solve(cols, rhs, S.w)
    if sol is None:
        return None
    part, ker = sol
    return part, ker, c1, c2, xT


def e1e2(F, E, S, basis, k, ctx, g):
    """(e1, e2) at kernel coordinate vector g (an int bitmask of length delta)."""
    part, ker, c1, c2, xT = ctx
    Qf = lambda x: rf._apply(S.Q, x)
    s = part
    mm = g
    while mm:
        s ^= ker[(mm & -mm).bit_length() - 1]
        mm &= mm - 1
    e1 = 0
    for i in range(k):
        if (s >> i) & 1:
            e1 ^= basis[i]
    eps = (s >> k) & 1
    lam = Qf(e1 ^ c1) ^ eps
    e2 = F.mul(xT, F.sq(lam)) ^ c2
    return e1, e2


def Fval(F, basis, k, e1, e2, z):
    """F(g,z) = x(z)^2 + e1 x(z) + e2, as an element of F_(2^n)."""
    x = 0
    for j in range(k):
        if (z >> j) & 1:
            x ^= basis[j]
    return F.sq(x) ^ F.mul(e1, x) ^ e2


def check_degree_two(F, E, S, basis, k, ctx, delta, rng, trials=64):
    """Extract multilinear coefficients, then test the identity at random points."""
    ev = lambda g, z: Fval(F, basis, k, *e1e2(F, E, S, basis, k, ctx, g), z)
    const = ev(0, 0)
    cg = [ev(1 << i, 0) ^ const for i in range(delta)]
    cz = [ev(0, 1 << j) ^ const for j in range(k)]
    cgz = [[ev(1 << i, 1 << j) ^ ev(1 << i, 0) ^ ev(0, 1 << j) ^ const
            for j in range(k)] for i in range(delta)]
    # pure quadratic terms the screen says are absent
    gg = zz = 0
    for i in range(delta):
        for i2 in range(i):
            if ev((1 << i) | (1 << i2), 0) ^ ev(1 << i, 0) ^ ev(1 << i2, 0) ^ const:
                gg += 1
    for j in range(k):
        for j2 in range(j):
            if ev(0, (1 << j) | (1 << j2)) ^ ev(0, 1 << j) ^ ev(0, 1 << j2) ^ const:
                zz += 1
    bad = 0
    for _ in range(trials):
        g = rng.randrange(1 << delta) if delta else 0
        z = rng.randrange(1 << k)
        pred = const
        for i in range(delta):
            if (g >> i) & 1:
                pred ^= cg[i]
        for j in range(k):
            if (z >> j) & 1:
                pred ^= cz[j]
        for i in range(delta):
            if not (g >> i) & 1:
                continue
            for j in range(k):
                if (z >> j) & 1:
                    pred ^= cgz[i][j]
        if pred != ev(g, z):
            bad += 1
    return bad, gg, zz


def lrf_good(F, E, S, basis, k, ctx, delta):
    """The native LRF relation set: g whose quadratic has both roots in V."""
    Qf = lambda x: rf._apply(S.Q, x)
    out = set()
    for g in range(1 << delta):
        e1, e2 = e1e2(F, E, S, basis, k, ctx, g)
        if e1 == 0:
            r0 = F.sqrt(e2)
            ok = rf._apply(S.chk, r0) == 0
        else:
            dd = F.mul(e2, F.inv(F.sq(e1)))
            if F.trace(dd):
                ok = False
            else:
                x1 = F.mul(e1, Qf(dd))
                ok = (rf._apply(S.chk, x1) == 0 and rf._apply(S.chk, x1 ^ e1) == 0)
        if ok:
            out.add(g)
    return out


def lift_good(F, E, S, basis, k, ctx, delta):
    """{g : exists z with F(g,z) = 0}, by F_2 linear algebra.

    x -> x^2 + e1 x is F_2-linear, so restricted to V it is a linear map
    with k columns, and F(g,z) = 0 asks whether e2 is in its image. This
    never forms a square root, a trace or the Q map, so it is independent
    of the route native LRF takes to the same answer.
    """
    out = set()
    for g in range(1 << delta):
        e1, e2 = e1e2(F, E, S, basis, k, ctx, g)
        cols = [F.sq(v) ^ F.mul(e1, v) for v in basis]
        piv = {}
        for idx, c in enumerate(cols):
            v, tag = c, 1 << idx
            for b in sorted(piv, reverse=True):
                if (v >> b) & 1:
                    v ^= piv[b][0]
                    tag ^= piv[b][1]
            if v:
                piv[v.bit_length() - 1] = (v, tag)
        r = e2
        for b in sorted(piv, reverse=True):
            if (r >> b) & 1:
                r ^= piv[b][0]
        if r == 0:
            out.add(g)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", default="17:6,19:7,23:8")
    ap.add_argument("--targets", type=int, default=12)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--want-delta", type=int, default=None,
                    help="only accept systems of exactly this delta")
    a = ap.parse_args()

    print(f"{'n':>3} {'k':>3} {'delta':>5} {'systems':>7} {'deg2 fail':>9} "
          f"{'g_ig_j':>7} {'z_iz_j':>7} {'LRF=lift':>9} {'relations':>9}")
    for cell in a.cells.split(","):
        n, k = (int(v) for v in cell.split(":"))
        F, E, S, basis, rng = (lambda t: (t[0], t[1], t[3], t[2], t[4]))(build(n, k, a.seed))
        tot = dgf = ggt = zzt = agree = rels = 0
        deltas = []
        tried = 0
        while tot < a.targets and tried < a.targets * 400:
            tried += 1
            R = E.random_point(rng)
            x3 = rng.randrange(1, 1 << k)
            e = 0
            for i in range(k):
                if (x3 >> i) & 1:
                    e ^= basis[i]
            P3 = E.lift_x(e)
            if P3 is None:
                continue
            T = E.add(R, E.neg(P3))
            ctx = system(F, E, S, basis, k, T)
            if ctx is None:
                continue
            delta = len(ctx[1])
            if a.want_delta is not None:
                if delta != a.want_delta:
                    continue
            elif delta > 10:
                continue
            tot += 1
            deltas.append(delta)
            bad, gg, zz = check_degree_two(F, E, S, basis, k, ctx, delta, rng)
            dgf += bad
            ggt += gg
            zzt += zz
            a1 = lrf_good(F, E, S, basis, k, ctx, delta)
            a2 = lift_good(F, E, S, basis, k, ctx, delta)
            agree += (a1 == a2)
            rels += len(a1)
        dmean = sum(deltas) / len(deltas) if deltas else 0
        print(f"{n:>3} {k:>3} {dmean:>5.1f} {tot:>7} {dgf:>9} {ggt:>7} {zzt:>7} "
              f"{str(agree) + '/' + str(tot):>9} {rels:>9}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
