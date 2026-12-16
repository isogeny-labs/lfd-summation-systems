"""Partition at the tenth-place cap. Keep all open classes explicit."""

from collections import Counter
from math import gcd

from check_eighth_classes import DELAYED, ORDINARY, shifts
from check_second_states import require


def partition():
    ordinary = {(m, p) for m, group in ORDINARY.items() for p in group}
    ordinary -= {(128, 9), (256, 63), (256, 65), (256, 127),
                 (512, 255), (1024, 511), (2048, 1023)}
    delayed = {row for row in DELAYED if row[0] in (1, 3, 5, 7, 11, 15, 17, 21, 43)}
    delayed.update(((9, 1, 6, 1), (63, 1, 7, 1), (65, 1, 7, 1)))
    # (p,q,m) represents q*r = ±p (mod m), including exact centers.
    pending = {(p, 1, 256) for p in (1, 127)}
    counts = [0, 0, 0]
    remaining = set()
    for r in range(1, 2048, 2):
        a = sum(r % m in (p, m-p) for m, p in ordinary)
        b = sum(q*r % (2 << d) in (p, (2 << d)-p) for p, q, d, _ in delayed)
        c = sum(q*r % m in (p, m-p) for p, q, m in pending)
        require(a+b+c == 1)
        if c:
            remaining.add(r)
        for i, v in enumerate((a, b, c)):
            counts[i] += v
    require(counts == [696, 296, 32])
    print("ordinary, delayed, pending", counts)
    return remaining


def pairs(remaining):
    by_sum_or_difference = Counter()
    total = 0
    for p in range(1, 256, 2):
        for q in range(1, 256, 2):
            if gcd(p, q) != 1:
                continue
            total += 1
            r = p*pow(q, -1, 2048) % 2048
            # Independent description without a modular inverse.
            same = (p-q) % 128 == 0
            opposite = (p+q) % 128 == 0
            require((r in remaining) == (same or opposite))
            if same:
                by_sum_or_difference["difference", abs(p-q)] += 1
            if opposite:
                by_sum_or_difference["sum", p+q] += 1
    require(by_sum_or_difference == {
        ("difference", 0): 1, ("difference", 128): 128,
        ("sum", 128): 64, ("sum", 256): 128, ("sum", 384): 42,
    })
    count = sum(by_sum_or_difference.values())
    require(total == 13231 and count == 363)
    print(count, "pairs in pending classes, including exact centers")


if __name__ == "__main__":
    pairs(partition())
    shifts(1, 3, 8, 2)
    shifts(3, 1, 7, 4)
    shifts(7, 1, 6, 1)
    shifts(9, 1, 6, 1)
    for p in (63, 65):
        shifts(p, 1, 7, 1)
