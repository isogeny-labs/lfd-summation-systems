#!/usr/bin/env python3
"""ell=5 construction test: is there a genus-5 HYPERELLIPTIC curve over F_2 with
Jac ~ E_0 x A_5, i.e. zeta signature N_1..N_6 = (3,5,9,17,88,65)?

This is the smallest arithmetically-possible primitive-root analog of the
ECC2K-130 window (2 is a primitive root mod 5; t_5 = -11 < 0 so N_5 >= 0).
A hit would be a template to lift; a clean miss rules out the hyperelliptic
realisation at ell=5 (partial: non-hyperelliptic genus-5 curves are not scanned).

Model: imaginary char-2 hyperelliptic  y^2 + h(x) y = f(x),  deg f = 11,
deg h <= 5  (genus 5, one rational point at infinity), AND the split model
deg f = 12, deg h = 6 (two points at infinity) as a second pass.

GF(2^k) via fixed irreducible polynomials; elements are ints (bit vectors).
Exact; no CAS.
"""

# irreducible polynomials over F_2 (as bitmask of degree k), for k=1..6
IRR = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000011}


def gfmul(a, b, k):
    red = IRR[k]
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & (1 << k):
            a ^= red
    return r


def trace(a, k):
    # Tr_{F_2^k / F_2}(a) = sum_{i=0}^{k-1} a^(2^i)
    s = 0
    x = a
    for _ in range(k):
        s ^= x
        x = gfmul(x, x, k)
    return s & 1


def polyeval(coeffs, x, k):
    # coeffs low->high, Horner in GF(2^k)
    r = 0
    for c in reversed(coeffs):
        r = gfmul(r, x, k) ^ (c & 1 if x == 0 else c)  # c in {0,1} embedded
    return r


def polyeval2(coeffs, x, k):
    r = 0
    for c in reversed(coeffs):
        r = gfmul(r, x, k)
        if c:
            r ^= 1  # constant 1 element of F_2^k is integer 1
    return r


def affine_count(hc, fc, k):
    """# affine points of y^2+h y=f over F_2^k, h=hc coeffs, f=fc coeffs."""
    n = 0
    for x in range(1 << k):
        hx = polyeval2(hc, x, k)
        fx = polyeval2(fc, x, k)
        if hx == 0:
            n += 1                      # y^2 = fx has exactly one root (Frobenius)
        else:
            # z^2+z = fx/hx^2 ; 2 solutions iff Trace=0
            h2 = gfmul(hx, hx, k)
            inv = pow_inv(h2, k)
            if trace(gfmul(fx, inv, k), k) == 0:
                n += 2
    return n


def pow_inv(a, k):
    # a^(2^k - 2)
    return pow_gf(a, (1 << k) - 2, k)


def pow_gf(a, e, k):
    r = 1
    while e:
        if e & 1:
            r = gfmul(r, a, k)
        a = gfmul(a, a, k)
        e >>= 1
    return r


TARGET = {1: 3, 2: 5, 3: 9, 4: 17, 5: 88, 6: 65}


def counts_imaginary(hc, fc):
    """N_k = 1 (infinity) + affine, for the imaginary model deg f = 11."""
    out = {}
    for k in range(1, 7):
        out[k] = 1 + affine_count(hc, fc, k)
    return out


def main():
    import itertools
    print("ell=5 target zeta signature N_1..N_6 =", [TARGET[k] for k in range(1, 7)])
    print("Scanning imaginary genus-5 hyperelliptic y^2+h y=f, deg f=11, deg h<=5 ...")

    hits = []
    # quick cascade: check N_1, then N_2, ... to prune fast.
    # h: degree <= 5 -> 6 bits (coeffs c0..c5); f: degree 11, c11=1, c0..c10 free -> 11 bits
    nscanned = 0
    for hbits in range(1 << 6):
        hc = [(hbits >> i) & 1 for i in range(6)]
        for fbits in range(1 << 11):
            fc = [(fbits >> i) & 1 for i in range(11)] + [1]  # c0..c10, c11=1
            nscanned += 1
            # N_1 filter
            if 1 + affine_count(hc, fc, 1) != TARGET[1]:
                continue
            ok = True
            cs = {1: TARGET[1]}
            for k in range(2, 7):
                v = 1 + affine_count(hc, fc, k)
                cs[k] = v
                if v != TARGET[k]:
                    ok = False
                    break
            if ok:
                hits.append((hc, fc, dict(cs)))
                print("  HIT:", hc, fc, cs)
    print(f"scanned {nscanned} (h,f) pairs; hits: {len(hits)}")

    if not hits:
        print()
        print("NO imaginary genus-5 hyperelliptic curve over F_2 has the target zeta.")
        print("(Partial: split model and non-hyperelliptic genus-5 curves not scanned here.)")
    print("DONE")


if __name__ == "__main__":
    main()
