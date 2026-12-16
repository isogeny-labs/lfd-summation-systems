"""Independent support enumeration for the degree-(5k-4) argument."""

import csv
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path

root = Path(__file__).resolve().parent


def verify_links(extra):
    # At most five high bits occur in a local test. Their block is irrelevant.
    vertices = set(range(25 + extra))
    anchors = set(range(4, 25, 5))

    def exceptional(s):
        return max(s) < 25 and len({v // 5 for v in s}) == 1

    def available(t):
        low = [v for v in t if v < 25]
        counts = Counter(v // 5 for v in low)
        if len(low) < 5:
            # Add distinct singleton blocks to get five low holes.
            return max(counts.values(), default=0) < 4
        parts = sorted(counts.values())
        return parts in ([1] * 5, [1, 1, 1, 2]) or (
            parts in ([1, 1, 3], [1, 2, 2])
            and any(v in anchors and counts[v // 5] == 1 for v in low)
        )

    for s in combinations(vertices, 4):
        if not exceptional(s):
            assert any(available((*s, j)) for j in anchors - set(s))
    for r in combinations(vertices, 3):
        a, b = [v for v in anchors if all(i // 5 != v // 5 for i in r)][:2]
        assert available((*r, a, b))
        for i in vertices - set(r) - {a, b}:
            if not exceptional((*r, i)):
                assert available((*r, a, i)) or available((*r, b, i))


def verify_support(k):
    # Track the product of the three bits and every higher bit directly
    # by exponent addition modulo 2^k, without the degree-drop argument.
    high = 2**k - 32
    weights = [
        [((x + high + (16 if i >= 2 else 0)) % (2**k)).bit_count() for x in range(31)]
        for i in range(5)
    ]
    for u, v in combinations_with_replacement(range(17), 2):
        if u.bit_count() + v.bit_count() < 5:
            continue
        for x, y, z in product(range(31), repeat=3):
            exps = (x, y, z, u, v)
            w = sum(i.bit_count() for i in exps)
            if w not in (17, 18) or (w == 18 and z < 16):
                continue
            holes = [k - col[e] for col, e in zip(weights, exps)]
            assert sum(holes) >= 5
            if sum(holes) == 5:
                assert w == 17 and min(holes[:2]) >= 1
                if max(holes) >= 4:
                    assert sorted(holes) == [0, 0, 0, 1, 4] and z == u == v == 15


def read(name):
    with (root / name).open() as f:
        return list(csv.DictReader(f))


def key(r):
    return tuple(r[i] for i in ("p", "a", "b", "t"))


def main():
    four = read("four.csv")
    square = read("square.csv")
    bounds = read("three-bounds.csv")
    assert len(bounds) == 36 and len(four) == len(square) == 8
    assert set(map(key, bounds)) == set(map(key, four)) == set(map(key, square))
    assert len(set(map(key, square))) == 8
    for r in four:
        assert [int(r[f"{s}_rank"]) for s in ("pp", "pm", "mm")] == [1725, 1400, 1100]
    for r in square:
        assert [
            int(r[f]) for f in ("anchor", "nullity", "response", "span", "legs")
        ] == [1869, 980, 30, 5, 50]
    for n in (0, 5):
        verify_links(n)
    for k in sorted({int(r["k"]) for r in bounds}):
        verify_support(k)
    with (root / "square-bounds.csv").open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(
            ["p", "a", "b", "t", "k", "lower", "previous_upper", "proposed_upper"]
        )
        for r in bounds:
            k = int(r["k"])
            assert k >= 5 and (int(r["p"]) - 1) % 2**k == 0
            assert int(r["three_block_upper"]) == 5 * k - 3 and r["lower"] == "21"
            writer.writerow([*key(r), k, 21, 5 * k - 3, 5 * k - 4])
    print("Checked ranks and support for 36 proposed intervals on eight inputs.")


if __name__ == "__main__":
    main()
