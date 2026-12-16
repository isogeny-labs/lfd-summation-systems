"""Partition at the tenth-place cap. Separate the two linked classes."""

from fractions import Fraction
from math import gcd

from check_eighth_classes import DELAYED, ORDINARY, shifts
from check_second_states import require


# If r is ±1 modulo 128, separate the first differing bit.
LIFTS = ((512, 127), (512, 129), (1024, 255), (1024, 257),
         (1024, 511), (2048, 1023), (4096, 2047))
MODULUS = 4096


def lift_transitions():
    # Compute the carry directly for two higher lifts of T and r.
    count = 0
    for m, p in LIFTS:
        for target in range(2*m):
            b, d = divmod(target % m, m//2)
            for r in (p, p+m):
                for i in (0, 1):
                    for k in (0, 1):
                        j = (d+i+k) % 2
                        child, parity = divmod(target-i+j+r*k, 2)
                        stored = ((d+b*(m//2)-i+j+p*k) % m)//2
                        require(parity == 0 and child % (m//2) == stored)
                        count += 1
    require(count == 163840)
    print(count, "ordinary lift transitions")


def partition():
    ordinary = {(m, p) for m, group in ORDINARY.items() for p in group}
    ordinary -= {(128, 9), (256, 63), (256, 65), (256, 127),
                 (512, 255), (1024, 511), (2048, 1023)}
    ordinary.update(LIFTS)
    delayed = {row for row in DELAYED if row[0] in (1, 3, 5, 7, 11, 15, 17, 21, 43)}
    delayed.update(((9, 1, 6, 1), (63, 1, 7, 1), (65, 1, 7, 1)))
    # (p,q,m) represents q*r = ±p (mod m), including exact centers.
    linked = {(1, 1, MODULUS)}
    counts = [0, 0, 0]
    remaining = set()
    for r in range(1, MODULUS, 2):
        a = sum(r % m in (p, m-p) for m, p in ordinary)
        b = sum(q*r % (2 << d) in (p, (2 << d)-p) for p, q, d, _ in delayed)
        c = sum(q*r % m in (p, m-p) for p, q, m in linked)
        require(a+b+c == 1)
        if c:
            remaining.add(r)
        for i, v in enumerate((a, b, c)):
            counts[i] += v
    require(counts == [1454, 592, 2])
    require(remaining == {1, MODULUS-1})
    print("ordinary, delayed, linked", counts)
    return remaining


def pairs(remaining):
    linked = []
    total = 0
    for p in range(1, 256, 2):
        for q in range(1, 256, 2):
            if gcd(p, q) != 1:
                continue
            total += 1
            r = p*pow(q, -1, MODULUS) % MODULUS
            # Independent description without a modular inverse.
            same = (p-q) % MODULUS == 0
            opposite = (p+q) % MODULUS == 0
            require((r in remaining) == (same or opposite))
            if r in remaining:
                linked.append((p, q))
    require(total == 13231 and linked == [(1, 1)])
    print(total, "pairs through 255, only the endpoint in linked classes")

    # For each even sum s=p+q, the admissible p are the units modulo s.
    by_sum = sum(gcd(p, s) == 1 for s in range(2, MODULUS, 2)
                 for p in range(1, s, 2))
    require(by_sum == 1699019)
    require(Fraction(7474, 301) / Fraction(248301, 10000)
            == Fraction(74740000, 74738601) > 1)
    print(by_sum, "coprime odd pairs with sum below", MODULUS)


def rates():
    # Check the strict separators and the loss from the final linked cap.
    require(Fraction(273, 11) < Fraction(422, 17) < Fraction(720, 29)
            < Fraction(22991, 926) < Fraction(3327, 134)
            < Fraction(248301, 10000) < Fraction(496611, 20000)
            < Fraction(7474, 301) < Fraction(1912, 77) < Fraction(2061, 83))
    require(Fraction(7474, 301) / Fraction(496611, 20000)
            == Fraction(149480000, 149479911) > 1)


if __name__ == "__main__":
    rates()
    lift_transitions()
    pairs(partition())
    shifts(1, 3, 8, 2)
    shifts(3, 1, 7, 4)
    shifts(7, 1, 6, 1)
    shifts(9, 1, 6, 1)
    for p in (63, 65):
        shifts(p, 1, 7, 1)
