"""Execute the written proof of the m-summand selector bound (paper, Appendix "Proof of the selector
bound for every number of summands") with an enforced degree budget.

Group-algebra model A = K[(Z/N)^m], N = 2^k, index of a monomial = sum_i e_i << (i*k) (block i = bits
i*k..i*k+k-1), weight = total binary digit sum.  A row of A can only be created by

  (1) the generator at budget D >= wt(g),
  (2) a linear combination of rows at one budget,
  (3) the product of a row of weight <= D-1 with one chain variable u_{i,j}.

Every creation asserts its budget (class Row, class FibreRow).  Rows supported on one fibre are
b (x) E_alpha with b in the block-m algebra B; their weight is wt(b) + wt(E_alpha), because the
support of an outer product is the product of the supports and the weight adds over blocks.  The
script checks wt(E_alpha) = (m-1)k directly for every alpha and keeps fibre rows in B.

Per instance, for d = m-1 and D = (m-1)k + d + 1, the script

  S1  builds E_alpha g for EVERY alpha in mu^(m-1) one chain variable at a time (Lemma "Iterated
      selection"), asserting the budget at every step, and compares the result with
      qbar_alpha (x) E_alpha, where q_alpha is read off the values of S_{m+1} on the fibre;
  S2  checks that q_alpha is nonzero of degree <= 2^d (Lemma "Fibre polynomials");
  S3  runs the one-block recursion of Lemma "One block" in every fibre: every row w_j(h) E_alpha is
      built by the two identities of the proof and compared with its defining value; the level-k rows
      are solved for the multiples of z_alpha = gcd(q_alpha, X^N - 1); the corrections (a), (b) are
      built and compared with their defining values;
  S4  verifies that the projector pi = (+)_alpha (reduction mod z_alpha) agrees with the identity on the
      zero set of g and that the roots of the z_alpha are exactly the zeros of g on the grid;
  S5  builds the corrections (C1), (C2) and then, for every monomial w of A (or a sample, see --cap),
      the row w - pi(w) of the induction at budget max(D, wt w), compares it with w - pi(w) computed
      from pi, and records the largest weight of a row that was multiplied by a variable.

Any budget violation raises.  Run from the repository root:  python3 experiments/selector-msummands/execute_proof.py
"""
import sys, os, time, argparse, random
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
import numpy as np
from csd import ic_dreg as I, ic_bounds_msum as S, elim


class Budget(Exception):
    pass


def popcount_array(a):
    a = np.asarray(a, dtype=np.int64)
    out = np.zeros_like(a)
    while np.any(a):
        out += a & 1
        a = a >> 1
    return out


class Alg:
    def __init__(self, m, k, p):
        self.m, self.k, self.p, self.N = m, k, p, 1 << k
        self.size = self.N ** m
        idx = np.arange(self.size, dtype=np.int64)
        self.idx = idx
        self.blocks = [(idx >> (i * k)) & (self.N - 1) for i in range(m)]
        self.wt = sum(popcount_array(b) for b in self.blocks)
        self.perm = {}
        for i in range(m):
            for j in range(k):
                e = (self.blocks[i] + (1 << j)) & (self.N - 1)
                self.perm[(i, j)] = idx - (self.blocks[i] << (i * k)) + (e << (i * k))

    def weight(self, v):
        nz = np.flatnonzero(v)
        return int(self.wt[nz].max()) if nz.size else -1


class Row:
    """A row of A at budget D."""
    def __init__(self, alg, vec, D, how):
        self.alg, self.D, self.how = alg, D, how
        self.vec = np.asarray(vec, dtype=np.int64) % alg.p
        self.w = alg.weight(self.vec)
        if self.w > D:
            raise Budget(f'{how}: weight {self.w} > budget {D}')


def lin(rows, coefs, how='lin'):
    alg, D = rows[0].alg, rows[0].D
    v = np.zeros(alg.size, dtype=np.int64)
    for r, c in zip(rows, coefs):
        assert r.D == D, 'linear combination across budgets'
        if c % alg.p:
            v = (v + (c % alg.p) * r.vec) % alg.p
    return Row(alg, v, D, how)


def shift(row, i, j, how=None):
    alg = row.alg
    if row.w > row.D - 1:
        raise Budget(f'u_{i},{j} times a row of weight {row.w} at budget {row.D} ({row.how})')
    v = np.empty(alg.size, dtype=np.int64)
    v[alg.perm[(i, j)]] = row.vec
    return Row(alg, v, row.D, how or f'u_{i},{j} * ({row.how})')


STATS = {'max_shifted_weight': -1, 'shifts': 0, 'lins': 0}


def shift_tracked(row, i, j, how=None):
    STATS['max_shifted_weight'] = max(STATS['max_shifted_weight'], row.w)
    STATS['shifts'] += 1
    return shift(row, i, j, how)


# ---------------------------------------------------------------- block-m algebra B
def poly_rem(a, q, p):
    """remainder of a mod monic q over F_p; polys as coefficient lists, low to high."""
    a = [c % p for c in a]
    dq = len(q) - 1
    while len(a) - 1 >= dq and any(a):
        if a[-1] == 0:
            a.pop(); continue
        c, sh = a[-1], len(a) - 1 - dq
        for i, qc in enumerate(q):
            a[sh + i] = (a[sh + i] - c * qc) % p
        a.pop()
    while a and a[-1] == 0:
        a.pop()
    return a


def poly_mul(a, b, p):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % p
    return out


def poly_gcd(a, b, p):
    a = [c % p for c in a]; b = [c % p for c in b]
    while b and any(b):
        while b and b[-1] == 0:
            b.pop()
        if not b:
            break
        inv = pow(b[-1], -1, p)
        a, b = b, poly_rem(a, [c * inv % p for c in b], p)
    while a and a[-1] == 0:
        a.pop()
    inv = pow(a[-1], -1, p)
    return [c * inv % p for c in a]


def to_B(poly, N, p):
    v = np.zeros(N, dtype=np.int64)
    for e, c in enumerate(poly):
        v[e % N] = (v[e % N] + c) % p
    return v


class FibreRow:
    """b (x) E_alpha at budget D, kept as b in B; weight = wt(b) + wE where wE = wt(E_alpha) was measured."""
    def __init__(self, fib, b, D, how):
        self.fib, self.D, self.how = fib, D, how
        self.b = np.asarray(b, dtype=np.int64) % fib.p
        nz = np.flatnonzero(self.b)
        self.w = (int(fib.popN[nz].max()) + fib.wE) if nz.size else -1
        if self.w > D:
            raise Budget(f'{how}: weight {self.w} > budget {D}')

    def shift_m(self, j, how=None):
        """multiply by u_{m,j}: acts on b alone."""
        if self.w > self.D - 1:
            raise Budget(f'u_m,{j} times fibre row of weight {self.w} at budget {self.D} ({self.how})')
        STATS['max_shifted_weight'] = max(STATS['max_shifted_weight'], self.w)
        STATS['shifts'] += 1
        v = np.empty_like(self.b)
        v[self.fib.permB[j]] = self.b
        return FibreRow(self.fib, v, self.D, how or f'u_m,{j} * ({self.how})')


def flin(rows, coefs, how='lin'):
    fib, D = rows[0].fib, rows[0].D
    v = np.zeros(fib.N, dtype=np.int64)
    for r, c in zip(rows, coefs):
        assert r.D == D
        if c % fib.p:
            v = (v + (c % fib.p) * r.b) % fib.p
    STATS['lins'] += 1
    return FibreRow(fib, v, D, how)


class Fibre:
    def __init__(self, alg, wE):
        self.p, self.N, self.k, self.wE = alg.p, alg.N, alg.k, wE
        self.popN = popcount_array(np.arange(self.N))
        self.permB = [((np.arange(self.N) + (1 << j)) & (self.N - 1)) for j in range(self.k)]


class Span:
    """Row space of M (n x N over F_p) with coefficient tracking: coeffs(t) gives c with c @ M == t, or None."""
    def __init__(self, M, p):
        self.p, self.n, self.N = p, M.shape[0], M.shape[1]
        aug = np.concatenate([M, np.eye(self.n, dtype=np.int64)], axis=1)
        ech = []
        elim.fp_echelon(aug, p, out=ech)
        self.E = ech[0]
        self.rank = int(sum(1 for row in self.E if np.any(row[:self.N])))   # rank of M itself

    def coeffs(self, t):
        p, N = self.p, self.N
        coef = np.zeros(self.n, dtype=np.int64)
        resid = np.asarray(t, dtype=np.int64) % p
        for row in self.E:
            r = row[:N]
            nz = np.flatnonzero(r)
            if not nz.size:
                continue
            c = resid[nz[0]]
            if c:
                resid = (resid - c * r) % p
                coef = (coef + c * row[N:]) % p
        return coef if not np.any(resid) else None


def fdot(W, c, axis, p):
    """tensordot of an N x N residue matrix with axis `axis` of c, exact in float64 (p < 2^11, N <= 2^8), reduced mod p."""
    out = np.tensordot(W.astype(np.float64), c.astype(np.float64), axes=([1], [axis]))
    out = np.mod(np.rint(out), p).astype(np.int64)
    return np.moveaxis(out, 0, axis)


# ---------------------------------------------------------------- instance
def build_instance(m, k, p, seed, planted, t_in_H=False, coset=None):
    inst = S.make_prime_instance(p, m, k, seed, planted)
    E = I.PrimeCurve(p, inst['a'], inst['b'])
    g0, H = S.subgroup(p, k)
    N = 1 << k
    t = inst['t']
    rng = random.Random(seed * 1009 + m * 17 + k)
    if t_in_H:
        t = rng.choice(H)
    cs = coset or [1] * m
    Sm = S.Summation(S.prime_curve_ops(p, E.a, E.b), fast=True)
    grid = np.zeros((N,) * m, dtype=np.int64)
    flat = grid.reshape(-1)
    from itertools import product
    for idx, es in enumerate(product(range(N), repeat=m)):
        flat[idx] = Sm.value([cs[i] * H[e] % p for i, e in enumerate(es)] + [t % p], None)
    coef = S.inverse_dft(grid, p, g0, k)
    g = S.coef_to_masks(coef, k)
    label = ('planted' if planted else 'random') + (', t in mu' if t_in_H else '') + (', coset base' if coset else '')
    return dict(p=p, m=m, k=k, a=E.a, b=E.b, t=t, g=g, grid=grid, g0=g0, H=H, label=label, cs=cs)


def run(inst, cap=None, verbose=True):
    p, m, k, g, grid, g0, H = (inst[x] for x in ('p', 'm', 'k', 'g', 'grid', 'g0', 'H'))
    N = 1 << k
    assert k >= m, 'the selector route needs k >= m (otherwise the bound is the chain bound mk+1)'
    d = m - 1
    D = (m - 1) * k + d + 1
    alg = Alg(m, k, p)
    gv = np.zeros(alg.size, dtype=np.int64)
    for mk_, c in g.items():
        gv[mk_] = c % p
    wg = alg.weight(gv)
    blockw = [int(popcount_array(alg.blocks[i][np.flatnonzero(gv)]).max()) for i in range(m)]
    assert max(blockw) <= d, (blockw, d)
    STATS.update(max_shifted_weight=-1, shifts=0, lins=0)
    t0 = time.time()
    grow = Row(alg, gv, D, 'generator')
    # grid axis i = block i (prime_grid convention); fibre over alpha index tuple: values over x_m
    NA = N ** (m - 1)
    lowmask = NA - 1
    low = alg.idx & lowmask
    hi = alg.idx >> ((m - 1) * k)
    invN = pow(N, -(m - 1), p)
    xN1 = [p - 1] + [0] * (N - 1) + [1]
    fibre_rows = {}   # alpha index -> dict with 'W' (level rows), 'z', 'r', 'remz', 'corr' (FibreRows (b) ), 'one'
    max_deg_q, max_r, n_zero_fibres = 0, 0, 0
    # S1 + S2 + S3 for every alpha
    for aidx in range(NA):
        es = [(aidx >> (i * k)) & (N - 1) for i in range(m - 1)]
        alpha = [H[e] for e in es]
        # --- S1: iterated selection with the budget enforced
        row = grow
        path = [row.w]
        for i in range(m - 1):
            inv2 = pow(2, -1, p)
            for j in range(k):
                c = pow(alpha[i], -(1 << j), p)
                row = lin([row, shift_tracked(row, i, j)], [inv2, c * inv2 % p], how=f'select block {i} var {j}')
            path.append(row.w)
            assert row.w <= (i + 1) * k + (m - 1 - i) * d, (row.w, i, path)
        # E_alpha as an A-vector (independent): prod_i alpha_i^{-e_i} / N^{m-1}
        Ecoef = np.full(NA, invN, dtype=np.int64)
        lowidx = np.arange(NA, dtype=np.int64)
        for i in range(m - 1):
            tab = np.array([pow(alpha[i], -e, p) for e in range(N)], dtype=np.int64)
            Ecoef = Ecoef * tab[(lowidx >> (i * k)) & (N - 1)] % p
        Evec = np.zeros(alg.size, dtype=np.int64)
        Evec[:NA] = Ecoef            # block-m exponent 0 <=> index < NA
        wE = alg.weight(Evec)
        assert wE == (m - 1) * k, wE
        # u_{i,j} E_alpha = alpha_i^{2^j} E_alpha for i < m (Lemma Selectors (ii)), checked in A
        for i in range(m - 1):
            for j in range(k):
                sh = np.empty(alg.size, dtype=np.int64); sh[alg.perm[(i, j)]] = Evec
                assert np.array_equal(sh, Evec * pow(alpha[i], 1 << j, p) % p)
        # fibre polynomial from the grid values: q_alpha(X) = S_{m+1}(alpha, X, t)
        sl = tuple(es) if m > 1 else ()
        fibvals = grid[sl] % p if m > 1 else grid % p        # values at X = H[e]
        qbar = [0] * N
        for a_ in range(N):
            qbar[a_] = sum(int(fibvals[e]) * pow(g0, (-a_ * e) % N, p) for e in range(N)) * pow(N, -1, p) % p
        while qbar and qbar[-1] == 0:
            qbar.pop()
        assert qbar, f'fibre polynomial identically zero at alpha index {aidx}'
        deg = len(qbar) - 1
        assert deg <= (1 << d), (deg, d)            # S2 (deg < N so qbar is q_alpha itself)
        max_deg_q = max(max_deg_q, deg)
        target = np.zeros(alg.size, dtype=np.int64)
        qB = to_B(qbar, N, p)
        target = Ecoef[low] * qB[hi] % p
        assert np.array_equal(row.vec, target), 'E_alpha g != qbar_alpha E_alpha'
        assert row.w <= D - 1
        # --- S3: one-block recursion in the fibre
        fib = Fibre(alg, wE)
        qrow = FibreRow(fib, qB, D, 'E_alpha g')
        assert qrow.w == row.w
        lcinv = pow(qbar[-1], -1, p)
        qm = [c * lcinv % p for c in qbar]
        delta = deg
        z = poly_gcd(qm, xN1, p) if delta >= 1 else [1]
        r = len(z) - 1
        max_r = max(max_r, r)
        remz = np.zeros((N, N), dtype=np.int64)            # remz[e] = [X^e]_z as a B-vector (r = 0: zero)
        if r >= 1:
            for e in range(N):
                remz[e] = to_B(poly_rem([0] * e + [1], z, p), N, p)
        info = dict(r=r, z=z, remz=remz, deg=delta)
        if delta == 0:
            # q is a nonzero constant: 1 = q/lc in U
            info['one'] = flin([qrow], [lcinv], how='1 = q/lc')
            assert np.array_equal(info['one'].b, to_B([1], N, p))
            info['corr'] = {}
            n_zero_fibres += 1
            fibre_rows[aidx] = info
            continue

        def remq(e):
            return poly_rem([0] * e + [1], qm, p)
        W = {}
        for i in range(delta):
            W[(0, i)] = flin([qrow], [lcinv if i + 1 == delta else 0], how=f'w_0(X^{i})')
            expect = (to_B([0] * (i + 1) + [1], N, p) - to_B(remq(i + 1), N, p)) % p
            assert np.array_equal(W[(0, i)].b, expect)
        istar = (1 << d) - 1
        for j in range(k):
            for i in range(delta):
                if i == istar:
                    continue
                rr = remq(i + (1 << j))
                terms, cs = [W[(j, i)].shift_m(j)], [1]
                for l, c in enumerate(rr):
                    if c:
                        terms.append(W[(j, l)]); cs.append(c)
                W[(j + 1, i)] = flin(terms, cs, how=f'w_{j+1}(X^{i})')
                expect = (to_B([0] * (i + (1 << (j + 1))) + [1], N, p) - to_B(remq(i + (1 << (j + 1))), N, p)) % p
                assert np.array_equal(W[(j + 1, i)].b, expect), (aidx, j, i)
            if istar < delta:
                a_ = istar - 1 + (1 << (j + 1))
                Xa = remq(a_ + 1); Xra = [0] + remq(a_)
                lam = [(x - y) % p for x, y in zip(Xa + [0] * (len(Xra) - len(Xa)), Xra + [0] * (len(Xa) - len(Xra)))]
                while lam and lam[-1] == 0:
                    lam.pop()
                if lam:
                    assert len(lam) - 1 == delta
                    c = lam[-1]
                    assert all((x - c * y) % p == 0 for x, y in zip(lam, qm))
                else:
                    c = 0
                W[(j + 1, istar)] = flin([W[(j + 1, istar - 1)].shift_m(0), qrow], [1, (-c * lcinv) % p],
                                         how=f'w_{j+1}(X^{istar}) (top exponent)')
                expect = (to_B([0] * (istar + (1 << (j + 1))) + [1], N, p) - to_B(remq(istar + (1 << (j + 1))), N, p)) % p
                assert np.array_equal(W[(j + 1, istar)].b, expect), (aidx, j, 'top')
        # level k: multiples of z of degree < delta
        Mk = np.array([W[(k, i)].b for i in range(delta)], dtype=np.int64)
        zmult_targets = [to_B(poly_mul(z, [0] * f + [1], p), N, p) for f in range(delta - r)]
        spk = Span(Mk, p)
        sols = [spk.coeffs(t) for t in zmult_targets]
        assert all(s is not None for s in sols), 'a multiple of z is not in the span of the level-k rows'
        assert spk.rank == delta - r, (spk.rank, delta, r)
        zrows = [flin([W[(k, i)] for i in range(delta)], list(s), how=f'z X^{f}') for f, s in enumerate(sols)]
        for f, zr in enumerate(zrows):
            assert np.array_equal(zr.b, zmult_targets[f])
        corr = {}
        if r == 0:
            info['one'] = zrows[0]
            assert np.array_equal(info['one'].b, to_B([1], N, p))
            n_zero_fibres += 1
        else:
            zb = np.array([zr.b for zr in zrows], dtype=np.int64).reshape(-1, N)
            spz = Span(zb, p) if zb.shape[0] else None
            for j in range(k):
                for i in range(r):
                    e = i + (1 << j)
                    diff = (to_B(remq(e), N, p) - remz[e]) % p       # multiple of z of degree < delta
                    if spz is not None:
                        s = spz.coeffs(diff)
                        assert s is not None
                        crow = flin([W[(j, i)]] + zrows, [1] + list(s), how=f'corr u_{j} X^{i}')
                    else:
                        assert not np.any(diff)
                        crow = W[(j, i)]
                    expect = (to_B([0] * e + [1], N, p) - remz[e]) % p
                    assert np.array_equal(crow.b, expect)
                    corr[(j, i)] = crow
        info['corr'] = corr
        fibre_rows[aidx] = info
    t1 = time.time()
    if verbose:
        print(f'   S1-S3 done for {NA} fibres in {t1 - t0:.1f}s: deg q_alpha <= {max_deg_q} (bound {1 << d}), '
              f'max roots {max_r}, fibres without roots {n_zero_fibres}, max shifted weight so far {STATS["max_shifted_weight"]}')
    # --- S4: pi agrees with the identity on Z; the roots of z_alpha are the zeros of g on the fibre
    flat = grid.reshape(-1) % p
    for aidx in range(NA):
        es = [(aidx >> (i * k)) & (N - 1) for i in range(m - 1)]
        sl = tuple(es)
        fibvals = grid[sl] % p
        zeros = {H[e] for e in range(N) if fibvals[e] == 0}
        z = fibre_rows[aidx]['z']
        roots = {h for h in H if sum(c * pow(h, e, p) for e, c in enumerate(z)) % p == 0}
        assert roots == zeros, (aidx, roots, zeros)
        remz = fibre_rows[aidx]['remz']
        for h in roots:
            vals_h = np.array([pow(h, e, p) for e in range(N)], dtype=np.int64)
            # pi_alpha(X^e)(h) = h^e for all e
            assert np.array_equal((remz @ vals_h) % p, vals_h)
    # --- S5: corrections (C1), (C2) and the monomial induction
    # fibre-data -> A-vector: A[low, hi] = sum_alpha Ecoef_alpha[low] * data[alpha][hi]
    # Ecoef_alpha[low] = N^-(m-1) prod_i alpha_i^{-low_i} = N^-(m-1) g0^{-sum_i es_i low_i}: an inverse DFT over the
    # alpha index in each block.  Build the N x N matrix once.
    Wm = np.array([[pow(g0, (-a * e) % N, p) for e in range(N)] for a in range(N)], dtype=np.int64)  # [low_i, es_i]

    def fibre_to_A(data):
        """data: array (L, NA, N) indexed [sample, alpha index, block-m exponent] -> (L, size) A-vectors."""
        L = data.shape[0]
        c = data.reshape((L,) + (N,) * (m - 1) + (N,))      # axes: sample, es_{m-2}, ..., es_0, hi
        # alpha index aidx = sum es_i << (i k): reshape in C order gives axis order es_{m-2} ... es_0
        for ax in range(1, m):
            c = fdot(Wm, c, ax, p)
        c = c * invN % p
        # c[sample, low_{m-2}, ..., low_0, hi]; A index = low + hi << ((m-1)k): C-order over (hi, low_{m-2}..low_0)
        c = np.moveaxis(c, -1, 1)                            # sample, hi, low_{m-2}, ..., low_0
        return c.reshape(L, alg.size)

    # (C1)
    c1data = np.zeros((1, NA, N), dtype=np.int64)
    for aidx, info in fibre_rows.items():
        if info['r'] == 0:
            c1data[0, aidx] = info['one'].b
    c1row = Row(alg, fibre_to_A(c1data)[0], D, '(C1) 1 - pi(1)')
    # independent: 1 - pi(1); pi(1) = sum_{r>0} E_alpha
    pi1 = np.zeros((1, NA, N), dtype=np.int64)
    for aidx, info in fibre_rows.items():
        if info['r'] > 0:
            pi1[0, aidx] = info['remz'][0]
    one = np.zeros(alg.size, dtype=np.int64); one[0] = 1
    assert np.array_equal(c1row.vec, (one - fibre_to_A(pi1)[0]) % p)
    # (C2) data: for each alpha, j, i<r: corr b-vectors; stacked as CB[j][alpha][i] (R = max r)
    R = max(1, max_r)
    CB = np.zeros((k, NA, R, N), dtype=np.int64)
    RZ = np.zeros((NA, N, R), dtype=np.int64)       # remz coefficients in the rho basis: RZ[alpha][e][i] = coeff of X^i
    for aidx, info in fibre_rows.items():
        r = info['r']
        for (j, i), crow in info['corr'].items():
            CB[j, aidx, i] = crow.b
        if r:
            RZ[aidx, :, :r] = info['remz'][:, :r]
    # monomial induction, level by level
    masks_by_wt = {}
    for mk_ in range(alg.size):
        masks_by_wt.setdefault(int(alg.wt[mk_]), []).append(mk_)
    rng = random.Random(12345)
    chosen = None
    if cap is not None:
        chosen = set()
        for r_, ms in masks_by_wt.items():
            samp = ms if len(ms) <= cap else rng.sample(ms, cap)
            for mk_ in samp:
                x = mk_
                while True:          # close under "remove the lowest set digit"
                    chosen.add(x)
                    if x == 0:
                        break
                    x &= x - 1
    assert p < 65536
    prev = {0: c1row.vec.astype(np.uint16)}       # residues < p < 2^16; the dict of one level is the memory peak
    n_checked = 1
    maxw_total = m * k
    pow_table = np.array([[pow(g0, (a * e) % N, p) for e in range(N)] for a in range(N)], dtype=np.int64)
    REM = np.zeros((NA, N, N), dtype=np.int64)          # REM[alpha][e] = pi_alpha(X^e) as a B-vector
    for aidx, info in fibre_rows.items():
        REM[aidx] = info['remz']
    aidx_all = np.arange(NA, dtype=np.int64)
    es_alpha = np.stack([(aidx_all >> (i * k)) & (N - 1) for i in range(m - 1)], axis=1)  # (NA, m-1)
    for r_ in range(1, maxw_total + 1):
        ms = [x for x in masks_by_wt.get(r_, []) if chosen is None or x in chosen]
        if not ms:
            prev = {}
            continue
        Dr = max(D, r_)
        cur = {}
        CH = 512 if alg.size <= 32768 else 128
        for s0 in range(0, len(ms), CH):
            chunk = ms[s0:s0 + CH]
            L = len(chunk)
            # data for pi(w') and the correction, w = v w', v = lowest set digit of w
            es_w = np.array([[(x >> (i * k)) & (N - 1) for i in range(m)] for x in chunk], dtype=np.int64)  # (L, m)
            vbit = np.array([x & -x for x in chunk], dtype=np.int64)
            wprime = np.array([x & (x - 1) for x in chunk], dtype=np.int64)
            vpos = np.array([int(b).bit_length() - 1 for b in vbit])
            vblock, vj = vpos // k, vpos % k
            es_wp = np.array([[(x >> (i * k)) & (N - 1) for i in range(m)] for x in wprime], dtype=np.int64)
            # scalar of w' on fibre alpha: prod_{i<m} alpha_i^{e_i} = g0^{sum es_i(alpha) e_i}
            def scalars(es_rows):
                sc = np.ones((L, NA), dtype=np.int64)
                for i in range(m - 1):
                    sc = sc * pow_table[es_alpha[:, i][None, :], es_rows[:, i][:, None]] % p
                return sc
            sc_wp = scalars(es_wp)                                            # (L, NA)
            sc_w = scalars(es_w)
            # pi(w) data: sc_w[l, a] * remz[a][e_m(w)]
            pi_w = (sc_w[:, :, None] * REM[:, es_w[:, m - 1], :].transpose(1, 0, 2)) % p      # (L, NA, N)
            # correction: for v in block < m the correction is zero; for v = u_{m,j}:
            # pi(w') fibre coefficients in the rho basis: c[l, a, i] = sc_wp[l,a] * RZ[a, e_m(w'), i]
            corr = np.zeros((L, NA, N), dtype=np.int64)
            sel = np.flatnonzero(vblock == m - 1)
            if sel.size:
                cco = (sc_wp[sel][:, :, None] * RZ[:, es_wp[sel, m - 1], :].transpose(1, 0, 2)) % p   # (Ls, NA, R)
                for jj in np.unique(vj[sel]):
                    ss = np.flatnonzero(vj[sel] == jj)
                    # sum_i cco[l, a, i] * CB[jj, a, i, :]
                    corr[sel[ss]] = np.einsum('lai,ain->lan', cco[ss], CB[jj]) % p
            corrA = fibre_to_A(corr)
            piA = fibre_to_A(pi_w)
            for l, x in enumerate(chunk):
                wp = int(wprime[l])
                prow = Row(alg, prev[wp].astype(np.int64), Dr, f'w\' - pi(w\') for {wp:#x} lifted to budget {Dr}')
                # budget: a row of V_{max(D, r-1)} is in V_{max(D, r)}; its weight must be <= Dr - 1 to be shifted
                srow = shift_tracked(prow, int(vblock[l]), int(vj[l]))
                crow = Row(alg, corrA[l], D, '(C2) combination')
                total = lin([srow, Row(alg, crow.vec, Dr, 'lift (C2) to budget')], [1, 1], how=f'w - pi(w) for {x:#x}')
                expect = np.zeros(alg.size, dtype=np.int64); expect[x] = 1
                expect = (expect - piA[l]) % p
                assert np.array_equal(total.vec, expect), f'induction row differs at monomial {x:#x} (weight {r_})'
                cur[x] = total.vec.astype(np.uint16)
                n_checked += 1
        prev = cur
    t2 = time.time()
    res = dict(m=m, k=k, p=p, label=inst['label'], deg_g=wg, block_weights=blockw, D=D, fibres=NA,
               max_deg_q=max_deg_q, max_roots=max_r, zero_fibres=n_zero_fibres,
               monomials_checked=n_checked, monomials_total=alg.size, full=(chosen is None),
               max_shifted_weight=STATS['max_shifted_weight'], shifts=STATS['shifts'], seconds=round(t2 - t0, 1))
    return res


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--quick', action='store_true', help='small instances only')
    ap.add_argument('--cap', type=int, default=None, help='monomials per weight level for the largest instances')
    args = ap.parse_args()
    insts = [
        (2, 2, 97, 1, True, False, None), (2, 3, 193, 2, False, False, None), (2, 4, 257, 3, True, True, None),
        (2, 5, 257, 4, False, False, None), (2, 6, 193, 5, True, False, None), (2, 7, 257, 6, False, True, None),
        (2, 5, 257, 7, False, False, [3, 5]),
        (3, 3, 97, 1, True, False, None), (3, 3, 193, 2, False, True, None), (3, 4, 257, 3, True, False, None),
        (3, 4, 193, 4, False, False, [2, 7, 11]), (3, 5, 257, 5, True, False, None), (3, 5, 97, 6, False, True, None),
    ]
    big = [(4, 4, 257, 1, True, False, None), (4, 4, 193, 2, False, False, None)]
    if not args.quick:
        insts += big
    print('Executing the proof of the selector bound for every number of summands (budget-enforced rows).')
    print(f'{"m":>2} {"k":>2} {"p":>4} {"instance":<28} {"deg g":>5} {"blk":>7} {"D":>3} {"fibres":>6} '
          f'{"deg q":>5} {"roots":>5} {"r=0":>5} {"monomials":>14} {"maxshift":>8} {"shifts":>7} {"s":>7}')
    allok = True
    for (m, k, p, seed, planted, tH, coset) in insts:
        inst = build_instance(m, k, p, seed, planted, tH, coset)
        cap = args.cap if (m, k) in [(b[0], b[1]) for b in big] else None
        try:
            r = run(inst, cap=cap, verbose=False)
        except (Budget, AssertionError) as e:
            allok = False
            print(f'{m:>2} {k:>2} {p:>4} {inst["label"]:<28} FAILED: {e}')
            continue
        mon = f'{r["monomials_checked"]}/{r["monomials_total"]}' + ('' if r['full'] else ' (sample)')
        print(f'{m:>2} {k:>2} {p:>4} {r["label"]:<28} {r["deg_g"]:>5} {str(r["block_weights"]):>7} {r["D"]:>3} {r["fibres"]:>6} '
              f'{r["max_deg_q"]:>5} {r["max_roots"]:>5} {r["zero_fibres"]:>5} {mon:>14} {r["max_shifted_weight"]:>8} '
              f'{r["shifts"]:>7} {r["seconds"]:>7}')
        sys.stdout.flush()
    print('ALL PASS' if allok else 'FAILURES ABOVE')
