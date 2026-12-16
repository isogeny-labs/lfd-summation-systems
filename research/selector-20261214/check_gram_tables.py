"""Rebuild the nine-bit dyadic tables independently from the recurrence file."""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
from struct import unpack
import sys

from check_queue_products import require
from check_weighted_schur import LEFT, RIGHT


def product(a, b):
    columns = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in columns] for row in a]


def table(f, n):
    return [unpack(f"<{n}q", f.read(8*n)) for _ in range(n)]


def audit(path, gpath):
    with open(path, "rb") as stream:
        m = [table(stream, 12), table(stream, 12)]
        stream.read(12*8)
        u = table(stream, 11)

    @lru_cache(None)
    def matrix(n):
        # Leading one is a sentinel. Prepend the oldest bit.
        if n == 1:
            return [[int(i == j) for j in range(12)] for i in range(12)]
        b = 1 << (n.bit_length()-2)
        return product(m[bool(n & b)], matrix((n & (b-1))+b))

    with open(gpath, encoding="ascii") as stream:
        vals = iter(map(int, stream.read().split()))
    for shape in (LEFT, RIGHT):
        for row in shape:
            require(all(next(vals) == v for v in row))

    def verify(a, b, k, limit):
        require(b > 0 and sum(map(abs, a)) < limit*b)
        g = [next(vals) for _ in a]
        require(sum(map(abs, g)) < limit*2**k)
        require(all(z*b <= t*2**k < (z+1)*b and abs(z) <= 2**52 for z, t in zip(g, a)))

    for n in range(512, 1024):
        w = matrix(n)
        y = [r[0] for r in w]
        a = y[0]
        verify([i*j for i in y for j in y], a*a, 52, 4)
        wu = product([r[1:] for r in w], u)
        norm2 = sum(x*x for x in wu[0])
        # floor(10^6 ||x^T U||) by integer quotient before square root.
        cap = isqrt(norm2//(100*a*a))
        require(cap+1 < 10**6)
        num = [[a*z-b*t for z, t in zip(r, wu[0])] for r, b in zip(wu[1:], y[1:])]
        den = 10*a*a*(999999-cap)
        require(max(sum(map(abs, c)) for c in zip(*num)) < den)
        verify([x for r in product(num, zip(*num)) for x in r], den*den, 61, Q(1, 512))
        for i in [n, n*2, n*2+1, *range(n*4, n*4+4)]:
            y = [r[0] for r in matrix(i)]
            verify(y, y[0], 52, 2)
    require(next(vals, None) is None)
    print("Verified all 512 x (144 + 121 + 84) floors independently")


def gamma(n):
    return Q(n, 2**53-n)


def bounds():
    require(11*(4*gamma(89)+Q(144, 2**52)) < Q(1, 2**39))
    require(11*(gamma(89)/512+Q(121, 2**61)) < Q(1, 2**49))
    require(gamma(89)/512+Q(121, 2**61) < Q(1, 2**52))
    require(2*gamma(12)+Q(12, 2**52) < Q(1, 2**45))
    require(Q(708, 1000)**2 > Q(1, 2))
    require(Q(708, 1000)*(1+Q(1, 32))+Q(1, 128) < Q(74, 100))
    require(8000*sum(Q(13, 10)**i for i in range(13)) < 781001)
    require(6*781001 < 5*2**20)
    print("Checked propagation, dot product and root allowances")


if __name__ == '__main__':
    bounds()
    audit(*sys.argv[1:])
