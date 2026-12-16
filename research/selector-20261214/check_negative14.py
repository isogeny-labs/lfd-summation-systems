"""Check a negative definite signed difference for an arbitrary tail.

Read x=-14848,-14847 at depth 14 from check_signed_difference.cpp, cap
2481810/100000, using the same prepared data as the positive test.
The only transfer error used is the proven bound of 1338291 ticks.
"""
from fractions import Fraction as Q
from math import isqrt
from struct import Struct
import sys

from check_queue_products import F, require

SCALE = 1 << 58
DELTA = 1338291
PREFIX = '001' + '0'*27
RAYS = 8256
BLOCK = Struct('<144q')


def columns(a):
    return tuple(zip(*a))


def matmul(a, bt):
    return [[sum(x*y for x,y in zip(row,col)) for col in bt] for row in a]


def norm(values):
    return isqrt(sum(x*x for x in values))+1


def check(path):
    # Relative to the 00 entry, the suffix has absolute entry sum <41.
    require(8000*sum(Q(13,10)**j for j in range(15)) < DELTA)
    require(11 < Q(3317,1000)**2)
    require((1+Q(10,3)*Q(26,100))*(1+Q(10,3)*Q(25,100)) +
            11*Q(3317,1000) < 41)
    require(Q(25,100)*Q(26,100)+Q(3317,1000) == Q(3382,1000))
    p = [[int(i==j) for j in range(12)] for i in range(12)]
    for bit in PREFIX:
        p = matmul(p, columns(F[int(bit)]))
    require(p[0][0] > 0)
    pt = columns(p)
    # Error in a single entry after right multiplication by p.
    entry = DELTA * max(sum(map(abs,col)) for col in pt)
    # All interval centers and radii use 1000 * SCALE * p[0][0].

    def interval(stream):
        flat = BLOCK.unpack(stream.read(BLOCK.size))
        require(max(map(abs,flat)) <= 4*SCALE)
        a = [flat[i:i+12] for i in range(0,144,12)]
        b = matmul(a, pt)
        radius = (250*norm(b[0][1:])+260*norm(row[0] for row in b[1:])+
                  3382*norm(x for row in b[1:] for x in row[1:])+
                  41000*entry)
        return 1000*b[0][0], radius

    with open(path,'rb') as stream:
        for x in range(-14848,-14846):
            for r in range(RAYS):
                a, da = interval(stream)
                b, db = interval(stream)
                c, dc = interval(stream)
                u, v, w = -a-da, abs(b)+db, -c-dc
                require(u>0 and w>0 and u*w>v*v)
            print(x, RAYS, 'negative definite comparisons passed', flush=True)
        require(not stream.read(1))
    print('prefix', PREFIX, 'both twists, all suffixes, strictly negative definite')


if __name__ == '__main__':
    check(sys.argv[1])
