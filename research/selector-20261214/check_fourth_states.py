"""Finite checks for the fourth minimum. Run with Python 3.9+."""

from fractions import Fraction
from itertools import product
from math import gcd, log2
from check_minimizer import finite, octave
from check_second_states import change, require


def cover():
    ordinary = {
        64: (7, 9, 13, 19, 23, 25, 27, 29),
        128: (15, 17, 21, 31, 33, 47, 49, 61, 63),
        256: (43, 125, 127),
    }
    delayed = [(64, 5, 1), (64, 11, 1), (256, 1, 1), (256, 3, 1), (256, 1, 3)]
    count = 0
    for r in range(1, 256, 2):
        direct = sum(r % m in (p, m-p) for m, group in ordinary.items() for p in group)
        near = sum(q*r % m in (p, m-p) for m, p, q in delayed)
        require(direct + near == 1)
        count += direct
    require(count == 106)
    print(count, "ordinary and", 128-count, "delayed residues modulo 256")


def windows(t, c, D, L):
    return [sum(change(t, j-i) << i for i in range(L)) for j in range(D, c)]


def adaptive():
    # Compare raw target arithmetic with the stored state. Include the
    # shortest delay, where several of the stored bits may overlap.
    checked = 0
    for p, q, D, L in [(1, 1, 7, 5), (3, 1, 7, 2), (5, 1, 5, 1), (1, 3, 7, 1)]:
        n, A, H = 1 << (D-L), 1 << L, 1 << (L-1)
        for c in range(D+1, D+5):
            B = 1 << c
            for t in range(B):
                a, b = (t//n) % A, (t >> D) & 1
                old = windows(t, c, D, L)
                h = old[-1] % H
                bits = a+A*b
                require(old[0] == sum(change(bits, L-i) << i for i in range(L)))
                for y, k in product(range(2), repeat=2):
                    g = y ^ (t >> (c-1))
                    T = t//2 + ((y+k) % 2)*(B//2)
                    new = windows(T, c, D, L)
                    require(new == old[1:] + [2*h + (g ^ k)])
                    require((T//n) % A == a//2 + H*b)
                    for s, i in product(range(1-q, p+q+1), range(2)):
                        u = s+t%n
                        j = (u+i+k) % 2
                        S = (s+t%2-q*i+q*j+p*k)//2
                        require(1-q <= S <= p+q)
                        require(S+T%n == (u-q*i+q*j+p*k)//2 + n//2*(a%2))
                        for w in (-3, 1):
                            require(2*(S+T+B*((y+w*k)//2)) ==
                                    s+t+B*y-q*i+q*j+(p+B*w)*k)
                            checked += 1
    print(checked, "adaptive transitions checked")


def transitions():
    checked = 0
    for c in range(6, 11):
        B = 1 << c
        for t in range(B):
            a, b = (t >> 4) & 1, (t >> 5) & 1
            old = sum(change(t, j) for j in range(5, c))
            for y, k in product(range(2), repeat=2):
                T = (t >> 1) + ((y+k) % 2)*(B//2)
                new = sum(change(T, j) for j in range(5, c))
                g = y ^ (t >> (c-1))
                require(new-old == (k ^ g)-(a ^ b))
                for s, i in product(range(13), range(2)):
                    u = s+t%16
                    j = (u+i+k) % 2
                    S = (s+t%2-i+j+11*k)//2
                    require(0 <= S <= 12)
                    require((S+T%16, (T>>4)&1) == ((u-i+j+11*k)//2+8*a, b))
                    for w in (-3, 1):
                        require(2*(S+T+B*((y+w*k)//2)) ==
                                s+t+B*y-i+j+(11+B*w)*k)
                        checked += 1
    print(checked, "delayed 11 transitions checked")


def estimates():
    pairs = [(p, q) for p in range(1, 32, 2) for q in range(1, 32, 2)
             if gcd(p, q) == 1 and (p, q) not in {(1, 1), (3, 1), (5, 1)}]
    require(len(pairs) == 210)
    for model in ("entry", "column"):
        first = finite(12, model, pairs)
        last = finite(16, model, pairs)
        order = sorted(pairs, key=lambda t: last[t]/first[t], reverse=True)
        require(order[0] == (11, 1))
        for t in order[:3]:
            print(model, octave(*t), round(-log2(last[t]/first[t])/4, 9))


if __name__ == "__main__":
    require(Fraction(572, 23) > Fraction(248695, 10000))
    require(Fraction(4951, 199) < Fraction(24880, 1000))
    cover()
    transitions()
    adaptive()
    estimates()
