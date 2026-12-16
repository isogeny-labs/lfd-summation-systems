"""Floating-point search only. Pass the output to check_kappa.cpp."""
import sys

import numpy as np

from fit_third_trace import V, build, ell


MULTIPLIERS = (3, 5, 7, 9, 11, 15, 17, 21, 43, 63, 65)
T = np.array([[3072, 6144, 3072], [2720, 0, -2720], [1200, -2400, 1200]]) / 3468


def contract(X, U):
    """Change both local bases. Keep the coarse carry and 9 form entries."""
    n, r, s, k = X.shape
    A = (U @ X.transpose(1, 0, 2, 3).reshape(r, -1)).reshape(len(U), n, s, k)
    B = (U @ A.transpose(2, 1, 0, 3).reshape(s, -1)).reshape(len(U), n, len(U), k)
    return B.transpose(1, 2, 0, 3)


def advance(X, B, u):
    """Use the same remainder bit in the two parallel correlations."""
    images = [contract(X, b) for b in B]
    carry = np.arange(-u, u)
    result = 0
    for x in range(2):
        for y in range(2):
            q, t = np.divmod(carry + u * (x - y), 2)
            Z = np.where((t == 0)[:, None, None, None], images[0][q + u], images[1][q + u])
            result = result + Z @ np.kron(V[x], V[y]).T
    return result


def basis(n, r):
    """Select one common basis from all seven-bit suffixes."""
    ops, _, h, ticks = build(n)
    k = n * (n + 1) // 2
    # Both the input bit and the local carry range over 0, 1.
    ops = [op[k:, k:] for op in ops[1:]]
    A = (ops[0] + ops[1]) / 2
    mu = np.ones(A.shape[0]) / A.shape[0]
    for _ in range(60):
        mu = A.T @ mu
    mu = 0.75 * mu + 0.25 / len(mu)
    w = np.sqrt(mu[:, None])

    F = np.ones((len(mu), 1))
    for _ in range(7):
        F = np.column_stack([op @ F for op in ops])
    F -= (mu @ F)[None, :]
    U, _, _ = np.linalg.svd(F * w, full_matrices=False)
    F = np.column_stack([np.ones(len(mu)), U[:, :r - 1] / w])
    M = np.stack([op @ F for op in ops])
    B = (F.T * mu) @ M
    # Include the full images before measuring the residual.
    Q, R = np.linalg.qr(np.column_stack([F, *M]) * w)
    return F, B, Q / w, R, h, ticks


def power(B, u):
    r = B.shape[1]
    p = np.array([1, -0.438, 1])
    G = np.zeros((2 * u, r, r, 9))
    G[:, 0, 0] = np.kron(p, p)
    for _ in range(62):
        H = advance(G, B, u)
        lam = H[u, 0, 0, 0]
        G = H / lam
    return G, lam


def balance(X, Q):
    """Fit a common ellipsoid for both modes and all coarse carries."""
    k = Q.shape[1]
    L = np.eye(k)
    for _ in range(6):
        A = contract(X, L).transpose(1, 0, 2, 3).reshape(k, -1)
        B = ell(Q @ np.linalg.inv(L), A @ A.T, 12)
        e, U = np.linalg.eigh(B @ B.T)
        M = U * np.maximum(e, e[-1] * 1e-14) ** 0.25 @ U.T
        L = np.linalg.solve(M, L)
        L *= np.linalg.norm(Q @ np.linalg.inv(L), axis=1).max()
    return L


def search(F, B, Q, R, u):
    G, lam = power(B, u)
    r = F.shape[1]
    TT = np.kron(T, T)
    L = balance(G[:, 1:, 1:] @ TT.T, F[:, 1:])
    Zh = F[:, 1:] @ np.linalg.inv(L)
    images = np.stack(np.hsplit(R, 3)[1:])
    Y = advance(G, images, u) - lam * contract(G, R[:, :r])
    U = balance(Y @ TT.T, Q)
    # Rotate the residual basis to keep the products accurate even when
    # the ellipsoid is ill-conditioned.
    _, s, VT = np.linalg.svd(U)
    Z = np.linalg.solve((s[:, None] * VT).T, Q.T).T
    Rfit = (s[:, None] * VT) @ R
    return lam, G, Z, Rfit, Zh, L


def main():
    modes = {"--sixteenth": (31, 33, 85), "--order255": (255, 257)}
    if len(sys.argv) == 2:
        multipliers = MULTIPLIERS
    elif len(sys.argv) == 3 and sys.argv[2] in modes:
        multipliers = modes[sys.argv[2]]
    else:
        raise SystemExit("usage: fit_kappa.py OUTPUT [--sixteenth|--order255]")
    F, B, Q, R, h, ticks = basis(64, 32)
    with open(sys.argv[1], 'wb') as stream:
        def emit(*arrays):
            for a in arrays:
                np.rint(a * 2 ** 51).astype('<i8').tofile(stream)

        ticks.astype('<i8').tofile(stream)
        emit(h, F)
        for u in multipliers:
            lam, G, Z, Rfit, Zh, L = search(F, B, Q, R, u)
            alpha = round(lam * 10 ** 9)
            print(u, alpha, flush=True)
            np.array(alpha, dtype='<i8').tofile(stream)
            emit(G, Z, Rfit, Zh, L)


if __name__ == '__main__':
    main()
