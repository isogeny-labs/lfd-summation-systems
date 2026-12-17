"""Finite integer enclosures for exact odd centers. See center_enclosure.md."""
from fractions import Fraction
from math import isqrt
from random import Random

from check_row_products import data, matrices, require
from check_width3_guard import check as incidence


H = Fraction(2725, 16)


def bits(p):
    require(p > 0 and p % 2)
    return (p-1).bit_length()


def mass(p, n):
    """Integer upper approximation of the target-zero Frobenius sum."""
    require(n >= 1)
    m = 1 << n
    v = data(n)[0]
    w = [isqrt(x-1)+1 for x in v]
    require(all(4 <= x <= y*y and 4*y*y <= 9*x for x, y in zip(v, w)))
    return sum(v[k]*w[j]*w[(j+p*k) % m] for k in range(m) for j in range(m))


def enclosure(p, n):
    """Bounds for R(p)^n under the hypothesis R(p) <= 25."""
    loss = 5 << bits(p)
    a = mass(p, n)
    direct = 48*4*a/(9*H*loss*25**3)
    aggregate = 30*4*a/(9*H*80*25**3) * Fraction(32, 41)**bits(p)
    return max(direct, aggregate), 2*a


def quadratic_sum():
    # Add 36 times the rank-one determinant and subtract 24 times the norm.
    words = matrices(3)
    gram = [[sum(m[i]*m[j] for m in words) for j in range(4)] for i in range(4)]
    for i in range(4):
        gram[i][3-i] += 18 if i in (0, 3) else -18
        gram[i][i] -= 24
    require(gram == [row[::-1] for row in gram[::-1]])
    for sign in (1, -1):
        def entry(i, j):
            return gram[i][j]+sign*gram[i][3-j]
        require(entry(0, 0) > 0 and entry(0, 1) == entry(1, 0))
        require(entry(0, 0)*entry(1, 1)-entry(0, 1)**2 == 60)


def guards():
    rng = Random(683)
    triples = joins = 0
    words = matrices(3)

    def good(row, col, word):
        a, b = row
        c, d = col
        x, y, z, h = words[word]
        dot = a*(x*c+y*d) + b*(z*c+h*d)
        return 2725*dot**2 >= 16*(a*a+b*b)*(c*c+d*d)

    def row(mat, i):
        return mat[2*i:2*i+2]

    for p in (13, 127, 129, 255, 257, 511, 513, 1023, 1025):
        loss = 5 << bits(p)
        for t in range(p+1):
            # Both possible new first rows are tested on both sides of
            # the wrap. The other two data words stay fixed.
            n = rng.randrange(1, 12)
            q = 1 << n
            mats = matrices(n)
            j, k = rng.randrange(q), rng.randrange(q)
            i = (j+p*k) % q
            cols = [rng.choice(matrices(8))[rng.randrange(2)::2] for _ in range(2)]
            rj = row(mats[j], rng.randrange(2))
            v = data(n)[0]
            for x in range(8):
                count = 0
                for choice in range(4):
                    hits = 0
                    for y in range(8):
                        s, u = divmod(t+p*x+y, 8)
                        out, shifted = divmod(s+j+p*k, q)
                        require(shifted == (i+s) % q and 0 <= s <= p and 0 <= out <= p)
                        require(t-(u+8*shifted)+(y+8*j)+p*(x+8*k) == 8*q*out)
                        require(v[i] <= loss**2*v[shifted])
                        ri = row(mats[shifted], (choice >> (s % 2)) & 1)
                        hits += good(rj, cols[1], y) and good(ri, cols[0], u)
                        triples += 1
                    require(hits >= 2)
                    count += hits
                require(count >= 8)
                joins += 1
    print(triples, "guard triples checked in", joins, "groups")


def examples():
    incidence()
    quadratic_sum()
    guards()
    require(Fraction(2*9*5*25**3, 4*48)*H < 2**21)
    for c in range(3, 10):
        for n in range(1, c+1):
            require(mass(2**c-1, n) == mass(1, n) == mass(2**c+1, n))
    for p in (127, 255, 257, 511, 513, 1023, 1025):
        for n in range(1, 10):
            lo, hi = enclosure(p, n)
            require(hi/lo < 2**(21+bits(p)))
            require((hi/lo)**25 < 2**(625+9*bits(p)))
            require(lo < Fraction(1762, 71)**n < hi)
        print(p, "width 9 upper bound for the ninth power", hi)


if __name__ == "__main__":
    examples()
