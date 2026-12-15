"""Check degree-20 links and linear relations for the four-hole descent."""

import csv
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations_with_replacement, product

import numpy as np
from flint import nmod_mat

from crosscheck import matrix_rank, root, tensor
from three import solve_check


def systems(full):
    triples = list(product(range(31), repeat=3))
    high = []
    relaxed = []
    for u, v in combinations_with_replacement(range(17), 2):
        if u.bit_count() + v.bit_count() < 6:
            continue
        for x, y, z in triples:
            w = sum(t.bit_count() for t in (x, y, z, u, v))
            if w >= 19:
                high.append((x, y, z, u, v))
            if w == 18 and z < 16:
                relaxed.append((x, y, z, u, v))
    anchor = [
        (x, y, 15, 15, v)
        for x, y, v in product(range(31), range(31), range(16))
        if x.bit_count() + y.bit_count() + v.bit_count() == 10
    ]
    anchor.sort(key=lambda r: r[4] == 15)
    target = [
        (x, y, 15, 15, 15)
        for x, y in product(range(31), repeat=2)
        if sorted((x.bit_count(), y.bit_count())) == [1, 4]
    ]
    assert (len(high), len(relaxed), len(anchor), len(target)) == (1375, 1950, 750, 50)
    shifts = np.array(list(product(range(15), repeat=3))).T
    slices = {}

    def table(rows):
        result = []
        for x, y, z, i, j in rows:
            if (i, j) not in slices:
                slices[i, j] = np.pad(full[:, :, :, i, j], ((0, 28),) * 3)
            result.append(slices[i, j][x - shifts[0], y - shifts[1], z - shifts[2]])
        return np.array(result)

    return table(high + anchor), table(high + relaxed), table(target), target


def verify_legs(C, rows, p):
    n = C.shape[1]
    L = np.zeros((5, 5, n, 2, 5, 5), dtype=np.int64)
    T = np.zeros((5, 5, n), dtype=np.int64)
    for row, (x, y, *_) in zip(C, rows):
        if x.bit_count() == 1:
            a = x.bit_length() - 1
            b = (31 - y).bit_length() - 1
            T[a, b] = row
            for i in range(5):
                L[i, b, :, 0, i, a] = row
        else:
            a = y.bit_length() - 1
            b = (31 - x).bit_length() - 1
            for i in range(5):
                L[b, i, :, 1, i, a] = (-row) % p

    def check(m):
        r = nmod_mat(m.tolist(), p).rank()
        assert matrix_rank(m, p) == r
        return r

    return check(C), check(T.reshape(5, -1)), check(L.reshape(-1, 50).T)


def run(row):
    p, a, b, t = [int(row[k]) for k in ("p", "a", "b", "t")]
    anchor, M, target, rows = systems(tensor(p, a, b, t))
    ar = solve_check(anchor, 200, p)
    print(p, t, "anchor", ar, flush=True)
    B, n = nmod_mat(M.tolist(), p).nullspace()
    K = np.array(
        [[int(B[i, j]) for j in range(n)] for i in range(M.shape[1])], dtype=np.int64
    )
    assert M.shape[1] * (p - 1) ** 2 < 2**53
    assert np.all((M.astype(float) @ K.astype(float)).astype(np.int64) % p == 0)
    C = (target.astype(float) @ K.astype(float)).astype(np.int64) % p
    response, span, legs = verify_legs(C, rows, p)
    result = [p, a, b, t, ar, n, response, span, legs]
    print(result, flush=True)
    assert span == 5 and legs == 50
    return result


if __name__ == "__main__":
    with (root / "coefficients.csv").open() as f:
        cases = list(csv.DictReader(f))
    assert len(cases) == 8
    with ProcessPoolExecutor(2) as pool:
        data = list(pool.map(run, cases))
    with (root / "square.csv").open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(
            ["p", "a", "b", "t", "anchor", "nullity", "response", "span", "legs"]
        )
        writer.writerows(data)
