#!/usr/bin/env python3
"""Exact classification of Frobenius-invariant F_2-subspaces of F_(2^n).

As an F_2[phi]-module with phi = squaring, F_(2^n) is F_2[X]/(X^n - 1)
(normal basis theorem). Its submodules are the ideals, one per divisor of
X^n - 1, and over F_2 the irreducible factors of X^n - 1 for odd n are in
bijection with the 2-cyclotomic cosets mod n, an irreducible of degree
|coset| per coset. So the set of attainable invariant dimensions is exactly
the set of subset sums of the coset sizes.

This is a classification, not a search: it says which k admit a
phi-invariant subspace of dimension k, for every k at once.
"""
import sys


def cosets(n):
    """2-cyclotomic cosets mod n."""
    seen, out = set(), []
    for s in range(n):
        if s in seen:
            continue
        c, x = [], s
        while x not in seen:
            seen.add(x)
            c.append(x)
            x = (2 * x) % n
        out.append(sorted(c))
    return out


def attainable_dims(sizes):
    """Every subset sum of the coset sizes: the invariant dimensions."""
    reach = {0}
    for s in sizes:
        reach |= {r + s for r in reach}
    return sorted(reach)


def order_of_2(n):
    o, x = 1, 2 % n
    while x != 1:
        x = (2 * x) % n
        o += 1
    return o


def main(ns):
    print(f"{'n':>5} {'ord_n(2)':>9} {'#cosets':>8} {'coset sizes':>22} "
          f"{'invariant dims':>28}")
    for n in ns:
        cs = cosets(n)
        sizes = sorted(len(c) for c in cs)
        dims = attainable_dims(sizes)
        shown = str(sizes) if len(sizes) <= 6 else f"[1] + {len(sizes)-1} x {sizes[-1]}"
        dshown = str(dims) if len(dims) <= 8 else f"{dims[:4]}..{dims[-3:]} ({len(dims)})"
        print(f"{n:>5} {order_of_2(n):>9} {len(cs):>8} {shown:>22} {dshown:>28}")
    return 0


if __name__ == "__main__":
    ns = [int(a) for a in sys.argv[1:]] or [11, 13, 17, 19, 23, 29, 31, 131]
    sys.exit(main(ns))
