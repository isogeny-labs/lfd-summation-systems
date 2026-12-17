"""Integer certificates for h=2 dyadic carry bridges at depth five."""

from itertools import product
from math import isqrt

N = 32
S = 1 << 40


def word_matrices():
    rows = [(1, 0, 0, 1)]
    while len(rows) < N:
        children = []
        for a, b, c, d in rows:
            children.append((a+b, -2*b, c+d, -2*d))
            children.append((-2*a, a+b, -2*c, c+d))
        rows = children
    return rows


def tensor(x, y):
    return tuple(a*b for a in x for b in y)


def norm2(x):
    return sum(a*a for a in x)


def gram_bound(rows, weights, bound, lower=True):
    # Lower triangle of sum_i weights[i] * rows[i] rows[i]^T.
    size = len(rows[0])
    G = [[0]*(i+1) for i in range(size)]
    for x, weight in zip(rows, weights):
        for i, a in enumerate(x):
            ga = G[i]
            for j in range(i+1):
                ga[j] += weight*a*x[j]
    for i in range(size):
        G[i][i] -= bound
        if not lower:
            G[i] = [-v for v in G[i]]
    # Fraction-free symmetric elimination. Each successive pivot is a
    # leading principal minor of the signed difference matrix.
    prev = 1
    for k in range(size):
        pivot = G[k][k]
        if pivot <= 0:
            raise ArithmeticError(("nonpositive minor", k, bound))
        for i in range(k+1, size):
            Gi = G[i]
            for j in range(k+1, i+1):
                v, rem = divmod(pivot*Gi[j] - Gi[k]*G[j][k], prev)
                if rem:
                    raise ArithmeticError("inexact Bareiss step")
                Gi[j] = v
        prev = pivot


def check(d, e, bit, A):
    # (I,J,K) are the three five-bit words read in digit order.
    triples = []
    for j in range(N):
        for k in range(bit, N, 2):
            i = e + j + k - N*d
            if 0 <= i < N:
                triples.append((A[i], A[j], A[k]))
    rows = [tensor(tensor(x, y), z) for x, y, z in triples]
    gram_bound(rows, [1]*len(rows), 45_700)
    # Unit-normalized tensor Gram has minimum eigenvalue above 1/50.
    gram_bound(rows, [50*(S//norm2(t)) for t in rows], S)
    # The weight is exactly floor(S / (||x||_F ||y||_F)).
    w = [isqrt(S*S//(norm2(x)*norm2(y))) for x, y, z in triples]
    gram_bound(rows, w, 330*S)
    for j in (0, 1):
        pairs = [tensor(t[j], t[2]) for t in triples]
        gram_bound(pairs, [1]*len(rows), 8_200_000, lower=False)
    return len(rows)


if __name__ == "__main__":
    A = word_matrices()
    cases = [check(d,e,b,A) for d,e,b in product(range(2), repeat=3)]
    if sum(cases) != 2*N*N or 330*24_999 <= 8_200_000:
        raise ArithmeticError("total or probability bound")
    print("bridge sizes", cases)
    print("24 positive lower bounds, 16 upper bounds, each bit > 1/25000")
