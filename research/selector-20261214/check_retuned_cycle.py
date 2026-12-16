"""Check the fourteen directed costs for the new mesh, without extrapolation."""
from math import prod
import sys

from check_graph22 import N, columns, require, transitions

CYCLE = (
    (-127, 254, 24815211), (-64, 508, 24815386), (-4064, 7, 24816211),
    (-2032, 15, 24815517), (-1015, 31, 24816452), (-508, 63, 24815371),
    (-254, 127, 24817097), (-126, 254, 24815198), (-62, 508, 24815329),
    (-4065, 7, 24816211), (-2033, 15, 24815501), (-1017, 31, 24816471),
    (-509, 63, 24815367), (-255, 127, 24817307),
)


def check(path):
    rows = {}
    wanted = {x for x, _, _ in CYCLE}
    with open(path, encoding="ascii") as stream:
        for line in stream:
            x, *costs = map(int, line.split())
            if x in wanted:
                require(len(costs) == 512 and x not in rows, "bad cycle row")
                rows[x] = costs
    require(set(rows) == wanted, "missing group")
    steps, _ = transitions(False)
    shifts = columns()
    for (x, q, cost), (y, r, _) in zip(CYCLE, CYCLE[1:]+CYCLE[:1]):
        require(cost == rows[x][q], "unexpected cap")
        require(any(b == N+y and shifts[q, d] == r
                    for b, d in steps[N+x][q >> 8]), "missing arc")
    value = prod(cost for _, _, cost in CYCLE)
    require(24815902**14 < value < 24815903**14 < 24816100**14, "product")
    print("14-cycle threshold 24815903 in millionths")


if __name__ == "__main__":
    check(sys.argv[1])
