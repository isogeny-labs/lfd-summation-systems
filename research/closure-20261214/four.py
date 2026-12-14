"""Four-block leading projection split under two independent swaps."""

import csv
from itertools import product

import numpy as np
from flint import nmod_mat

from crosscheck import root, tensor


def pairs(items, anti):
    return [(i, j) for i in items for j in items if i < j or (not anti and i == j)]


def block(data, p, left, right, extras):
    outputs = [i for i in range(31) if i.bit_count() >= 3]

    def group(a):
        return pairs(outputs, a), pairs(range(15), a)

    x, u = group(left)
    y, v = group(right)
    rows = [
        (*a, *b) for a, b in product(x, y) if sum(z.bit_count() for z in a + b) >= 15
    ]
    special = {0, 7, 11, 13, 14}
    shifts = [
        (*a, *b)
        for a, b in product(u, v)
        if sum(z not in special for z in a + b) <= 1
        or (
            sum(z not in special for z in a + b) == 2
            and all(z in special or z in extras for z in a + b)
        )
    ]
    out = np.array(rows).T
    s = np.array(shifts).T

    def lookup(i, j, k, l):
        return data[tuple(out[d, :, None] - s[w] for d, w in enumerate((i, j, k, l)))]

    mat = lookup(0, 1, 2, 3)
    mat += (-1 if left else 1) * lookup(1, 0, 2, 3)
    mat += (-1 if right else 1) * lookup(0, 1, 3, 2)
    mat += (1 if left == right else -1) * lookup(1, 0, 3, 2)
    r = nmod_mat((mat % p).tolist(), p).rank()
    return len(rows), len(shifts), r


def run(row):
    p, a, b, t = [int(row[k]) for k in ("p", "a", "b", "t")]
    full = tensor(p, a, b, t)
    data = np.pad(full[:, :, :, :, 15], ((0, 28),) * 4)
    result = [p, a, b, t]
    count = 0
    for i, j in ((0, 0), (0, 1), (1, 1)):
        h, w, r = block(data, p, i, j, {1, 5, 10})
        print(p, t, i, j, h, w, r, flush=True)
        count += h * (2 if i != j else 1)
        result.extend((h, w, r))
        assert h == r
    assert count == 5625
    return result


if __name__ == "__main__":
    with (root / "coefficients.csv").open() as f:
        cases = list(csv.DictReader(f))
    data = [run(row) for row in cases]
    with (root / "four.csv").open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(
            ["p", "a", "b", "t"]
            + [
                f"{s}_{name}"
                for s in ("pp", "pm", "mm")
                for name in ("rows", "shifts", "rank")
            ]
        )
        writer.writerows(data)
