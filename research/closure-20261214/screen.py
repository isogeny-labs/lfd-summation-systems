"""Test the degree-17 fixed three-block ansatz under swap and full symmetry."""

import csv
from itertools import combinations_with_replacement, groupby, permutations, product

import numpy as np
from flint import nmod_mat

from crosscheck import matrix_rank, root, tensor


def matrix(full, anti):
    # Representatives of output coefficients of total weight >= 18.
    high = [x for x in range(31) if x.bit_count() >= 2]
    pairs = [
        (i, j)
        for i, j in combinations_with_replacement(range(17), 2)
        if i.bit_count() + j.bit_count() >= 6
    ]
    out = []
    for i, j in pairs:
        for x, y, z in product(high, repeat=3):
            if not (x < y if anti else x <= y <= z):
                continue
            if sum(u.bit_count() for u in (x, y, z, i, j)) >= 18:
                out.append((x, y, z, i, j))
    # Shifts: two signed terms per anti column, distinct orbit sums otherwise.
    if anti:
        shifts = [
            [(i, j, k), (j, i, k)] for i, j, k in product(range(15), repeat=3) if i < j
        ]
    else:
        shifts = [
            sorted(set(permutations(s)))
            for s in combinations_with_replacement(range(15), 3)
        ]
    assert len(shifts) == (1575 if anti else 680)
    columns = []
    for position in range(2 if anti else 6):
        idx = [i for i, s in enumerate(shifts) if len(s) > position]
        values = np.array([shifts[i][position] for i in idx]).T
        columns.append((idx, values, -1 if anti and position else 1))
    result = np.zeros((len(out), len(shifts)), dtype=np.int64)
    # Group output rows by the same final two exponents.

    offset = 0
    for (i, j), group in groupby(out, lambda r: r[-2:]):
        block = np.array(list(group))
        v = np.pad(full[:, :, :, i, j], ((0, 28),) * 3)
        rows = result[offset : offset + len(block)]
        offset += len(block)
        for ix, sh, sign in columns:
            for first in range(0, len(rows), 100):
                sl = slice(first, first + 100)
                indices = tuple(block[sl, axis, None] - sh[axis] for axis in range(3))
                rows[sl, ix] += sign * v[indices]
    return result, out, shifts


def project(full, p, shifts, K):
    # Expand the anti basis into all 3375 shifts and close under permutations.
    cubes = np.zeros((15, 15, 15, K.shape[1]), dtype=np.int64)
    for h, (pos, neg) in enumerate(shifts):
        cubes[pos] = K[h]
        cubes[neg] = (-K[h]) % p
    basis = np.hstack(
        [
            cubes.transpose(*perm, 3).reshape(3375, -1)
            for perm in ((0, 1, 2), (0, 2, 1), (2, 0, 1))
        ]
    )
    # Project to the rows surviving completion of Z,U,V with a single bit each.
    exps = [
        (x, y)
        for x, y in product(range(31), repeat=2)
        if x.bit_count() + y.bit_count() == 5
    ]
    r = np.array(list(product(range(15), repeat=3))).T
    v = np.pad(full[:, :, :, 15, 15], ((0, 28),) * 3)
    result = np.hstack(
        [
            np.array([v[x - r[0], y - r[1], z - r[2]] for x, y in exps]) @ basis % p
            for z in (15, 23, 27, 29, 30)
        ]
    )
    return basis, exps, result


def verify_witness(full, p, witness, exps, response):
    # Direct convolution by shifted slices, without compressing X,Y,Z or
    # using padded negative lookups. U,V are interchangeable in full.
    shifts = [(tuple(s), int(witness[tuple(s)])) for s in np.argwhere(witness)]
    w = np.array([i.bit_count() for i in range(31)])
    w3 = w[:, None, None] + w[None, :, None] + w[None, None, :]
    for u, v in combinations_with_replacement(range(17), 2):
        remaining = 18 - u.bit_count() - v.bit_count()
        if remaining > 12:
            continue
        block = np.zeros((31,) * 3, dtype=np.int64)
        for (i, j, k), scale in shifts:
            block[i : i + 17, j : j + 17, k : k + 17] += scale * full[:, :, :, u, v]
        block %= p
        assert not block[w3 >= remaining].any()
        if u == v == 15:
            assert np.array_equal([block[x, y, 15] for x, y in exps], response)


def run(p, a, b, t):
    assert 6 * 3375 * (p - 1) ** 2 < 2**63
    full = tensor(p, a, b, t)

    def rank(m):
        return nmod_mat((m % p).tolist(), p).rank()

    sym, _, _ = matrix(full, False)
    assert sym.shape == (1910, 680)
    sr = rank(sym)
    assert sr == 680
    anti, _, shifts = matrix(full, True)
    assert anti.shape == (3875, 1575)
    A = nmod_mat((anti % p).tolist(), p)
    X, n = A.nullspace()
    K = np.array(
        [[int(X[i, j]) for j in range(n)] for i in range(len(shifts))], dtype=np.int64
    )
    assert n == 72 and A.rank() + n == len(shifts)
    assert np.all((anti @ K) % p == 0)
    assert rank(K) == n
    basis, exps, result = project(full, p, shifts, K)
    kernel = rank(basis)
    fixed = result[:, : basis.shape[1]]
    target = np.array([x.bit_count() == 1 for x, y in exps])
    mixed = np.array([x.bit_count() in (2, 3) for x, y in exps])
    assert len(exps) == 250 and target.sum() == 25
    assert kernel == 106 and rank(fixed) == kernel
    j = int(np.flatnonzero(fixed[target].any(axis=0))[0])
    verify_witness(full, p, basis[:, j].reshape((15,) * 3), exps, fixed[:, j])
    row = {
        "p": p,
        "a": a,
        "b": b,
        "t": t,
        "symmetric_rank": sr,
        "anti_nullity": n,
        "kernel": kernel,
    }
    for label, m in [("fixed", fixed), ("combined", result)]:
        for name, sub in [
            ("rank", m),
            ("target", m[target]),
            ("off_target", m[~target]),
            ("mixed", m[mixed]),
        ]:
            r = rank(sub)
            assert matrix_rank(sub, p) == r
            row[label + "_" + name] = r
    assert [
        row[f"{label}_{key}"]
        for label in ("fixed", "combined")
        for key in ("rank", "target", "off_target", "mixed")
    ] == [106, 10, 106, 106, 140, 10, 140, 134]
    print(row, flush=True)
    return row


if __name__ == "__main__":
    with (root / "coefficients.csv").open() as f:
        cases = list(csv.DictReader(f))
    assert len(cases) == 8
    rows = [run(*(int(row[k]) for k in ("p", "a", "b", "t"))) for row in cases]
    with (root / "screen.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
