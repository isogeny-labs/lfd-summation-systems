"""Verify the s=3 link criterion at every depth and record the new intervals."""

import csv
from collections import Counter
from itertools import combinations
from pathlib import Path

root = Path(__file__).resolve().parent


def verify(k):
    vertices = set(range(5 * k))

    def four(holes):
        if any(i % k >= 5 for i in holes):
            return True
        pattern = tuple(sorted(Counter(i // k for i in holes).values()))
        return pattern in {(1, 1, 1, 1), (1, 1, 2), (1, 3)}

    for S in combinations(range(5 * k), 3):
        # Choose an unoccupied block to fill the fourth position.
        j = next(b * k for b in range(5) if all(i // k != b for i in S))
        assert j not in S and four((*S, j))
    for R in combinations(range(5 * k), 2):
        # Two adjacent anchors suffice. Every vertex is adjacent to at least
        # one of them. Both anchors are chosen outside R's blocks.
        a, b = [j * k for j in range(5) if all(i // k != j for i in R)][:2]
        assert four((*R, a, b))
        for i in vertices - set(R) - {a, b}:
            assert four((*R, a, i)) or four((*R, b, i))


def main():
    with (root / "three.csv").open() as f:
        rows = list(csv.DictReader(f))
    keys = ["p", "a", "b", "t"]

    def key(row):
        return tuple(row[k] for k in keys)

    covered = {
        key(r)
        for r in rows
        if int(r["high"]) == 875
        and int(r["with_bottom"]) - int(r["high_with_leakage"]) == 200
    }
    assert len(covered) == len(rows) == 8
    with (root / "bounds.csv").open() as f:
        bounds = list(csv.DictReader(f))
    assert len(bounds) == 36 and {key(r) for r in bounds} == covered
    depths = sorted({int(r["k"]) for r in bounds})
    for k in depths:
        verify(k)
    with (root / "three-bounds.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(keys + ["k", "lower", "two_block_upper", "three_block_upper"])
        for r in bounds:
            k = int(r["k"])
            assert k >= 5 and (int(r["p"]) - 1) % (2**k) == 0
            assert int(r["proposed_upper"]) == 5 * k - 2 and r["lower"] == "21"
            w.writerow([*key(r), k, 21, 5 * k - 2, 5 * k - 3])
    print("Verified depths", depths)


if __name__ == "__main__":
    main()
