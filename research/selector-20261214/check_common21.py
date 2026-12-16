"""Independently audit simultaneous delay-20 and delay-21 integer weights.

Pass the untagged 128-column weight file, tagged delay-20 output and one
or more pieces of the tagged delay-21 output in increasing prefix order.
The local matrix comparisons are a separate obligation. By default all
three local rates at (x,q) must work for every allowed child. At the two
witness nodes also check the all-length comparison.
"""
from argparse import ArgumentParser
from itertools import product
from math import prod

TARGET = 24816790
N = 4096


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(files, width, tagged=True):
    table = []
    for name in files:
        with open(name, encoding='ascii') as stream:
            for line in stream:
                row = list(map(int, line.split()))
                if tagged:
                    require(row and row.pop(0) == len(table)-N, 'wrong x tag')
                    require(all(24810000 <= r <= 24824000 for r in row), 'invalid rate')
                require(len(row) == width and min(row) > 0, 'wrong width or sign')
                table.append(row)
    require(len(table) == N+2, 'missing or extra rows')
    return table


def index(s, raw):
    # Low 12 bits in raw form the prefix. Bit 12 is the marker.
    if raw & N:
        s, raw = -s, ~raw
    return N + s - (raw % N)


def branches(delay):
    # Remaining six old suffix bits never enter the carry or prefix update.
    arcs = [[set(), set()] for _ in range(N+2)]
    count = 0
    for raw, s in product(range(4*N), (-1, 0, 1)):
        marker, new = (raw >> 12) & 1, raw >> 13
        row = arcs[index(s, raw)][new ^ marker]
        for i, j, k in product((0, 1), repeat=3):
            t, remainder = divmod(s + 1 + k - (raw & 1) - i - j, 2)
            if remainder:
                continue
            require(-1 <= t <= 1, 'bad carry')
            child = index(t, raw >> 1)
            for twist in (0, 1):
                # At 21 the appended bit is beyond the seven observed
                # child bits. Both possible eighth bits occur for each k.
                for extra in ((k ^ twist,) if delay == 20 else (0, 1)):
                    row.add((child, extra ^ marker))
                    count += 1
    require(count * 64 == 24 * 2**delay, 'branch count')
    require(all(len(row) == 4 for pair in arcs for row in pair), 'arc count')
    return arcs, count


def columns():
    result = {}
    for marker, raw in product((0, 1), product((0, 1), repeat=8)):
        # The eighth bit comes either from the append or the old suffix.
        old = ''.join(str(bit ^ marker) for bit in raw)
        child = ''.join(str(bit ^ raw[0]) for bit in raw[1:])
        key = int(old[:7], 2), int(old[-1])
        require(result.setdefault(key, int(child, 2)) == int(child, 2),
                'child depends on the unnormalized marker')
    require(len(result) == 256, 'incomplete suffix shifts')
    return result


def check(weights, rates20, rates21):
    arcs, count20 = branches(20)
    other, count21 = branches(21)
    require(arcs == other, 'extension changes transition graph')
    shifts = columns()
    # A cycle lower bound for this particular rate table and graph.
    cycle = [(-3618, 113), (-2286, 29), (-1143, 59), (-572, 119),
             (-3809, 17), (-1905, 35), (-953, 71)]
    rates = []
    for (x, q), (y, r) in zip(cycle, cycle[1:]+cycle[:1]):
        require(any(t == N+y and shifts[q, d] == r
                    for t, d in arcs[N+x][q >> 6]), 'missing cycle arc')
        rates.append(max(rates20[N+x][q], *rates21[N+x][2*q:2*q+2]))
    require((TARGET-1)**len(cycle) < prod(rates) <= TARGET**len(cycle), 'cycle')
    print('cycle rates', rates)
    edges = 0
    smallest = None
    for u, weights_row in enumerate(weights):
        for q, weight in enumerate(weights_row):
            a = rates20[u][q]
            b, c = rates21[u][2*q:2*q+2]
            rate = max(a, b, c)
            if (u-N, q) == (-768, 71):
                rate = max(rate, 24817800)
            if (u-N, q) == (-256, 24):
                rate = max(rate, 24818000)
            for y, d in arcs[u][q >> 6]:
                r = shifts[q, d]
                margin = TARGET*weight - rate*weights[y][r]
                require(margin >= 0, f'failed x={u-N}, q={q}, d={d}, y={y-N}, r={r}')
                smallest = margin if smallest is None else min(smallest, margin)
                edges += 1
    require(edges == 2098176, 'wrong edge total')
    require(TARGET*100000001*8301 < 206006*10**14, 'insufficient gap')
    print(count20, count21, 'prefix transitions,', edges, 'edges, minimum slack', smallest)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('weights')
    parser.add_argument('rows20')
    parser.add_argument('rows21', nargs='+')
    args = parser.parse_args()
    check(read([args.weights], 128, False), read([args.rows20], 128),
          read(args.rows21, 256))
