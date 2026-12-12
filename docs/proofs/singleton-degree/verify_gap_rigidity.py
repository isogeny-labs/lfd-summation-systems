"""Finite checks for the overlap identities and the Lipschitz crossing bound."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def overlaps():
    size = 9
    whole = (1 << size) - 1

    def arc(start, length):
        return sum(1 << ((start + j) % size) for j in range(length))

    # The masks record > h, > H and > a still higher test level.
    profiles = [(0, 0, 0)]
    for i in range(size):
        for n in range(1, size):
            profiles.append((arc(i, n), arc(i+1, max(0, n-2)),
                             arc(i+2, max(0, n-4))))
    # Include zero-margin boundary cells to model a limiting partition.
    for i in range(size):
        for n in (1, 2, 3):
            profiles.append((arc(i, n), arc(i, n), arc(i, n-1)))
    count = 0
    equal = 0
    for triple in combinations_with_replacement(profiles, 3):
        low, mid, top = zip(*triple)
        anchor = max(low, key=int.bit_count)
        union = mid[0] | mid[1] | mid[2]
        outside = whole ^ anchor
        gap = ((low[0] | low[1] | low[2]) & ~union).bit_count()
        missing = (anchor & ~union).bit_count()
        spill = (union & outside).bit_count()
        total = sum(x.bit_count() for x in mid)
        cost = total - union.bit_count()
        high = sum(x.bit_count() for x in top) - (top[0] | top[1] | top[2]).bit_count()
        assert 0 <= high <= cost
        assert missing <= gap
        assert cost + spill == total - anchor.bit_count() + missing
        assert sum((x & outside).bit_count() for x in mid) <= cost + spill
        if gap == 0 and total == anchor.bit_count() and sum(bool(x) for x in mid) >= 2:
            assert not cost and anchor == union
            equal += 1
        count += 1
    assert equal > 1
    print("finite overlap triples", count, "saturated triples", equal)


def crossings():
    # Piecewise linear maps on [0,4] with integral heights, slopes at most 4.
    # Test the distribution on all unions of the three open unit height bins.
    count = 0
    for a, b in product(range(5), repeat=2):
        heights = [4, a, 0, b, 4]
        edges = list(zip(heights, heights[1:]))
        slope = max(abs(x-y) for x, y in edges)
        for mask in range(1, 8):
            masses = []
            for x, y in edges:
                lo, hi = sorted((x, y))
                bins = sum((mask >> j) & 1 for j in range(lo, hi))
                masses.append(F(bins, hi-lo) if hi > lo else F(0))
            bound = F(mask.bit_count(), slope)
            assert sum(masses[:2]) >= bound and sum(masses[2:]) >= bound
            # Discard any collection of whole edges as an exceptional set.
            for lost in range(16):
                retained = sum(m for j, m in enumerate(masses) if not (lost >> j) & 1)
                assert retained + lost.bit_count() >= 2*bound
                count += 1
    print("two-crossing tests with deletions", count)


if __name__ == "__main__":
    overlaps()
    crossings()
