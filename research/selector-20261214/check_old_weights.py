"""Check delay-20 weights fail from delay 21 onward, for each twist."""
from math import isqrt
from fractions import Fraction
import sys

from check_queue_products import J, mul, require, word
from check_suffix_graph import TARGET, read_table

DELTA = 781001
PREFIX = (0, 0, 1, 1, 0, 0, 0, 0)


def norm(values):
    return 1 + isqrt(sum(x*x for x in values))


def check(path, weights):
    v = read_table(weights)
    require(v[3840][24] == 10000123303)
    require(all(v[i][j] == 10**10 for i in (3968, 3969) for j in (48, 49)))
    require(TARGET*v[3840][24] < 24817307*10**10)
    with open(path, encoding='ascii') as stream:
        a = [list(map(int, line.split())) for line in stream]
    require(len(a) == 12 and all(len(row) == 12 for row in a))
    require(max(abs(x) for row in a for x in row) <= 4*2**58)
    require(8000*sum(Fraction(13, 10)**i for i in range(13)) < DELTA)

    t = word((1,)*8)
    h = word(PREFIX + (1,)*8)
    require(t[0][0] > 0 and h[0][0] > 0)
    left = max(sum(map(abs, row)) for row in t)
    right = max(sum(map(abs, col)) for col in zip(*h))
    for twist in (0, 1):
        signed = [[x*J[i]**twist for x in row] for i, row in enumerate(a)]
        # At c=22 use suffix 001100010 for twist zero, 001100001 for one.
        for c in range(21, 37):
            bits = PREFIX + (1,)*(c-21)
            if c == 22:
                bits = PREFIX[:-1] + (1-twist, twist)
            g = word(bits)
            value = sum(signed[i][j]*g[j][i] for i in range(12) for j in range(12))
            radius = DELTA*sum(abs(x) for row in g for x in row)
            require(g[0][0] > 0 and value + radius < 0)
        # For c>=37 bound an arbitrary middle word, including the empty word.
        b = mul(mul(t, signed), h)
        upper = (1000*b[0][0] + 250*norm(b[0][1:])
                 + 260*norm(row[0] for row in b[1:])
                 + 3382*norm(x for row in b[1:] for x in row[1:])
                 + 41000*DELTA*left*right)
        require(upper < 0)
        print('twist', twist, 'negative for all delays from 21')


if __name__ == '__main__':
    require(len(sys.argv) == 3)
    check(*sys.argv[1:])
