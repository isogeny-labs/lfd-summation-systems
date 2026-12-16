"""Produce two exceptional-product witnesses per input with modular elimination."""

import csv
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from flint import nmod_mat

from crosscheck import root, tensor
from square import systems


def create(case):
    p, a, b, t = [int(case[key]) for key in ("p", "a", "b", "t")]
    _, constraints, target, rows = systems(tensor(p, a, b, t))
    matrix = np.vstack((constraints, target))
    m, n = matrix.shape
    rhs = np.zeros((m, 2), dtype=np.int64)
    for bit in range(5):
        idx = rows.index((1 << bit, 31 - (1 << (2 + bit % 3)), 15, 15, 15))
        rhs[m - len(rows) + idx, bit // 3] = 1
    reduced, rank = nmod_mat(np.hstack((matrix, rhs)).tolist(), p).rref(inplace=True)
    solution = np.zeros((n, 2), dtype=np.int64)
    col = 0
    for i in range(rank):
        while col < n and not reduced[i, col]:
            col += 1
        if col == n:
            raise ValueError("inconsistent system")
        solution[col] = [int(reduced[i, n + j]) for j in range(2)]
        col += 1
    if not np.array_equal(matrix @ solution % p, rhs):
        raise ValueError("solution failed direct multiplication")
    path = root / "witnesses" / f"{p}-{a}-{b}-{t}.csv"
    with path.open("w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["index", "first", "second"])
        for j in np.flatnonzero(solution.any(axis=1)):
            out.writerow([j, *solution[j]])
    print(path.name, rank, np.count_nonzero(solution, axis=0), flush=True)


if __name__ == "__main__":
    with (root / "coefficients.csv").open() as f:
        cases = list(csv.DictReader(f))
    (root / "witnesses").mkdir(exist_ok=True)
    with ProcessPoolExecutor(2) as pool:
        list(pool.map(create, cases))
