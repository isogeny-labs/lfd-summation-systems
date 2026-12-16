"""Check the retuned local caps with integer arithmetic on every arc."""
from argparse import ArgumentParser
from fractions import Fraction
from math import prod

from check_graph22 import N, require, transitions

TARGET = 24815959
# Number of observed columns -> (integer threshold, obstructing cycle).
FINITE = {
    32: (24815810, (
        (-3141, 4), (-1571, 8), (-785, 17), (-3703, 28),
        (-2244, 6), (-1121, 12), (-561, 24), (-3815, 14), (-1908, 29),
    )),
    64: (24815734, (
        (-1908, 59), (-3141, 8), (-1571, 17), (-785, 35),
        (-3703, 57), (-2243, 12), (-1121, 24), (-561, 49), (-3815, 29),
    )),
    128: (24815643, (
        (-1905, 35), (-953, 71), (-3618, 113), (-2286, 29),
        (-1143, 59), (-572, 119), (-3809, 17),
    )),
    256: (24815627, (
        (-4000, 130), (-2095, 250), (-3047, 11), (-1524, 23),
        (-761, 47), (-381, 95), (-191, 190),
    )),
}
LONG_CYCLE = (
    (-3141, 70), (-1570, 140), (-785, 280),
    (-3703, 462), (-2244, 98), (-1122, 196),
    (-561, 392), (-3815, 238), (-1908, 476),
)


def read(path, width, tagged):
    rows = []
    with open(path, encoding="ascii") as stream:
        for line in stream:
            row = list(map(int, line.split()))
            if tagged:
                require(row and row.pop(0) == len(rows)-N, "bad group")
            require(len(row) == width and min(row) > 0, "bad row")
            rows.append(row)
    require(len(rows) == N+2, "incomplete table")
    return rows


def shifts(width):
    # Read the next observed column as a string after complementation.
    length = width.bit_length()-1
    require(2**length == width, "column width")
    result = {}
    for q in range(width):
        bits = format(q, f"0{length}b")
        for last in (0, 1):
            rotated = bits[1:]+str(last)
            result[q, last] = int("".join(str(int(c != bits[0])) for c in rotated), 2)
    return result


def obstruction(costs, cycle, width, offset, target):
    steps, _ = transitions(False)
    shift = shifts(width)
    for (x, q), (y, r) in zip(cycle, cycle[1:]+cycle[:1]):
        require(any(b == N+y and shift[q, d] == r
                    for b, d in steps[N+x][2*q//width]), "missing arc")
    value = prod(costs[N+x][offset+q] for x, q in cycle)
    require((target-1)**len(cycle) < value <= target**len(cycle), "cycle product")
    print(len(cycle), "cycle arcs exclude", target-1)


def check(weights, costs, widths):
    steps, short = transitions(False)
    others, long = transitions(True)
    require(steps == others, "transition mismatch")
    offset = total = 0
    for width in widths:
        target, cycle = FINITE[width] if width in FINITE else (TARGET, LONG_CYCLE)
        require(Fraction(target, 10**6)*Fraction(100000001, 10**8) < Fraction(119837, 4829),
                "insufficient margin")
        obstruction(costs, cycle, width, offset, target)
        shift = shifts(width)
        worst = None
        for a in range(N+2):
            for q in range(width):
                cap = target*weights[a][offset+q]
                for b, d in steps[a][2*q//width]:
                    r = shift[q, d]
                    slack = cap - costs[a][offset+q]*weights[b][offset+r]
                    if slack < 0:
                        raise ValueError(f"negative slack at {(width, a-N, q, b-N, r)}")
                    if worst is None or slack < worst:
                        worst = slack
                    total += 1
        offset += width
        print(width, "columns, threshold", target, "minimum slack", worst)
    require(total == 4*(N+2)*sum(widths), "arc count")
    print(short, long, "prefix transitions,", total, "arcs")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("weights")
    parser.add_argument("rows")
    parser.add_argument("--finite", action="store_true")
    args = parser.parse_args()
    widths = (32, 64, 128, 256) if args.finite else (512,)
    require((N+2)*sum(widths)*21736*(2 if args.finite else 4) ==
            (85511162880 if args.finite else 182423814144), "local count")
    costs = read(args.rows, sum(widths), True)
    check(read(args.weights, sum(widths), False), costs, widths)
