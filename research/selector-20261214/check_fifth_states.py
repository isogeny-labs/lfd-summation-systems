"""Independent partition and low-digit checks for the proposed fifth minimum."""

from fractions import Fraction
from itertools import product
from math import gcd
from check_second_states import require
from check_fourth_states import windows


def partition():
    ordinary = {
        64: (7, 9, 13, 19, 23, 25, 27, 29),
        128: (31, 33, 47, 49, 59, 61),
        256: (43, 63, 65, 111, 113, 125, 127),
        512: (85,),
    }
    delayed = [(64, 11, 1), (128, 21, 1), (128, 5, 1),
               (256, 15, 1), (256, 17, 1), (512, 1, 3)]
    unresolved = set()
    for r in range(1, 512, 2):
        count = sum(r % m in (p, m-p) for m, group in ordinary.items() for p in group)
        count += sum(q*r % m in (p, m-p) for m, p, q in delayed)
        require(count <= 1)
        if not count:
            unresolved.add(r)
    require(unresolved == {r for r in range(512) if r % 256 in (1, 3, 253, 255)})
    print("Unresolved modulo 512, apart from exact exceptions", sorted(unresolved))


def delayed_checks():
    count = 0
    for p, q, D in [(21, 1, 6), (15, 1, 7), (17, 1, 7), (5, 1, 6), (1, 3, 8)]:
        n = 1 << (D-1)
        for c in range(D+1, D+4):
            B = 1 << c
            for t in range(B):
                a, b = t//n % 2, t//(2*n) % 2
                old = windows(t, c, D, 1)
                for y, k in product((0, 1), repeat=2):
                    g = y ^ (t >> (c-1))
                    # Negative w exercises signed quotient and remainder.
                    T = t//2 + (B//2)*((y-3*k) % 2)
                    require(windows(T, c, D, 1) == old[1:] + [k ^ g])
                    require(old[0] == a ^ b and T//n % 2 == b)
                    for s, i in product(range(1-q, p+q+1), range(2)):
                        u = s+t%n
                        j = (u+i+k) % 2
                        S = (s+t%2-q*i+q*j+p*k)//2
                        require(1-q <= S <= p+q)
                        require(S+T%n == (u-q*i+q*j+p*k)//2+(n//2)*a)
                        require(2*(S+T+B*((y-3*k)//2)) == s+t+B*y-q*i+q*j+(p-3*B)*k)
                        count += 1
    print(count, "delayed transitions checked")


if __name__ == "__main__":
    pairs = [(p, q) for p in range(1, 32, 2) for q in range(1, 32, 2)
             if gcd(p, q) == 1 and (q != 1 or p not in (1, 3, 5, 11, 15, 21))]
    require(len(pairs) == 207)
    require(Fraction(497, 20) < Fraction(248535, 10000) < Fraction(4921, 198)
            < Fraction(1019, 41) < Fraction(2635, 106))
    partition()
    delayed_checks()
