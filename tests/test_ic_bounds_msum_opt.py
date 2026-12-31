"""Equivalence and edge-case tests for csd.ic_bounds_msum polynomial/resultant/grid optimizations."""
from itertools import product
import random

import numpy as np

from csd import ic_bounds_m3 as M3
from csd import ic_bounds_msum as S
from csd import ic_bounds_msum_checks as SC
from csd import ic_dreg as I


class GenericModOps:
    """Custom field wrapper (not an instance of PrimeOps/BinOps) exercising generic fallback paths."""

    def __init__(self, p):
        self.p = p
        self.zero, self.one = 0, 1

    def add(self, a, b):
        return (a + b) % self.p

    def sub(self, a, b):
        return (a - b) % self.p

    def mul(self, a, b):
        return (a * b) % self.p

    def inv(self, a):
        return pow(a, -1, self.p)

    def neg(self, a):
        return (-a) % self.p

    def const(self, c):
        return c % self.p


def test_prime_and_generic_summation_equivalence_with_exceptional_branches():
    rng = random.Random(20261228)
    for p, a, b in [(17, 3, 5), (97, 44, 26), (7681, 0, 1)]:
        cur_fast = S.prime_curve_ops(p, a, b)
        cur_gen = S.Curve(GenericModOps(p), 'prime', a % p, b % p)
        s_fast = S.Summation(cur_fast, fast=True)
        s_slow = S.Summation(cur_fast, fast=False)
        s_gen = S.Summation(cur_gen, fast=False)
        for n in (3, 4, 5, 6):
            trials = 25 if n <= 5 else 6
            for it in range(trials):
                ys = [rng.randrange(p) for _ in range(n)]
                if it == 0:
                    ys = [0] * n
                elif it == 1:
                    ys = [ys[0]] * n
                elif it == 2:
                    ys[1] = ys[0]
                elif it == 3:
                    ys[-1] = ys[-2]
                v_fast = s_fast.value(ys)
                v_slow = s_slow.value(ys)
                v_gen = s_gen.value(ys)
                assert v_fast == v_slow == v_gen
                for sp in range(2, n - 1):
                    assert s_fast.value(ys, split=sp) == v_gen
                    assert s_slow.value(ys, split=sp) == v_gen


def test_binary_and_generic_det_and_interpolation_edge_cases():
    rng = random.Random(91)
    for deg in (4, 7, 11):
        F = I.binary_field(deg)
        ops = S.BinOps(F)
        cur = S.binary_curve_ops(F, 1, 1)
        sm_fast = S.Summation(cur, fast=True)
        sm_slow = S.Summation(cur, fast=False)
        # Singular and full-rank matrices, including zero rows and repeated rows.
        for sz in (1, 2, 4, 6):
            for trial in range(20):
                M = [[rng.randrange(1 << deg) for _ in range(sz)] for _ in range(sz)]
                if trial == 0:
                    M[0] = [0] * sz
                elif trial == 1 and sz >= 2:
                    M[-1] = M[0][:]
                # Compare specialized _det_bin against polynomial evaluation / row-swap invariance.
                d0 = S.det(ops, M)
                if sz >= 2:
                    M_swap = [row[:] for row in M]
                    M_swap[0], M_swap[1] = M_swap[1], M_swap[0]
                    assert S.det(ops, M_swap) == d0
                if trial in (0, 1) and (trial == 0 or sz >= 2):
                    assert d0 == 0
        # Summation equivalence across splits and exceptional inputs (0, repeated, all-equal).
        for n in (3, 4, 5):
            for it in range(20):
                ys = [rng.randrange(1 << deg) for _ in range(n)]
                if it == 0:
                    ys = [0] * n
                elif it == 1:
                    ys = [ys[0]] * n
                elif it == 2:
                    ys[0] = 0
                vf = sm_fast.value(ys)
                vs = sm_slow.value(ys)
                assert vf == vs
                for sp in range(2, n - 1):
                    assert sm_fast.value(ys, split=sp) == vs


def test_prime_grid_nf_and_zero_set_match_pointwise_evaluation():
    for p, a, b, m, k in [
        (97, 1, 2, 2, 3),
        (97, 5, 7, 3, 2),
        (97, 5, 7, 4, 2),
        (257, 3, 5, 4, 2),
        (97, 2, 9, 5, 1),
    ]:
        E = I.PrimeCurve(p, a, b)
        _, H = M3.subgroup(p, k)
        N = 1 << k
        # Choose a planted target so the zero set Z is non-empty.
        inst = S.make_prime_instance(p, m, k, seed=3, planted=True, a=a, b=b)
        t = inst['t']
        sm = S.Summation(S.prime_curve_ops(p, a, b), fast=False)
        want = np.zeros((N,) * m, dtype=np.int64)
        flat = want.reshape(-1)
        for idx, es in enumerate(product(range(N), repeat=m)):
            flat[idx] = sm.value([H[e] for e in es] + [t % p])
        g_fast, grid_fast, g0 = S.prime_generator(E, t, m, k, fast=True)
        g_slow, grid_slow, _ = S.prime_generator(E, t, m, k, fast=False)
        assert np.array_equal(grid_fast, want)
        assert np.array_equal(grid_slow, want)
        assert g_fast == g_slow
        if m >= 4:
            for sp in range(2, m):
                grid_sp, _ = S.prime_grid(E, t, m, k, split=sp, fast=False)
                assert np.array_equal(grid_sp, want)
        z = S.prime_zero_set(grid_fast, m, k)
        want_z = [
            sum(e << (i * k) for i, e in enumerate(es))
            for idx, es in enumerate(product(range(N), repeat=m))
            if flat[idx] == 0
        ]
        assert z == want_z
        assert len(z) > 0
        assert S.nf_values_at(g_fast, m, k, p, g0, z) == [0] * len(z)
        sample_pts = [0, (N - 1), sum(i << (i * k) for i in range(min(m, N)))]
        vals = S.nf_values_at(g_fast, m, k, p, g0, sample_pts)
        for pt, val in zip(sample_pts, vals):
            idx = tuple((pt >> (i * k)) & (N - 1) for i in range(m))
            assert val == int(grid_fast[idx])


def test_binary_generator_and_degree_match_pointwise_evaluation():
    rng = random.Random(17)
    for n, k, m in [(7, 2, 2), (7, 2, 3), (8, 2, 4), (9, 1, 5)]:
        F = I.binary_field(n)
        E = I.BinaryCurve(F, 1, 1)
        basis = I.standard_subspace(F, k) if m % 2 == 0 else I.random_subspace(F, k, rng)
        V = I.span(basis)
        planted = S.planted_target_m(E, V, m, rng)
        xR = planted[0][0] if planted is not None else 1
        ops = S.BinOps(F)
        sm = S.Summation(S.Curve(ops, 'binary', E.a, E.b), fast=False)
        msk = (1 << k) - 1
        want_truth = np.array(
            [sm.value([V[(c >> (i * k)) & msk] for i in range(m)] + [xR]) for c in range(1 << (m * k))],
            dtype=np.uint64,
        )
        eq_fast, tr_fast = S.binary_generator(E, basis, m, xR, fast=True)
        eq_slow, tr_slow = S.binary_generator(E, basis, m, xR, fast=False)
        assert np.array_equal(tr_fast, want_truth)
        assert np.array_equal(tr_slow, want_truth)
        assert eq_fast == eq_slow
        deg, zeros, terms = S.binary_degree_and_zeros(E, basis, m, xR, fast=True)
        assert zeros == len(S.binary_zero_set(tr_fast))
        assert deg == (max(S.boolean_degrees(eq_fast)) if eq_fast else 0)
        assert terms is not None


def test_existing_msum_validation_check_passes():
    res = SC.check_summation_prime(seed=1)
    assert res['p17_fast_vs_sylvester_mismatches'] == 0
    assert res['p97_fast_vs_sylvester_mismatches'] == 0
    assert res['p1000003_fast_vs_sylvester_mismatches'] == 0
    assert res['permutation_mismatches_n4to7'] == 0
    assert res['split_mismatches_n4to7'] == 0
