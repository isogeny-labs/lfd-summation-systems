"""Audit the depth-12, seven-bit scalar weights using only integer arithmetic.

The input has 4098 rows indexed by increasing x from -4096 through 1.
Within each row the 128 weights use the oldest suffix bit as most significant.
--caps emits the largest permissible local rates in millionths, in that order.
--compare checks a file of those rates. --covers checks that every
requested rate is bounded by the maximum at its node. The operator inequalities at these
rates are separate proof obligations.
"""
from argparse import ArgumentParser
from itertools import product
import sys

N = 1 << 12
Q = 1 << 7
TARGET = 24817000


def require(test, message):
    if not test:
        raise ValueError(message)


def read_table(path):
    rows = []
    with open(path, encoding='ascii') as stream:
        for line in stream:
            fields = line.split()
            require(len(fields) == Q and all(s.isdecimal() for s in fields),
                    f"expected {Q} unsigned decimal integers at row {len(rows)}")
            row = list(map(int, fields))
            require(min(row) > 0, f"nonpositive entry at row {len(rows)}")
            rows.append(row)
    require(len(rows) == N+2, f"expected {N+2} rows")
    return rows


def index(s, p, marker):
    # Normalize the entire old or new state, including the carry sign.
    return -s-(N-1-p) if marker else s-p


def prefix_arcs():
    # Use the original carry and oldest-first bits, prior to grouping.
    # The last bit of the child's observed suffix, in the parent's
    # normalization, is d. At c=20 this is k xor twist xor marker.
    rows = [[set(), set()] for _ in range(N+2)]
    visits = 0
    for s, p, marker in product((-1, 0, 1), range(N), (0, 1)):
        x = index(s, p, marker)
        child_p = (p+N*marker)//2
        for i, j, k in product((0, 1), repeat=3):
            t, rem = divmod(s+1+k-(p % 2)-i-j, 2)
            if rem:
                continue
            require(-1 <= t <= 1, "invalid child carry")
            for new in (0, 1):
                h = new ^ marker
                y = index(t, child_p, new)
                for twist in (0, 1):
                    d = k ^ twist ^ marker
                    rows[N+x][h].add((y, d))
                    visits += 1
    require(visits == 3*N*2*4*2*2, "missing digit branch")
    for u, pair in enumerate(rows):
        x = u-N
        for h, got in enumerate(pair):
            expected = {(1-N-v if h else v, d)
                        for v in (x//2, x//2+1) for d in (0, 1)}
            require(got == expected, f"prefix mismatch for x={x}, h={h}")
    return rows, visits


def suffix_arcs():
    # Normalize each string from its own marker. At c>20 the next
    # unobserved bit can be either value regardless of the digit branch.
    rows = [[None, None] for _ in range(Q)]
    visits = 0
    for marker, bits, extra in product((0, 1), product((0, 1), repeat=7), (0, 1)):
        new = bits[0]
        h, d = new ^ marker, extra ^ marker
        q = r = 0
        for a, b in zip(bits, bits[1:]+(extra,)):
            q = 2*q+(a ^ marker)
            r = 2*r+(b ^ new)
        require(h == q//(Q//2), "suffix bit order")
        v = (2*q+d) % Q
        require(r == (Q-1-v if h else v), "child suffix mismatch")
        require(rows[q][d] in (None, r), "ambiguous normalization")
        rows[q][d] = r
        visits += 1
    require(all(None not in row for row in rows), "incomplete suffix coverage")
    return rows, visits


def caps(weights):
    prefixes, digit_count = prefix_arcs()
    suffixes, bit_count = suffix_arcs()
    result = []
    count = 0
    for u, row in enumerate(weights):
        out = []
        for q, parent in enumerate(row):
            children = [weights[N+y][suffixes[q][d]]
                        for y, d in prefixes[u][q//(Q//2)]]
            bound = TARGET*parent
            rate = bound//max(children)
            require(rate > 0 and all(rate*w <= bound for w in children),
                    f"invalid rate at x={u-N}, q={q}")
            require(any((rate+1)*w > bound for w in children),
                    f"nonmaximal rate at x={u-N}, q={q}")
            out.append(rate)
            count += len(children)
        result.append(out)
    require(count == 4*(N+2)*Q, "missing arc")
    require(TARGET*100000001*8301 < 206006*10**6*10**8, "insufficient rate gap")
    print(digit_count, "digit transitions,", bit_count, "suffix shifts,",
          count, "grouped arcs", file=sys.stderr)
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("weights")
    parser.add_argument("--caps", action="store_true", help="write caps to stdout")
    parser.add_argument("--compare", metavar="FILE", help="compare with a cap table")
    parser.add_argument("--covers", metavar="FILE", help="check requested rates")
    args = parser.parse_args()
    weights = read_table(args.weights)
    limits = caps(weights)
    if args.compare:
        require(read_table(args.compare) == limits, "cap table differs")
    if args.covers:
        requested = read_table(args.covers)
        for u, row in enumerate(requested):
            for q, rate in enumerate(row):
                require(rate <= limits[u][q], f"cap fails at x={u-N}, q={q}")
        print((N+2)*Q, "requested caps covered", file=sys.stderr)
    values = {v for row in limits for v in row}
    print(len(values), "distinct local caps from", min(values), "to", max(values),
          "in millionths", file=sys.stderr)
    if args.caps:
        for row in limits:
            print(*row)


if __name__ == "__main__":
    main()
