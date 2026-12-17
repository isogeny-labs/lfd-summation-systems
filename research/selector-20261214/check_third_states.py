"""Direct checks of residue coverage and the third-slope carry identities."""

from itertools import product
from math import prod
from check_second_states import change, pattern, require

WEIGHTS = {
    1: (10000, 9695, 9861, 9831, 9920, 9773, 9900, 9792),
    3: (10000, 9847, 9930, 9915, 9960, 9886, 9950, 9896),
}


def coverage():
    direct = {32: (13,), 64: (7, 9, 15, 17, 23, 25, 29, 31),
              128: (11, 21, 53, 61, 63), 256: (43, 85)}
    for unit in range(1, 256, 2):
        count = sum(unit % m in (r, m-r) for m, rs in direct.items() for r in rs)
        count += sum(unit % m in (r, m-r) for m, r in [(128, 1), (128, 3), (32, 5)])
        require(count == 1)
    print("128 odd residues partitioned")


def state(center, s, t, c):
    if center == 5:
        v = prod(99 if change(t, j) else 100 for j in range(4, c))
        return (s+t%8, (t>>3)&1), v
    v = prod(WEIGHTS[center][pattern(t, j)] for j in range(6, c))
    h = change(t, c-1) + 2*change(t, c-2)
    return (s+t%8, (t>>3)%8, h), v


def transitions(center):
    first = 5 if center == 5 else 7
    total = 0
    for c in range(first, first+5):
        B = 1 << c
        for s, t in product(range(center+2), range(B)):
            old, v = state(center, s, t, c)
            u, a = old[:2]
            b = (t >> (first-1)) & 1
            for y, w, i, k in product((0, 1), (-3, 1), range(2), range(2)):
                target = s+t+B*y
                r = center+B*w
                j = (target+i+k)%2
                child = (target-i+j+r*k)//2
                S = (s+t%2-i+j+center*k)//2
                T = (child-S)%B
                require(0 <= S <= center+1)
                require(child == S+T+B*((y+w*k)//2))
                actual, value = state(center, S, T, c)
                delta = k ^ y ^ (t>>(c-1))
                U = (u-i+j+center*k)//2+4*(a%2)
                if center == 5:
                    require(actual == (U, b))
                    require(value*(99 if a != b else 100) == v*(99 if delta else 100))
                else:
                    h = old[2]
                    require(actual == (U, a//2+4*b, delta+2*(h%2)))
                    weights = WEIGHTS[center]
                    require(value*weights[pattern(t, 6)] == v*weights[2*h+delta])
                total += 1
    print(center, total, "transitions checked")


if __name__ == "__main__":
    coverage()
    for center in (1, 3, 5):
        transitions(center)
