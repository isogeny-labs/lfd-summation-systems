"""Generate a signed local table and two shapes. Only the integer checks prove bounds."""
import sys

import numpy as np

from check_queue_products import F, J, S
from fit_third_trace import V, build


def shape(f):
    """Enclose sampled projective endpoints before the exact invariance test."""
    g = np.eye(12)[None]
    for _ in range(10):
        g = np.concatenate([g @ a for a in f])
    y = g[:, 1:, 0] / g[:, 0:1, 0]
    w = np.ones(len(y)) / len(y)
    for _ in range(60):
        gram = y.T @ (y * w[:, None])
        z = ((y @ np.linalg.inv(gram)) * y).sum(axis=1)
        w *= z
        w /= w.sum()
    lam, u = np.linalg.eigh(gram * z.max())
    a = (u * np.sqrt(lam)) @ u.T
    signs = np.array(J[1:])
    return .75 * (a + signs[:, None] * a * signs[None, :])


def search(f, retuned=False):
    # Balance the two queue matrices in the stationary covariance.
    cov = np.eye(12)
    for _ in range(120):
        cov = (f @ cov @ f.transpose(0, 2, 1)).mean(axis=0)
        cov /= cov[0, 0]
    u = np.linalg.cholesky(cov)
    inv = np.linalg.inv(u)
    g = inv @ f @ u
    ops, _, gauge, ticks = build(208, True) if retuned else build(128)
    n = ops[0].shape[0]
    x = np.zeros((n, 3, 12, 12))
    x[:, :, 0, 0] = [1, -.4384471872, 1]
    for step in range(48):
        out = np.zeros_like(x)
        for k in (0, 1):
            a = (V[k] @ (g[k] @ x).reshape(n, 3, 144)).reshape(n, -1)
            for b in (0, 1):
                out += (ops[1 + k - b] @ a).reshape(x.shape) @ g[b].T
        out /= out[:, 0, 0, 0].mean()
        if step % 8 == 7:
            print("step", step + 1, "change", np.max(np.abs(out - x)), flush=True)
        x = out
    return u @ x @ inv, ticks, gauge


if __name__ == "__main__":
    f = np.array(F, dtype=float) / S
    if len(sys.argv) != 2 and sys.argv[2:] != ["--retuned208"]:
        raise SystemExit("usage: fit_signed_queue.py OUTPUT [--retuned208]")
    table, ticks, gauge = search(f, sys.argv[2:] == ["--retuned208"])
    with open(sys.argv[1], "wb") as stream:
        for a, scale in [(shape(f), 7_500_000), (shape(f.transpose(0, 2, 1)), 8_200_000),
                         (table, 10**12), (ticks, 1), (gauge, 10**12)]:
            np.rint(scale * a).astype("<i8").tofile(stream)
