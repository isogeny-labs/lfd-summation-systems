"""Independent finite checks for second_slope.md, using only stdlib integers."""

from itertools import product
from math import gcd, log2
from check_minimizer import finite, octave


def require(value):
    if not value:
        raise ArithmeticError("second-slope test failed")


def coverage():
    direct = [(16, 7), (32, 13), (32, 15), (32, 5), (64, 11), (64, 21)]
    for unit in range(1, 64, 2):
        ordinary = sum(unit % m in (r, m-r) for m, r in direct)
        near = sum(unit % 32 in (r, 32-r) for r in (1, 3))
        require(ordinary + near == 1)
    print("32 odd classes partitioned")


def change(t, j):
    return ((t >> j) ^ (t >> (j-1))) & 1


def pattern(t, j):
    return sum(change(t, j-i) << i for i in range(3))


def potential(t, c, center):
    if center == 3:
        count = sum(change(t, j) for j in range(4, c))
        return 197**count * 200**(c-4-count)
    value = 1
    for j in range(4, c):
        value *= WEIGHTS[pattern(t, j)]
    return value


WEIGHTS = (10000, 9704, 9861, 9841, 9930, 9773, 9910, 9792)


def transitions():
    total = 0
    for center, c in product((1, 3), range(5, 10)):
        B = 1 << c
        for t in range(B):
            b = (t >> 4) & 1
            for s, y in product(range(center+2), range(2)):
                T = s+t+B*y
                guess = y ^ (t >> (c-1))
                for i, k in product(range(2), repeat=2):
                    j = (T+i+k) % 2
                    # Representative multiplier with odd high part 3.
                    parent = T-i+j+(center+3*B)*k
                    S = (s+(t & 1)-i+j+center*k)//2
                    child = (parent//2-S) % B
                    require(parent % 2 == 0 and 0 <= S <= center+1)
                    require(child == t//2 + (B//2)*((y+k) % 2))
                    new = k ^ guess
                    require(change(child, c-1) == new)
                    if center == 3:
                        u = s+t%8
                        require(S+child%8 == (u-i+j+3*k)//2 + 4*((t>>3)&1))
                        require((child>>3)&1 == b)
                        num = 197 if new else 200
                        den = 197 if change(t, 4) else 200
                        require(potential(child, c, center)*den == potential(t, c, center)*num)
                    else:
                        h = change(t, c-1)+2*change(t, c-2)
                        require(S+(child & 1) == (s+(t&1)-i+j+k)//2 + ((t>>1)&1))
                        require((child>>1)%8 == (t>>2)%4 + 4*b)
                        require(pattern(child, c-1) == new+2*h)
                        require(potential(child, c, center)*WEIGHTS[pattern(t, 4)]
                                == potential(t, c, center)*WEIGHTS[new+2*h])
                    total += 1
    print(total, "reverse transitions and weight ratios checked")


def rankings():
    pairs = [(p, q) for p in range(1, 32, 2) for q in range(1, 32, 2)
             if p != q and gcd(p, q) == 1]
    for model in ("entry", "column"):
        first = finite(12, model, pairs)
        last = finite(16, model, pairs)
        order = sorted(pairs, key=lambda t: last[t]/first[t], reverse=True)
        require(order[:2] == [(3, 1), (5, 1)])
        for t in order[:2]:
            print(model, octave(*t), round(-log2(last[t]/first[t])/4, 9))


if __name__ == "__main__":
    coverage()
    transitions()
    rankings()
