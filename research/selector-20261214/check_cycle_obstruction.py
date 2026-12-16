"""Independent integer checks for prefix cycles and both twists."""
from fractions import Fraction as Q
from math import isqrt
from struct import Struct
import sys

from check_negative14 import columns, matmul, norm
from check_queue_products import F, J, require

UNIT = 1 << 58
DELTA = 20000000
BLOCK = Struct('<144q')
PAIRS = 8256
DEPTH = 24
STRIDE = 41


def constants():
    require(8000*sum(Q(13,10)**i for i in range(25)) < DELTA)
    require(Q(2481680*2481711,10**10) > Q(7321,295)**2)
    require(2481711*4*UNIT*22200000 < 2**106)
    require(Q(25,100)*Q(26,100) + Q(3317,1000) == Q(3382,1000))
    require((1+Q(10,3)*Q(26,100))*(1+Q(10,3)*Q(25,100))
            + 11*Q(3317,1000) < 41)


def transitions():
    count = 0
    for d in range(1, DEPTH+1):
        n = 1 << d
        a, b = 4*n//5, 2*n//5
        require(a//2 == b and n-1-b//2 == a)
        for p, marker, target in ((a,0,b),(b,1,a)):
            for s in (-1,0,1):
                for i in (0,1):
                    for k in (0,1):
                        t, j = divmod(s+1+k-(p&1)-i,2)
                        require(-1 <= t <= 1)
                        y = t-p//2
                        require((y,j) == divmod(s-p+1+k-i,2))
                        require((1-n-y if marker else y) == (-t if marker else t)-target)
                        count += 1
    print(count, "prefix transitions")


def products(prefix):
    p = [[int(i == j) for j in range(12)] for i in range(12)]
    for bit in prefix:
        p = matmul(p, columns(F[int(bit)]))
        require(p[0][0] > 0)
        yield p


def enclosure(a, pt, error):
    b = matmul(a, pt)
    radius = (250*norm(b[0][1:]) + 260*norm(row[0] for row in b[1:])
              + 3382*norm(x for row in b[1:] for x in row[1:]) + error)
    return 1000*b[0][0], radius


def fails(bounds, all_directions):
    (a, da), (b, db), (c, dc) = bounds
    u, w = -a-da, -c-dc
    if all_directions:
        return u > 0 and w > 0 and u*w > (abs(b)+db)**2
    return u > 0 or w > 0 or u*w < max(0,abs(b)-db)**2


def check(path, prefix, test_short=True):
    require(len(prefix) == (20 if test_short else 32))
    words = list(products(prefix))
    pt = columns(words[-1])
    error = 41000*DELTA*max(sum(map(abs,col)) for col in pt)
    short = {}
    for length, word in enumerate(words[:-1],1):
        radius = DELTA*sum(sum(map(abs,row)) for row in word)
        for twist in (0,1):
            trace = [x*(J[i] if twist else 1) for i,r in enumerate(columns(word)) for x in r]
            short[length,twist] = trace, radius
    direct = 0
    full = 0
    with open(path,'rb') as stream:
        for d in range(DEPTH+1):
            for s in (-1,0,1):
                found = False
                pending = {key for key in short if key[0] >= max(10,18-d) or
                           (d <= 12 and key[0] >= 18-d)}
                if d == DEPTH or not test_short:
                    pending.clear()
                for r in range(0,PAIRS,1 if d == DEPTH else STRIDE):
                    row = [BLOCK.unpack(stream.read(BLOCK.size)) for _ in range(3)]
                    if d < DEPTH and found and not pending:
                        continue
                    require(max(abs(x) for coeff in row for x in coeff) <= 4*UNIT)
                    matrices = [[coeff[i:i+12] for i in range(0,144,12)] for coeff in row]
                    if not found or d == DEPTH:
                        bounds = [enclosure(a,pt,error) for a in matrices]
                        found = fails(bounds, d == DEPTH)
                        if d == DEPTH:
                            require(found)
                            full += 1
                    for key in list(pending):
                        trace, radius = short[key]
                        bounds = [(sum(x*y for x,y in zip(t,trace)),radius) for t in row]
                        if fails(bounds, False):
                            pending.remove(key)
                            direct += 1
                require(found and not pending)
        require(not stream.read(1))
    print(prefix, full, "all-direction tests,", direct, "short tests,",
          3*DEPTH, "shorter-depth enclosures")


if __name__ == '__main__':
    require(len(sys.argv) == 3)
    constants()
    transitions()
    check(sys.argv[1], '001'+'0'*17)
    check(sys.argv[2], '11101111101'+'0'*9)
