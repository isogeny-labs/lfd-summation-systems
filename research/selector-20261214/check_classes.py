"""Independently price orbit witnesses on both sides of the grid split."""

from collections import Counter
from itertools import product

from check_stages import polys
from check_transfer import require
from stage_cut import product_poly
from stage_depth import DepthLaw
from stage_scan import optimize_pivot
from stage_worst import class_onsets, class_witness, worst_onset


def verify(q, d, s, grid):
    k = class_onsets(q, d, s)[int(not grid)]
    modulus, labels = class_witness(q, d, s, grid)
    roots = Counter(labels)

    def scale(x, m):
        return None if x is None else x * m % modulus

    require(len(labels) == d and Counter(scale(x, q) for x in labels) == roots, "orbit")
    require(all(x is None or 0 <= x < modulus for x in labels), "label")
    is_grid = len(roots) == d and all(
        scale(x, 1 << modulus.bit_length()) == 0 for x in roots
    )
    require(is_grid == grid, "class")
    if k == s + 1:
        return

    def rank(part, i):
        images = Counter()
        for x, a in part.items():
            y = scale(x, 1 << i)
            images[y] = max(images[y], a)
        return sum(images.values())

    def price(t):
        simple = {x for x, a in roots.items() if a == 1 and scale(x, 1 << t) == 0}
        # Enumerate all Frobenius-stable omissions except when the whole
        # pivot divides the grid, where the unique optimum is the pivot.
        if len(simple) == d:
            return sum(min(1 << (t - 1 - i), rank(roots, i)) for i in range(s + 1, t))
        orbits = []
        while simple:
            x = next(iter(simple))
            group = set()
            while x in simple:
                simple.remove(x)
                group.add(x)
                x = scale(x, q)
            orbits.append(group)
        prices = []
        for bits in product([0, 1], repeat=len(orbits)):
            a = Counter(x for b, group in zip(bits, orbits) if b for x in group)
            b = roots - a
            prices.append(
                1
                + sum(
                    min(1 << (t - 1 - i), rank(a, i)) + min(1 << (t - i), rank(b, i))
                    for i in range(s + 1, t)
                )
            )
        return min(prices)

    slope = rank(roots, k + q.bit_length() * 2 + d.bit_length())
    require(price(k + 1) - price(k) == slope, (q, d, s, grid, "slope"))
    require(price(k) - price(k - 1) != slope, (q, d, s, grid, "onset"))


def main():
    maxima = examples = 0
    for q, limit in [(3, 8), (5, 6), (7, 5), (11, 3), (13, 3), (17, 3), (19, 2)]:
        for d in range(1, limit + 1):
            w = (d - 1).bit_length()
            actual = [[0, 0] for _ in range(6)]
            for f in polys(d, q):
                law = DepthLaw({**f, d: 1}, q)
                index = int(law.grid_depth is None)
                for i, row in enumerate(actual):
                    row[index] = max(row[index], law.onset(w + i))
            for i, row in enumerate(actual):
                require(tuple(row) == class_onsets(q, d, w + i), (q, d, w + i, row))
                maxima += 2
    print("exhaustive class maxima", maxima)
    require(class_onsets(31, 5, 3) == (8, 7), "degree five")
    pivot = product_poly([{2: 1, 1: 3, 0: 30}] + [{1: 1, 0: 30}] * 3, 31)
    law = DepthLaw(pivot, 31)
    require(law.grid_depth is None and law.onset(3) == 7, "witness")
    prices = [optimize_pivot(pivot, k, 3, 31)[0] for k in range(5, 11)]
    require(prices == [3, 7, 12, 15, 18, 21], "F31 price profile")
    for q in [
        3,
        5,
        7,
        9,
        11,
        13,
        17,
        19,
        23,
        25,
        27,
        31,
        41,
        49,
        73,
        81,
        97,
        127,
        193,
        257,
        7681,
    ]:
        for d in range(1, 65):
            w = (d - 1).bit_length()
            for s in [w, w + 1, w + 5]:
                require(max(class_onsets(q, d, s)) == worst_onset(q, d, s), "combined")
                for grid in [True, False]:
                    verify(q, d, s, grid)
                    examples += 1
    print("class witnesses", examples)


if __name__ == "__main__":
    main()
