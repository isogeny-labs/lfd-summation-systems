"""Independent coefficient and rank route via the lab's quadratic-norm evaluator."""

import csv
import itertools
import sys
from pathlib import Path

import numpy as np

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parents[1] / "scripts"))
import ic_bounds_msum as reference


def tensor(p, a, b, t):
    # No permutation compression. Evaluate all 17^5 ordered tuples. Each
    # matrix contraction has <=17 summands of size <=65536^2 before reduction.
    z = np.arange(17, dtype=np.int64)

    def mesh(d):
        x, y = np.meshgrid(z, np.arange(d, dtype=np.int64), indexing="ij")
        return reference.s3_abc(a, b, p, x.ravel(), y.ravel())

    P = np.column_stack(mesh(17)[::-1])
    for d in [5, 9]:
        pairs = reference.res_quad_batch(P, *mesh(d), p)
        P = pairs.reshape(-1, d) @ reference.inverse_vandermonde(d, p).T % p
    values = reference.res_quad_batch(P, *reference.s3_abc(a, b, p, z, t), p)
    full = values.reshape((17,) * 5)
    inverse = reference.inverse_vandermonde(17, p)
    for _ in range(5):
        full = np.tensordot(full, inverse, axes=([0], [1])) % p
    for j in range(1, 5):
        assert np.array_equal(full, full.swapaxes(0, j))
    return full


def matrix_rank(rows, p):
    # Gauss-Jordan on the transpose, independently of the incremental basis.
    m = np.array(rows, dtype=np.int64).T.copy()
    rank = 0
    for column in range(m.shape[1]):
        candidates = np.flatnonzero(m[rank:, column])
        if not len(candidates):
            continue
        pivot = rank + candidates[0]
        m[[rank, pivot]] = m[[pivot, rank]]
        v = m[rank] * pow(int(m[rank, column]), -1, p) % p
        m = (m - m[:, column, None] * v) % p
        m[rank] = v
        rank += 1
        if rank == len(m):
            break
    return rank


def verify(row):
    p, a, b, t = (int(row[k]) for k in ("p", "a", "b", "t"))
    full = tensor(p, a, b, t)
    for j in range(6):
        assert full[(16,) * j + (15,) * (5 - j)] == int(row[f"c{j}"])
    C = full[:, :, 15, 15, 15]
    padded = np.pad(C, ((0, 14), (0, 14)))
    weights = np.array([v.bit_count() for v in range(31)])
    total = weights[:, None] + weights[None, :]
    for key, mask in [
        ("rank7", total >= 7),
        ("rank6", total >= 6),
        (
            "outside_target",
            (total >= 6) & ~((weights[:, None] == 2) & (weights[None, :] == 4)),
        ),
    ]:
        rows = [
            np.roll(padded, (i, j), axis=(0, 1))[mask]
            for i, j in itertools.product(range(15), repeat=2)
        ]
        assert matrix_rank(rows, p) == int(row[key])
    print("checked", p, t, flush=True)


if __name__ == "__main__":
    with (root / "coefficients.csv").open() as f:
        records = list(csv.DictReader(f))
    assert len(records) == 8
    for row in records:
        verify(row)
