"""Finite checks for the proposed fourth minimum. Run with Python 3.9+."""

from fractions import Fraction
from itertools import product
from math import gcd, log2
from check_minimizer import finite, octave
from check_second_states import change, require


def cover():
    # The first class below includes the two exact signed centers.
    classes = [(64, 11), (32, 7), (128, 53), (128, 61), (256, 43)]
    covered = [r for r in range(1, 256, 2)
               if any(r % m in (p, m-p) for m, p in classes)]
    require(len(covered) == 30)
    require(all(r % 64 in (11, 53) for r in covered if r % 128 in (53, 75)))
    print("covered residues including centers", len(covered), "of 128")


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
    require(Fraction(572, 23) > Fraction(24868, 1000))
    require(Fraction(4951, 199) < Fraction(24880, 1000))
    cover()
    transitions()
    estimates()
