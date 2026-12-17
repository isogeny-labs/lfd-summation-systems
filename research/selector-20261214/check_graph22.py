"""Verify integer weights independently of the nine-bit fit.

The first argument is a plain text file with one row of 512 weights
for each x in -4096,...,1. Subsequent files are contiguous pieces of
the local cap table in row order, each row prefixed with its x tag.
The validity of those local bounds is a separate requirement.
"""
from argparse import ArgumentParser
from fractions import Fraction
from itertools import product

N, Q = 4096, 512
TARGET = 24817001


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(paths, tagged):
    data = []
    for path in paths:
        with open(path, encoding='ascii') as stream:
            for line in stream:
                row = list(map(int, line.split()))
                if tagged:
                    require(row and row.pop(0) == len(data)-N, 'wrong group')
                require(len(row) == Q and min(row) > 0, 'bad row')
                data.append(row)
    require(len(data) == N+2, 'missing or extra rows')
    return data


def row(carry, prefix, bit):
    if bit:
        prefix, carry = N-1-prefix, -carry
    return N + carry - prefix


def transitions(longer):
    # old and new are unnormalized marker bits. The eight intervening
    # bits of the observed suffix enter the column shift only.
    steps = [[set(), set()] for _ in range(N+2)]
    count = 0
    for p, s, old, new in product(range(N), (-1, 0, 1), (0, 1), (0, 1)):
        a = row(s, p, old)
        child = (p + old*N)//2
        for i, j, k in product((0, 1), repeat=3):
            total = s+1+k-i-j-p%2
            if total%2:
                continue
            t = total//2
            require(-1 <= t <= 1, 'carry')
            b = row(t, child, new)
            for twist in (0, 1):
                # At length 22, the last observed child bit is the
                # appended bit. From length 23 on, it is the old tenth bit.
                for last in ((0, 1) if longer else (k ^ twist,)):
                    steps[a][old ^ new].add((b, old ^ last))
                    count += 1
    require(count * 256 == 24 * 2**(23 if longer else 22), 'branch count')
    require(all(len(s) == 4 for pair in steps for s in pair), 'edge count')
    return steps, count


def columns():
    shifts = {}
    for old, bits in product((0, 1), product((0, 1), repeat=10)):
        q = int(''.join(str(d ^ old) for d in bits[:-1]), 2)
        r = int(''.join(str(d ^ bits[0]) for d in bits[1:]), 2)
        require(shifts.setdefault((q, bits[-1] ^ old), r) == r, 'ambiguous column')
    require(len(shifts) == 1024, 'missing column')
    return shifts


def check(weights, costs):
    steps, n = transitions(False)
    others, m = transitions(True)
    require(steps == others, 'different transition graphs')
    shifts = columns()
    worst = None
    total = 0
    for a in range(N+2):
        for q in range(Q):
            cap = TARGET*weights[a][q]
            for b, d in steps[a][q >> 8]:
                r = shifts[q, d]
                slack = cap - costs[a][q]*weights[b][r]
                if slack < 0:
                    raise ValueError(f'negative slack {slack} at {(a-N,q,b-N,r)}')
                if worst is None or slack < worst:
                    worst = slack
                total += 1
    require(total == 8392704, 'edge count')
    ratio = Fraction(206006, 8301) / Fraction(TARGET, 10**6)
    require(ratio > Fraction(100000001, 100000000), 'insufficient gap')
    require(ratio == Fraction(206006000000, 206005925301), 'rank 18 ratio')
    require(Fraction(8910, 359)/Fraction(248171, 10000) == Fraction(8100000, 8099399),
            'rank 17 ratio')
    require(Fraction(24815307, 10**6) < Fraction(9703, 391), 'twist separation')
    require((N+2)*Q*8256*4 == 69290164224, 'local count')
    print(n, m, 'prefix transitions,', total, 'edges, minimum slack', worst)
    print('threshold ratio', ratio)


def obstruction(costs):
    cycle = [(-127, 254), (-64, 508), (-4064, 7), (-2032, 15),
             (-1015, 31), (-508, 63), (-254, 127), (-126, 254),
             (-62, 508), (-4065, 7), (-2033, 15), (-1017, 31),
             (-509, 63), (-255, 127)]
    steps, _ = transitions(False)
    shifts = columns()
    value = 1
    for (x, q), (y, r) in zip(cycle, cycle[1:]+cycle[:1]):
        require(any(b == N+y and shifts[q, d] == r
                    for b, d in steps[N+x][q >> 8]), 'missing cycle arc')
        value *= costs[N+x][q]
    require((TARGET-1)**len(cycle) < value <= TARGET**len(cycle), 'cycle bounds')
    print(len(cycle), 'cycle arcs exclude threshold', TARGET-1)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('weights')
    parser.add_argument('rows', nargs='+')
    args = parser.parse_args()
    table = read(args.rows, True)
    check(read([args.weights], False), table)
    obstruction(table)
