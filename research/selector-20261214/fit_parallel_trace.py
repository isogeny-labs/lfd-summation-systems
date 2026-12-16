"""Fit a signed upper test for two parallel correlations."""
from itertools import product
import sys

import numpy as np

from fit_third_trace import build, ell, V


def apply(G, mats, vertex=None):
    a = G
    for B in mats:
        a = (B @ a.reshape(a.shape[0], -1)).reshape((len(B), *a.shape[1:])).transpose(1, 0, 2)
    return a if vertex is None else a @ vertex.T


def parallel_edges(G, B, U=None):
    if U is None:
        U = B
    return sum(apply(G, [U[x-y+1], B[x-y+1]], np.kron(V[x], V[y]))
               for x, y in product(range(2), repeat=2))


def tucker(n, r):
    """Project the four-branch power iteration into an adaptive basis."""
    ops, lam, vv, ix = build(n)
    base = lam ** 2 * (1 + 17 ** 0.5) / 2
    A = (ops[0] + 2 * ops[1] + ops[2]) / 4
    D = A.shape[0]
    mu = np.ones(D) / D
    for i in range(80):
        mu = A.T @ mu
    mu = 0.75 * mu + 0.25 / D
    v = mu ** 0.5
    F = np.ones((len(mu), 1))
    z = np.array([1, -0.438, 1])
    G = np.kron(z, z).reshape(1, 1, 9)
    for i in range(60):
        M = np.stack([t @ F for t in ops])
        d = F.shape[1]
        if i % 2 == 0 or i > 48:
            B = F.T * mu @ M
            L = M.transpose(1, 0, 2).reshape(len(v), -1)
            Q, R = np.linalg.qr(L * v[:, None], mode='reduced')
            U = R.reshape(-1, 3, d).transpose(1, 0, 2)
            Z = parallel_edges(G, B, U)
            # Keep the strongest directions of the first unfolding.
            A = Z.reshape(len(Q.T), -1)
            e, D = np.linalg.eigh(A @ A.T)
            k = min(r, (e > 1e-25 * e[-1]).sum())
            F = Q @ D[:, ::-1][:, :k] / v[:, None]
            if F[0, 0] < 0:
                F[:, 0] *= -1
        B = F.T * mu @ M
        H = parallel_edges(G, B)
        lam = H[0, 0, 0]
        G = H / lam
        if i % 10 == 0 or i == 59:
            print(i, lam, base * lam ** 0.5, d, flush=True)
    M = np.stack([t @ F for t in ops])
    return (F, M, G, mu, vv, ix, lam)


def balance(A, Q, T, it):
    """Balance the two axes of the residual together."""
    k = len(Q.T)
    L = np.eye(k)
    for j in range(it):
        a = apply(A, [L] * 2, np.kron(T, T))
        a = a.reshape(k, -1)
        print(j, np.linalg.norm(a), flush=True)
        C = a @ a.T
        B = ell(Q @ np.linalg.inv(L), C, 25)
        e, U = np.linalg.eigh(B @ B.T)
        M = U * e ** 0.25 @ U.T
        L = np.linalg.solve(M, L)
        L *= np.linalg.norm(Q @ np.linalg.inv(L), axis=1).max()
    return L


def main():
    n, r = 128, 32
    F, M, G, mu, vv, ix, lam = tucker(n, r)
    b = (17 ** 0.5 - 5) / 2
    T = np.array([[0.5, 1, 0.5], [0.5, 0, -0.5], [0.5, -1, 0.5]]) / np.array([1 + b, (1 - b * b) ** 0.5, 1 - b])[:, None]
    T[1] *= 2 ** 0.5
    L = np.column_stack([F, M.transpose(1, 0, 2).reshape(len(mu), -1)])
    Q, R = np.linalg.qr(L * np.sqrt(mu[:, None]))
    Q /= np.sqrt(mu[:, None])
    Q /= F[:, :1]
    # Augment the basis by all its images before subtracting the parent.
    Y = parallel_edges(G, R[:, r:].reshape(4 * r, 3, r).transpose(1, 0, 2))
    Y[:r, :r] -= lam * apply(G, [R[:r, :r]] * 2)
    Yfit = balance(Y, Q, T, 9)
    Zfit = Q @ np.linalg.inv(Yfit)
    Rfit = Yfit @ R
    # Separately balance the two nonleading modes of the parent.
    F0 = F / F[:, :1]
    h = apply(G, [np.eye(r)] * 2, np.kron(T, T))
    P = F0[:, 1:]
    L = np.eye(r - 1)
    for a in range(10):
        Z = apply(h[1:, 1:], [L, L]).reshape(r - 1, -1)
        B = ell(P @ np.linalg.inv(L), Z @ Z.T, 25)
        e, U = np.linalg.eigh(B @ B.T)
        N = U * e ** 0.25 @ U.T
        L = np.linalg.solve(N, L)
        L *= np.linalg.norm(P @ np.linalg.inv(L), axis=1).max()
    Zh = P @ np.linalg.inv(L)
    with open(sys.argv[1], 'wb') as stream:
        ix.astype('<i8').tofile(stream)
        for a in (vv, F, G, Zfit, Rfit, Zh, L):
            np.rint(np.ascontiguousarray(a) * 2 ** 51).astype('<i8').tofile(stream)
if __name__ == '__main__':
    main()
