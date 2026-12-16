"""Search only. Feed the binary output to check_third_trace.cpp."""
from itertools import product
import sys

import numpy as np
import scipy.sparse as sp


# The rank-22 tests retain both axes and reflect the interior ticks.
ISOLATION = {
    352: [
        0, 13, 19, 27, 35, 38, 49, 53, 60, 68, 76, 83, 94, 103,
        111, 120, 132, 136, 144, 153, 161, 170, 180, 189, 195, 205, 209, 216,
        222, 228, 233, 240, 248, 252, 257, 261, 265, 270, 277, 280, 283, 288,
        294, 300, 305, 308, 311, 315, 320, 324, 328, 333, 336, 339, 341, 343,
        344, 346, 349, 350, 353, 355, 357, 360, 363, 365, 367, 369, 370, 373,
        375, 377, 379, 381, 384, 387, 390, 393, 396, 400, 402, 405, 408, 411,
        414, 417, 420, 424, 427, 429, 432, 435, 438, 440, 443, 446, 447, 450,
        453, 455, 457, 460, 462, 464, 466, 468, 469, 471, 472, 474, 476, 477,
        480, 483, 484, 486, 488, 489, 492, 493, 495, 497, 500, 502, 505, 508,
        511, 514, 516, 519, 520, 523, 525, 528, 531, 535, 540, 545, 548, 553,
        556, 560, 564, 567, 570, 576, 582, 585, 589, 592, 596, 600, 606, 609,
        612, 617, 623, 630, 636, 640, 643, 648, 654, 660, 666, 673, 678, 682,
        686, 690, 694, 700, 702, 706, 710, 714, 720],
    384: [
        0, 13, 22, 31, 34, 41, 44, 52, 60, 68, 74, 80, 90, 100,
        108, 112, 120, 130, 135, 144, 152, 157, 161, 166, 172, 180, 184, 192,
        196, 202, 206, 216, 226, 233, 240, 245, 249, 253, 257, 264, 270, 277,
        280, 283, 288, 290, 294, 295, 300, 302, 306, 308, 311, 315, 320, 324,
        328, 331, 334, 337, 339, 341, 343, 344, 346, 348, 350, 352, 354, 356,
        357, 360, 363, 365, 366, 368, 369, 371, 373, 375, 377, 379, 381, 383,
        385, 387, 390, 392, 393, 396, 400, 402, 405, 408, 411, 414, 416, 420,
        423, 425, 428, 432, 435, 437, 440, 443, 446, 447, 450, 452, 453, 455,
        458, 460, 461, 463, 464, 466, 468, 470, 472, 473, 475, 477, 480, 483,
        485, 486, 488, 490, 491, 493, 495, 497, 499, 501, 504, 507, 510, 512,
        514, 518, 520, 524, 527, 529, 531, 534, 536, 540, 542, 546, 548, 552,
        554, 560, 566, 570, 576, 580, 585, 589, 591, 595, 600, 607, 612, 617,
        619, 624, 630, 637, 640, 643, 648, 654, 656, 660, 666, 670, 675, 679,
        682, 686, 690, 694, 698, 702, 704, 709, 713, 714, 720],
}


def build(n, retuned=False):
    """Form the three sparse edge operators on unordered pairs."""
    ix = np.array([
        0, 77, 115, 136, 180, 216, 241, 270, 285, 300,
        318, 338, 360, 380, 394, 405, 420, 432, 440, 450,
        462, 480, 500, 518, 540, 560, 577, 600, 614, 630,
        652, 680, 720, 760, 788, 810, 826, 840, 863, 880,
        900, 922, 940, 960, 978, 990, 1000, 1008, 1020, 1035,
        1046, 1060, 1080, 1102, 1122, 1140, 1155, 1170, 1199, 1224,
        1260, 1304, 1325, 1363] if n == 64 else [
        0, 60, 75, 90, 108, 120, 132, 147, 161, 180,
        209, 225, 240, 249, 270, 288, 298, 309, 320, 328,
        334, 339, 344, 360, 375, 379, 384, 390, 393, 400,
        408, 412, 420, 432, 437, 442, 450, 455, 462, 466,
        480, 495, 499, 504, 510, 516, 520, 525, 531, 540,
        556, 566, 576, 583, 600, 616, 628, 640, 654, 660,
        666, 675, 682, 690, 720, 750, 758, 765, 774, 780,
        786, 800, 812, 824, 840, 857, 864, 874, 884, 900,
        909, 915, 920, 924, 930, 936, 941, 945, 960, 974,
        978, 985, 990, 998, 1003, 1008, 1020, 1028, 1032, 1040,
        1047, 1050, 1056, 1061, 1065, 1080, 1096, 1101, 1106, 1112,
        1120, 1131, 1142, 1152, 1170, 1191, 1200, 1215, 1231, 1260,
        1279, 1293, 1308, 1320, 1332, 1350, 1365, 1380])
    if n in ISOLATION:
        half = ISOLATION[n]
        ix = np.array(half+[1440-j for j in half[-2:0:-1]])
        assert len(ix) == n
    elif retuned:
        half = [
            0, 19, 21, 39, 60, 75, 90, 108, 120, 132, 147, 161,
            180, 195, 208, 216, 225, 240, 252, 260, 270, 280, 287, 294,
            300, 308, 314, 320, 324, 328, 334, 339, 342, 344, 349, 350,
            355, 360, 365, 370, 375, 379, 382, 387, 390, 393, 396, 400,
            405, 408, 412, 417, 420, 423, 427, 432, 438, 442, 446, 450,
            454, 458, 462, 466, 471, 475, 476, 480, 484, 485, 489, 490,
            495, 499, 504, 510, 516, 519, 525, 531, 540, 548, 556, 560,
            566, 576, 585, 592, 600, 609, 616, 623, 630, 639, 647, 654,
            660, 666, 675, 682, 687, 690, 700, 710, 720]
        ix = np.array(half+[1440-j for j in half[-2:0:-1]])
    elif n == 208:
        more = [
            458, 217, 426, 342, 686, 279, 608, 416,
            387, 303, 634, 324, 377, 195, 548, 446,
            622, 591, 259, 404, 507, 99, 587, 561,
            671, 343, 688, 631, 518, 439, 331, 202,
            552, 619, 301, 453, 647, 314, 396, 382]
        ix = np.array(sorted(list(ix)+more+[1440-j for j in more]))
    rays = np.array([(360, i - 360) if i < 720 else (1080 - i, 360) for i in ix], float)

    def locate(x, y):
        if x + y < 0 or (x + y == 0 and x < 0):
            x, y = (-x, -y)
        h = 360 * (1 + y / x if x > y else 3 - x / y)
        i = (np.searchsorted(ix, h, side='right') - 1) % n
        v = rays[i]
        w = rays[i + 1] if i + 1 < n else -rays[0]
        a, b = np.linalg.solve(np.array([v, w]).T, [x, y])
        assert min(a, b) > -1e-10
        return [(j, u) for j, u in [(i, a), ((i + 1) % n, b)] if u > 1e-10]
    R = [np.zeros((n, n)) for _ in range(2)]
    for i, (x, y) in enumerate(rays):
        for d, w in enumerate([locate(x, x - 2 * y), locate(-2 * x + y, y)]):
            for j, z in w:
                R[d][i, j] = z
    v = np.ones(n)
    for _ in range(100):
        w = (R[0] + R[1]) @ v
        lam = w[0]
        v = w / lam
    for i in range(2):
        R[i] *= v[None, :] / (v[:, None] * lam)
    print(n, lam, lam ** 2 * (1 + 17 ** 0.5) / 2, flush=True)
    T = []
    for u in range(-1, 2):
        rr = []
        cc = []
        vv = []
        pq = n * (n + 1) // 2
        for carry in range(-1, 2):
            for i in range(n):
                for j in range(i + 1):
                    at = (carry + 1) * pq + i * (i + 1) // 2 + j
                    for a in [0, 1]:
                        b = (carry + u + 1 - a) % 2
                        c = (carry + u + 1 - a - b) // 2
                        for l in np.nonzero(R[a][i])[0]:
                            for r in np.nonzero(R[b][j])[0]:
                                rr.append(at)
                                cc.append((c + 1) * pq + max(l, r) * (max(l, r) + 1) // 2 + min(l, r))
                                vv.append(2 * R[a][i, l] * R[b][j, r])
        T.append(sp.csr_matrix((vv, (rr, cc)), shape=(3 * pq, 3 * pq)))
    return (T, lam, v, ix)


V = np.array([[[1, 2, 1], [0, -2, -2], [0, 0, 4]], [[4, 0, 0], [-2, -2, 0], [1, 2, 1]]]) / (1 + 17 ** 0.5)


def apply(G, mats):
    a = G
    for B in mats:
        a = (B @ a.reshape(a.shape[0], -1)).reshape((len(B), a.shape[1], a.shape[2])).transpose(1, 2, 0)
    return a


def cycle(G):
    return G + G.transpose(1, 2, 0) + G.transpose(2, 0, 1)


def tri(G, B):
    t = np.array([[np.kron(m, v) for m in B] for v in V])
    return sum((apply(G, [t[x, 1]] * 3) for x in range(2))) + cycle(sum((apply(G, [t[x, x * 2], t[1 - x, 2 - 2 * x], t[1 - x, 1]]) for x in range(2))))


def tucker(n, r, retuned=False):
    """Project the eight-branch power iteration into an adaptive basis."""
    ops, lam, vv, ix = build(n, retuned)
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
    G = np.einsum('i,j,k->ijk', z, z, z)
    for i in range(60):
        M = np.stack([t @ F for t in ops])
        d = F.shape[1]
        if i % 2 == 0 or i > 48:
            B = F.T * mu @ M
            L = M.transpose(1, 0, 2).reshape(len(v), -1)
            Q, R = np.linalg.qr(L * v[:, None], mode='reduced')
            U = R.reshape(-1, 3, d).transpose(1, 0, 2)
            Z = np.zeros((3 * len(Q.T), 3 * d, 3 * d))
            for x in product(range(2), repeat=3):
                Z += apply(G, [np.kron((B if j else U)[x[j] - x[j - 1] + 1], V[x[j]]) for j in range(3)])
            # Keep the strongest directions of the first unfolding.
            A = Z.reshape(len(Q.T), -1)
            e, D = np.linalg.eigh(A @ A.T)
            k = min(r, (e > 1e-25 * e[-1]).sum())
            F = Q @ D[:, ::-1][:, :k] / v[:, None]
            if F[0, 0] < 0:
                F[:, 0] *= -1
        B = F.T * mu @ M
        H = tri(G, B)
        lam = H[0, 0, 0]
        G = H / lam
        if i % 10 == 0 or i == 59:
            print(i, lam, base * lam ** (1 / 3), d, flush=True)
    M = np.stack([t @ F for t in ops])
    return (F, M, G, mu, vv, ix, lam)


def ell(P, C, it=10):
    """Reweight the rows with large leverage to fit a common ellipsoid."""
    e, U = np.linalg.eigh(C)
    t = U * np.maximum(e, e[-1] * 1e-14) ** 0.5
    D = P @ t
    w = np.ones(len(P)) / len(P)
    for i in range(it):
        a = D.T @ (D * w[:, None])
        e, U = np.linalg.eigh(a)
        l = U * np.maximum(e, e[-1] * 1e-14) ** (-0.25)
        Z = D @ l
        d = (Z ** 2).sum(axis=1)
        w *= d ** 1.35
        w /= w.sum()
    return t @ l / d.max() ** 0.5


def balance(A, Q, T, it):
    """Balance the three axes of the cyclic residual together."""
    k = len(Q.T)
    L = np.eye(k)
    for j in range(it):
        a = apply(A, [np.kron(L, T)] * 3)
        a = a.reshape(k, -1)
        C = a @ a.T
        B = ell(Q @ np.linalg.inv(L), C, 25)
        e, U = np.linalg.eigh(B @ B.T)
        M = U * e ** 0.25 @ U.T
        L = np.linalg.solve(M, L)
        L *= np.linalg.norm(Q @ np.linalg.inv(L), axis=1).max()
    return L


def main():
    sizes = {'': 64, '--fine': 128, '--endpoint208': 208, '--retuned208': 208,
             '--isolation352': 352, '--isolation384': 384}
    flag = sys.argv[2] if len(sys.argv) > 2 else ''
    if len(sys.argv) not in (2, 3) or flag not in sizes:
        raise SystemExit("usage: fit_third_trace.py OUTPUT [" + "|".join(list(sizes)[1:]) + "]")
    n = sizes[flag]
    r = 32
    F, M, G, mu, vv, ix, lam = tucker(n, r, flag == '--retuned208')
    b = (17 ** 0.5 - 5) / 2
    T = np.array([[0.5, 1, 0.5], [0.5, 0, -0.5], [0.5, -1, 0.5]]) / np.array([1 + b, (1 - b * b) ** 0.5, 1 - b])[:, None]
    T[1] *= 2 ** 0.5
    L = np.column_stack([F, M.transpose(1, 0, 2).reshape(len(mu), -1)])
    Q, R = np.linalg.qr(L * np.sqrt(mu[:, None]))
    Q /= np.sqrt(mu[:, None])
    Q /= F[:, :1]
    # Augment the basis by all its images before subtracting the parent.
    Y = tri(G, R[:, r:].reshape(4 * r, 3, r).transpose(1, 0, 2))
    Y[:3 * r, :3 * r, :3 * r] -= lam * apply(G, [np.kron(R[:r, :r], np.eye(3))] * 3)
    Yfit = balance(Y, Q, T, 9)
    Zfit = Q @ np.linalg.inv(Yfit)
    Rfit = Yfit @ R
    # Separately balance the two nonleading modes of the parent.
    F0 = F / F[:, :1]
    h = apply(G, [np.kron(np.eye(r), T)] * 3)
    P = F0[:, 1:]
    L = np.eye(r - 1)
    for a in range(10):
        M = np.kron(L, np.eye(3))
        Z = apply(h[3:, 3:, :3], [M, M, np.eye(3)]).reshape(r - 1, -1)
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
