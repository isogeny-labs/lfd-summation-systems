"""Check the longer cycle against the upper bound for R(127)."""
from math import prod
import sys

from check_cycle_obstruction import DEPTH, UNIT, check, constants, require
from check_endpoint208 import lower_check

OFFSETS = [581, -113, 239, -461, 755, -84, 98, 142, 331]
WORDS = [
    "00110100000", "00100000000", "01110100000",
    "01010000011", "00110100000", "00010000000",
    "00011111101", "00010000011", "11011111110",
]


def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            k = x.bit_length()
            if k not in pivots:
                pivots[k] = x
                break
            x ^= pivots[k]
    return len(pivots)


def resets():
    # Write the oldest bit on the left. On shifting, the last bit can be
    # either value. Normalize the new marker before comparing suffixes.
    words = [int(q+'0'*21, 2) for q in WORDS]
    differences = []
    for i, q in enumerate(words):
        old = q >> 31
        target = words[(i+1) % 9]
        shifted = ((q << 1) & (2**32-1)) ^ (old*(2**32-1))
        delta = shifted ^ target
        require(rank([delta, delta ^ 1]) == 2)
        differences.extend((delta, delta ^ 1))
    require(rank(differences) == 10)


def cycle():
    constants()
    rates = [24816940+t for t in OFFSETS]
    resets()
    require(prod(rates)*5000000**9 > (24817100*5000001)**9)
    require(max(rates)*4*UNIT*22200000 < 2**109)
    count = 0
    for d in range(DEPTH+1):
        n = 1 << d
        prefix = [n*(512 >> i)//513 for i in range(9)]
        if d >= 9:
            require(len(set(prefix)) == 9)
        for i, p in enumerate(prefix):
            bit = int(WORDS[i][0])
            target = prefix[(i+1) % 9]
            require((n-1-p//2 if bit else p//2) == target)
            if not d:
                continue
            require(p//2 == (n//2)*(512 >> i)//513)
            for s in (-1, 0, 1):
                for digit in (0, 1):
                    for k in (0, 1):
                        t, j = divmod(s+1+k-(p&1)-digit, 2)
                        require(-1 <= t <= 1)
                        y = t-p//2
                        require((y, j) == divmod(s-p+1+k-digit, 2))
                        require((1-n-y if bit else y) == (-t if bit else t)-target)
                        count += 1
    print(count, "prefix transitions")


if __name__ == '__main__':
    require(len(sys.argv) == 10)
    cycle()
    lower_check(384, 3820, 467079040, 248171, 10000, 72)
    for path, word in zip(sys.argv[1:], WORDS):
        check(path, word+'0'*21, test_short=False)
