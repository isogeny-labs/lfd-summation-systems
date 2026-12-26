#!/usr/bin/env python3
"""How much of a monomial factor base survives one Frobenius step.

The orbit column reduction of experiments/ic-rootfind-yield/frob_orbits.py
pays only when many factor-base points share a Frobenius orbit. For a
monomial V = <1, w, ..., w^(k-1)> that means V meeting its own images:
dim(V ∩ phi^j(V)) large for several j. This measures that exactly, by
linear algebra over F_2 in F_(2^n).
"""
import sys


def _pdeg(a):
    return a.bit_length() - 1


def _pmod(a, m):
    dm = _pdeg(m)
    while a.bit_length() - 1 >= dm and a:
        a ^= m << (_pdeg(a) - dm)
    return a


def _pgcd(a, b):
    while b:
        a, b = b, _pmod(a, b)
    return a


def irreducible(n):
    """Lowest-weight irreducible polynomial of degree n over F_2, as an int.

    f is irreducible iff x^(2^n) == x mod f and gcd(x^(2^(n/p)) - x, f) == 1
    for every prime p dividing n.
    """
    pr = []
    m = n
    d = 2
    while d * d <= m:
        if m % d == 0:
            pr.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        pr.append(m)

    for c in range(1, 1 << min(n, 24)):
        if not c & 1:                      # needs a nonzero constant term
            continue
        if bin(c).count("1") % 2:          # total terms must be odd, or (x+1) | f
            continue
        f = (1 << n) | c

        def sq(a):
            r = 0
            b = a
            sh = 0
            while b:
                if b & 1:
                    r ^= a << sh
                b >>= 1
                sh += 1
            return _pmod(r, f)

        v = 2
        for _ in range(n):
            v = sq(v)
        if v != 2:
            continue
        if all(_pgcd(f, _frob_steps(2, n // p, sq) ^ 2) == 1 for p in pr):
            return f
    raise RuntimeError(f"no irreducible of degree {n} found")


def _frob_steps(v, times, sq):
    for _ in range(times):
        v = sq(v)
    return v


def rank(vs, n):
    piv, r = {}, 0
    for v in vs:
        for b in range(n - 1, -1, -1):
            if not (v >> b) & 1:
                continue
            if b in piv:
                v ^= piv[b]
            else:
                piv[b] = v
                r += 1
                break
    return r


def main(cells):
    print(f"{'n':>4} {'k':>3} {'j=1,2,3':>13} {'max j>0':>8} "
          f"{'predicted':>9} {'mismatch':>7} {'sharing':>10}")
    for (n, k) in cells:
        mod = irreducible(n)

        def mul(a, b):
            r = 0
            while b:
                if b & 1:
                    r ^= a
                b >>= 1
                a <<= 1
                if (a >> n) & 1:
                    a ^= mod
            return r

        w = 2
        basis = [1]
        for _ in range(k - 1):
            basis.append(mul(basis[-1], w))
        best, prof, mism = 0, [], 0
        for j in range(1, n):
            img = []
            for v in basis:
                t = v
                for _ in range(j):
                    t = mul(t, t)
                img.append(t)
            # dim(A cap B) = dim A + dim B - dim(A + B)
            d = rank(basis, n) + rank(img, n) - rank(basis + img, n)
            best = max(best, d)
            if (k - 1) * (2 ** j) < n:          # no wraparound: formula applies
                pred = (k - 1) // (2 ** j) + 1
                if pred != d:
                    mism += 1
            if j <= 3:
                prof.append(d)
        # a V-point lies in an orbit with another V-point only via such overlap
        frac = best - k                      # log2 of the sharing fraction
        print(f"{n:>4} {k:>3} {str(prof):>13} {best:>8} "
              f"{(k - 1) // 2 + 1:>9} {mism:>7} {'2^' + str(frac):>10}")
    return 0


if __name__ == "__main__":
    cells = [(11, 4), (13, 5), (17, 6), (19, 7), (23, 8), (29, 12), (31, 10)]
    sys.exit(main(cells))
