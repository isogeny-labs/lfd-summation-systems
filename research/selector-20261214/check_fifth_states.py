"""Independent partition and low-digit checks for the fifth minimum."""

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
               (256, 15, 1), (256, 17, 1), (512, 1, 3), (256, 1, 1), (256, 3, 1)]
    for r in range(1, 512, 2):
        count = sum(r % m in (p, m-p) for m, group in ordinary.items() for p in group)
        count += sum(q*r % m in (p, m-p) for m, p, q in delayed)
        require(count == 1)
    print("All 256 odd residues modulo 512 partitioned")


def delayed_checks():
    count = 0
    for p, q, D in [(21, 1, 6), (15, 1, 7), (17, 1, 7), (5, 1, 6), (1, 3, 8), (3, 1, 7)]:
        L = 2 if p == 3 else 1
        A = 1 << L
        n = 1 << (D-L)
        for c in range(D+1, D+4):
            B = 1 << c
            for t in range(B):
                a, b = t//n % A, t//(A*n) % 2
                old = windows(t, c, D, L)
                h = old[-1] % (A//2)
                require(old[0] == windows(a+A*b, L+1, L, L)[0])
                for y, k in product((0, 1), repeat=2):
                    g = y ^ (t >> (c-1))
                    # Negative w exercises signed quotient and remainder.
                    T = t//2 + (B//2)*((y-3*k) % 2)
                    require(windows(T, c, D, L) == old[1:] + [2*h+(k ^ g)])
                    require(T//n % A == a//2 + b*(A//2))
                    for s, i in product(range(1-q, p+q+1), range(2)):
                        u = s+t%n
                        j = (u+i+k) % 2
                        S = (s+t%2-q*i+q*j+p*k)//2
                        require(1-q <= S <= p+q)
                        require(S+T%n == (u-q*i+q*j+p*k)//2+(n//2)*(a%2))
                        require(2*(S+T+B*((y-3*k)//2)) == s+t+B*y-q*i+q*j+(p-3*B)*k)
                        count += 1
    print(count, "delayed transitions checked")


def linked_checks():
    # Compare the linked prediction with raw target arithmetic, including
    # both choices of w_1, negative high parts and overlapping bit windows.
    count = 0
    for c in range(8, 12):
        B = 1 << c
        for t in range(B):
            a, b = (t >> 2) % 32, (t >> 7) % 2
            old = windows(t, c, 7, 5)
            h = old[-1] % 16
            require(old[0] == windows(a+32*b, 6, 5, 5)[0])
            require(windows(B-1-t, c, 7, 5) == old)
            for w, y, k in product((-3, 3), range(4), range(2)):
                w1 = (w >> 1) & 1
                e, l = (y & 1) ^ w1, (t >> (c-1)) ^ w1
                z = (y >> 1) ^ w1
                Y, v = divmod(y+w*k, 2)
                T = t//2 + (B//2)*v
                delta = e ^ l ^ k
                require(windows(T, c, 7, 5) == old[1:] + [2*h+delta])
                require(((Y & 1) ^ w1, v ^ w1) == (z ^ (e & k), e ^ k))
                require((T >> 2) % 32 == a//2 + 16*b)
                for s, i in product(range(3), range(2)):
                    u = s+t%4
                    j = (u+i+k) % 2
                    S = (s+t%2-i+j+k)//2
                    require(2*(S+T+B*Y) == s+t+B*y-i+j+(1+B*w)*k)
                    require(S+T%4 == (u-i+j+k)//2 + 2*(a%2))
                    count += 1
    print(count, "linked transitions checked")


def complement_checks():
    def child(state, b, z, i, k):
        a, u, h, e, l = state
        j = (u+i+k) % 2
        v = (u-i+j+k)//2 + 2*(a%2)
        delta = k ^ e ^ l
        return (a//2+16*b, v, (2*h+delta)%16, z ^ (e & k), e ^ k)

    def reflect(state):
        a, u, h, e, l = state
        return (31-a, 5-u, h, e, 1-l)

    indices = set()
    for state in product(range(16), range(6), range(16), range(2), range(2)):
        a, u, h, e, l = state
        indices.add((((a*6+u)*16+h)*2+e)*2+l)
        for b, z, i, k in product(range(2), repeat=4):
            direct = child(state, b, z, i, k)
            other = child(reflect(state), 1-b, z ^ e, 1-i, 1-k)
            require(other == reflect(direct))
            require(0 <= direct[1] < 6 and (direct[0] >= 16) == bool(b))
    require(indices == set(range(6144)))
    print(len(indices)*16, "complement identities checked")


if __name__ == "__main__":
    pairs = [(p, q) for p in range(1, 32, 2) for q in range(1, 32, 2)
             if gcd(p, q) == 1 and (q != 1 or p not in (1, 3, 5, 11, 15, 21))]
    require(len(pairs) == 207)
    require(Fraction(3281, 132)/Fraction(4921, 198) == Fraction(9843, 9842))
    require(Fraction(497, 20) < Fraction(248535, 10000) < Fraction(4921, 198)
            < Fraction(3281, 132) < Fraction(2635, 106))
    partition()
    delayed_checks()
    linked_checks()
    complement_checks()
