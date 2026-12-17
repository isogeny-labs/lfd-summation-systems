"""Finite examples and threshold arithmetic for the seventh comparison."""

from fractions import Fraction
from itertools import product
from math import gcd

from check_second_states import require
from check_fourth_states import windows
from check_sixth_states import direct, recurse


def check_three():
    states = set()
    count = 0
    for c in range(8, 12):
        B = 1 << c
        for t in range(B):
            a, b = (t >> 4) % 8, (t >> 7) % 2
            old = windows(t, c, 7, 3)
            h = old[-1] % 4
            require(old[0] == windows(a+8*b, 4, 3, 3)[0])
            for y, k in product(range(2), repeat=2):
                g = y ^ (t >> (c-1))
                T = t//2 + ((y+k) % 2)*(B//2)
                require(windows(T, c, 7, 3) == old[1:] + [2*h+(g ^ k)])
                require((T >> 4) % 8 == a//2 + 4*b)
                for s, i in product(range(5), range(2)):
                    u = s+t%16
                    states.add((u, a, h))
                    j = (u+i+k) % 2
                    S = (s+t%2-i+j+3*k)//2
                    require(0 <= S <= 4)
                    require(S+T%16 == (u-i+j+3*k)//2 + 8*(a%2))
                    require(2*(S+T+B*((y-3*k)//2)) == s+t+B*y-i+j+(3-3*B)*k)
                    count += 1
    require(len(states) == 640)
    print(count, "delayed 3 transitions checked across", len(states), "states")


def check_one():
    def state(s, t, y, w, c, h):
        w1 = (w >> 1) & 1
        return t//4 % 64, s+t%4, h, (y & 1) ^ w1, (t >> (c-1)) ^ w1

    def complement(q):
        a, u, h, e, l = q
        return 63-a, 5-u, h, e, 1-l

    def child(q, b, z, i, k):
        a, u, h, e, l = q
        j = (u+i+k) % 2
        v = (u-i+j+k)//2 + 2*(a%2)
        return a//2+32*b, v, (2*h+(k ^ e ^ l))%32, z ^ (e & k), e ^ k

    stored = set(product(range(32), range(6), range(32), range(2), range(2)))
    for q in stored:
        a, u, h, e, l = q
        for b, z, i, k in product(range(2), repeat=4):
            j = (u+i+k) % 2
            direct = child(q, b, z, i, k)
            require(child(q, b, z, 1-j, k) == direct)
            require((u+1-j+k) % 2 == 1-i)
            require(child(complement(q), 1-b, z ^ e, 1-i, 1-k) == complement(direct))
            source = complement(direct) if b else direct
            require(source in stored and source[0] == (31-a//2 if b else a//2))
    print(len(stored)*16, "packed transitions checked under both symmetries")

    count, reached = 0, set()
    for c in range(9, 14):
        B = 1 << c
        patterns = [windows(t, c, 8, 6) for t in range(B)]
        for t, old in enumerate(patterns):
            b, h = (t >> 8) % 2, old[-1] % 32
            require(old == patterns[B-1-t])
            require(old[0] == windows(t//4 % 128, 7, 6, 6)[0])
            for s, y, w in product(range(3), range(-2, 2), (-1, 5)):
                q = state(s, t, y, w, c, h)
                reached.add(q if q[0] < 32 else complement(q))
                z = ((y >> 1) ^ (w >> 1)) & 1
                require(complement(q) == state(2-s, B-1-t, w-1-y, w, c, h))
                require((((w-1-y) >> 1) ^ (w >> 1)) & 1 == z ^ q[3])
                for i, k in product(range(2), repeat=2):
                    j = (s+t+i+k) % 2
                    S = (s+t%2-i+j+k)//2
                    Y, v = divmod(y+w*k, 2)
                    T = t//2 + v*(B//2)
                    require(0 <= S <= 2)
                    require(2*(S+T+B*Y) == s+t+B*y-i+j+(1+B*w)*k)
                    delta = v ^ (t >> (c-1))
                    require(patterns[T] == old[1:] + [2*h+delta])
                    require(state(S, T, Y, w, c, patterns[T][-1]%32) ==
                            child(q, b, z, i, k))
                    count += 1
    require(reached == stored)
    print(count, "delayed 1 transitions checked across", len(reached), "states")


if __name__ == "__main__":
    lower, upper = Fraction(2112, 85), Fraction(1963, 79)
    cutoff = Fraction(24847, 1000)
    require(Fraction(4969, 200) < cutoff < lower < upper)
    require(lower/cutoff == Fraction(422400, 422399))
    pairs = {(p, q) for p in range(1, 32, 2) for q in range(1, 32, 2)
             if gcd(p, q) == 1 and (q != 1 or p not in (1, 3, 5, 11, 15, 17, 21))}
    require(len(pairs) == 206 and (1, 3) in pairs)
    near = {r for r in range(512) if r % 256 in (1, 255)}
    require(near == {1, 255, 257, 511})
    require(near - {255, 512-255} == {1, 511})
    check_three()
    check_one()
    examples = 0
    for depth, t in product(range(1, 7), range(18)):
        args = (17, depth, t, (1, 2), (-3, 1), (2, -1))
        value = direct(*args)
        require(value == recurse(*args))
        if t == 0:
            print("depth", depth, "target", t, "value", value)
        examples += 1
    print(examples, "direct column tests passed")
