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
    examples = 0
    for depth, t in product(range(1, 7), range(18)):
        args = (17, depth, t, (1, 2), (-3, 1), (2, -1))
        value = direct(*args)
        require(value == recurse(*args))
        if t == 0:
            print("depth", depth, "target", t, "value", value)
        examples += 1
    print(examples, "direct column tests passed")
