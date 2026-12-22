"""One-block chain systems: measure the exact last fall degree against the one-block lemma of the paper's
Appendix "Proof of the selector bound for every number of summands".

Lemma (One block): a chain system of depth k whose generator q has ORDINARY degree <= 2^d (1 <= d <= k) has
LFD <= d+1.  Part A measures this at k = 7 over F_257 on random generators of degree exactly 2^d and below,
with prescribed numbers of roots in mu_128 (so every case of the lemma occurs: no root, some roots, all roots).
Part B shows that the hypothesis cannot be weakened to the chain weight wt(qbar) <= d: random generators of
chain weight <= d and ordinary degree > 2^d exceed d+1.  Part C verifies the example of the paper's remark
(F_17, k = 4, q = 1 + X + X^4, chain weight 1, LFD 3).

Exact LFD: dim V_D (closure modulo the chains, csd.ic_fall_certificates.chain_degree_closure) is compared with
dim (I cap M_<=D), the ideal of functions on mu vanishing at the roots of q, computed by evaluation.
Deterministic (fixed seed).  Run from the repository root.
"""
import sys, os, random
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
import numpy as np
from itertools import combinations
from csd import ic_fall_certificates as F, elim


def mu(p, k):
    N = 1 << k
    for c in range(2, p):
        x = pow(c, (p - 1) // N, p)
        if pow(x, N // 2, p) != 1:
            return x, [pow(x, i, p) for i in range(N)]


def masks_le(r, D):
    return [sum(1 << j for j in ch) for d in range(min(r, D) + 1) for ch in combinations(range(r), d)]


def ideal_dim(roots, k, p, D):
    ms = masks_le(k, D)
    if not roots:
        return len(ms)
    M = np.array([[pow(z, mk, p) for mk in ms] for z in roots], dtype=np.int64)   # chain mask = exponent
    rank, _, _ = elim.fp_echelon(M, p)
    return len(ms) - rank


def lfd_one_block(q, k, p, H):
    """q: coefficient list (low to high).  Returns (lfd, roots in H, profile)."""
    N = 1 << k
    g = {}
    for e, c in enumerate(q):
        if c % p:
            g[e % N] = (g.get(e % N, 0) + c) % p
    g = {e: c for e, c in g.items() if c}
    roots = [h for h in H if sum(c * pow(h, e, p) for e, c in enumerate(q)) % p == 0]
    wg = max(bin(e).count('1') for e in g)
    prof = []
    for D in range(k + 2):
        dI = ideal_dim(roots, k, p, D)
        dV = F.chain_degree_closure([g], 1, k, p, D).quotient_rank if D >= wg else 0
        prof.append((dV, dI))
    assert prof[-1][0] == prof[-1][1], prof
    lfd = k + 1
    while lfd > 0 and prof[lfd - 1][0] == prof[lfd - 1][1]:
        lfd -= 1
    return lfd, len(roots), wg, prof


def poly_mul(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % p
    return out


def random_q(rng, p, H, deg, nroots):
    """random polynomial of exact degree deg with exactly nroots roots in H."""
    q = [1]
    for b in rng.sample(H, nroots):
        q = poly_mul(q, [(-b) % p, 1], p)
    while True:
        cof = [rng.randrange(p) for _ in range(deg - nroots)] + [rng.randrange(1, p)]
        if all(sum(c * pow(h, e, p) for e, c in enumerate(cof)) % p for h in H):
            break
    return poly_mul(q, cof, p)


if __name__ == '__main__':
    rng = random.Random(2026)
    p, k = 257, 7
    g0, H = mu(p, k)
    N = 1 << k
    print(f'Part A: one-block lemma, p={p}, k={k}, N={N}.  LFD <= d+1 for ordinary degree <= 2^d.')
    print(f'{"d":>2} {"deg q":>5} {"roots":>5} {"wt q":>4} {"LFD":>3} {"d+1":>3} ok')
    nA = viol = tight = exact = 0
    for d in range(1, 7):
        degs = sorted({1 << d, (1 << d) - 1, max(1, (1 << (d - 1)) + 1), rng.randrange(1, (1 << d) + 1)})
        for deg in degs:
            for nroots in sorted({0, 1, min(deg, 2), deg // 2, deg}):
                q = random_q(rng, p, H, deg, nroots)
                L, nr, wq, prof = lfd_one_block(q, k, p, H)
                ok = L <= d + 1
                nA += 1; viol += (not ok)
                if deg == 1 << d:
                    exact += 1; tight += (L == d + 1)
                print(f'{d:>2} {deg:>5} {nr:>5} {wq:>4} {L:>3} {d+1:>3} {"OK" if ok else "FAIL"}')
    print(f'Part A: {nA} generators, {viol} violations of LFD <= d+1; at degree exactly 2^d: {tight} of {exact} attain d+1.')

    print()
    print(f'Part B: chain weight alone does not bound the LFD.  Generators of chain weight <= d with ordinary degree > 2^d.')
    print(f'{"d":>2} {"deg q":>5} {"roots":>5} {"wt q":>4} {"LFD":>3} {"d+1":>3} {"excess":>6}')
    nB = violB = 0; maxexc = 0
    for d in range(1, 5):
        for trial in range(12):
            while True:
                nterms = rng.randrange(2, 9)
                exps = set()
                while len(exps) < nterms:
                    e = sum(1 << j for j in rng.sample(range(k), rng.randrange(0, d + 1)))
                    exps.add(e)
                if max(exps) > (1 << d):
                    break
            q = [0] * (max(exps) + 1)
            for e in exps:
                q[e] = rng.randrange(1, p)
            L, nr, wq, prof = lfd_one_block(q, k, p, H)
            exc = L - (d + 1)
            nB += 1; violB += (exc > 0); maxexc = max(maxexc, exc)
            print(f'{d:>2} {len(q)-1:>5} {nr:>5} {wq:>4} {L:>3} {d+1:>3} {exc:>6}')
    print(f'Part B: {nB} generators of chain weight <= d, {violB} exceed d+1, largest excess {maxexc}.')

    print()
    p2, k2 = 17, 4
    g02, H2 = mu(p2, k2)
    L, nr, wq, prof = lfd_one_block([1, 1, 0, 0, 1], k2, p2, H2)
    print(f'Part C: F_17, k=4, q = 1 + X + X^4 (chain weight {wq}, ordinary degree 4 = 2^2): roots in mu_16: {nr}, LFD {L}.')
    print('        (dim V_D, dim I_D) for D = 0..5:', prof[:6])
    assert L == 3 and nr == 1
