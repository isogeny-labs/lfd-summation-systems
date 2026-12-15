"""Replay arbitrary-target scripts and exhaust small modular shift counts."""

from itertools import combinations_with_replacement, product
from random import Random

from check_active import P, degree, plus, require, times
from check_width import core


def replay(B, k, r, cut, rng):
    low = [(1 << i, 0) for i in range(B)] + [(0, 1 << i) for i in range(r)]
    high = [(0, 1 << i) for i in range(r, k)]
    mask = set(product(range(1 << B), core(k, 1 << r)))
    target = {z: rng.randrange(1, P) for z in sorted(mask)}
    paid = 0

    def shift(row, bit):
        nonlocal paid
        require(degree(row) < B + r + 1, "saturated source")
        result = times(row, *bit, 1 << B, 1 << k)
        require(result.keys() <= mask, "outside support")
        paid += 1
        return result

    one = {(0, 0): 1}
    rows = [one] + [shift(one, b) for b in high]
    for b in low[:cut]:
        rows += [shift(row, b) for row in rows]
    offsets = [(0, 0)]
    for u, v in low[cut:]:
        offsets += [(i + u, j + v) for i, j in offsets]
    groups = []
    for u, v in offsets:
        group = {}
        for row in rows:
            i, j = next(iter(row))
            group = plus(group, row, target[i + u, j + v])
        groups.append(group)
    for b in low[cut:]:
        groups = [plus(x, shift(y, b)) for x, y in zip(groups[::2], groups[1::2])]
    require(groups == [target], "wrong result")
    require(paid == (k - r + 1) * (1 << cut) + len(offsets) - 2, "cost")
    return paid


def lower(d):
    bits = [1 << j for j in range(d)]
    count = 0
    for t in range(d + 1):
        for shifts in combinations_with_replacement(bits, t):
            reached = {0}
            for b in shifts:
                reached |= {(u + b) % (1 << d) for u in reached}
            if reached.issuperset(bits):
                require(t == d, "short shift sequence")
            count += 1
    return count


if __name__ == "__main__":
    rng = Random(641)
    counts = [
        replay(B, k, r, cut, rng)
        for B, k, r in [(0, 2, 1), (0, 32, 1), (2, 5, 2), (4, 4, 3), (2, 16, 2)]
        for cut in range(B + r + 1)
    ]
    print("scripts", len(counts), "products", sum(counts))
    print("shift multisets", sum(lower(d) for d in range(1, 9)))
