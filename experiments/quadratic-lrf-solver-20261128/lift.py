"""Exact quadratic root-coordinate lift of one frozen binary LRF system."""
from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from csd import ic_dreg as I, ic_rootfind as rf  # noqa: E402

EXPECTED = {
    "experiments/subspace-remainder-cost-20261125/manifest.json": "d30bf96488e1a382ca85f575ce9134453485a4fbf636bb6c49af33aa91c7f68a",
    "csd/ic_rootfind.py": "727a14d638964fa19c487294a8d281c2cf87d3ef47fecefa6cefe7469fd58cc5",
    "csd/_rootfind.c": "a50bc1318f2fa37ecbf870ae4095dc5d68109ec1dcb53d7333111d0b474b152f",
    "experiments/tau-horner-s3-cost-20261128/circuit.py": "e30a00a48bc961ea98f5900dec3964e1c9c17a01c9a9ae07885c1a7faff3b7b0",
    "experiments/s5-gate-circuit-20261128/circuit.py": "b85441ab0ad9dbc19ec9edd4cd6bbef4e5025154f483ec5a20a63200e455cdd7",
}
for rel, expected in EXPECTED.items():
    if hashlib.sha256((ROOT / rel).read_bytes()).hexdigest() != expected:
        raise AssertionError(f"frozen source changed: {rel}")
source = ROOT / "experiments/s5-gate-circuit-20261128/circuit.py"
spec = importlib.util.spec_from_file_location("_s5_frozen_gates", source)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
GateCircuit = mod.GateCircuit
MANIFEST = json.loads((ROOT / "experiments/subspace-remainder-cost-20261125/manifest.json").read_text())
CELL = next(c for c in MANIFEST["cells"] if (c["n"], c["k"]) == (23, 11))
TARGETS = {"positive": tuple(CELL["targets"][0]["target"]),
           "negative": tuple(CELL["targets"][1]["target"])}


def setup():
    E = I.BinaryCurve(I.binary_field(23), 0, CELL["b"])
    S = rf.Solver(E, [1 << i for i in range(11)])
    assert S.nfb == 2087 and S.dimV2 == 21
    return E, S


def affine(E, S, R):
    F = E.F
    u, v = R
    assert u != 0
    c1 = E.a ^ u
    c2 = F.mul(F.sq(v ^ u) ^ E.b, F.inv(u))
    Q = lambda x: rf._apply(S.Q, x)
    pi = lambda x: rf._apply(S.pi, x)
    cols = [pi(F.mul(u, Q(b)^b)) | (F.trace(b) << (S.w-1)) for b in S.basis]
    cols.append(pi(u))
    rhs = pi(F.mul(u, Q(c1)^c1)^c2) | (F.trace(c1) << (S.w-1))
    sol = I._f2_solve(cols, rhs, S.w)
    assert sol is not None
    part, ker = sol
    assert len(ker) == 9

    def values(s):
        e1 = 0
        for i, b in enumerate(S.basis):
            if s >> i & 1:
                e1 ^= b
        lam = Q(e1 ^ c1) ^ ((s >> S.k) & 1)
        e2 = F.mul(u, F.sq(lam)) ^ c2
        return e1, e2, lam

    base = values(part)
    diffs = [tuple(a ^ b for a, b in zip(values(part ^ h), base)) for h in ker]
    return part, ker, base, diffs


def value(E, R, e1, e2, x):
    return E.F.sq(x) ^ E.F.mul(e1, x) ^ e2


def point_pair(E, R, e1, lam, x):
    u, v = R
    mu = E.F.mul(lam, u) ^ v ^ u
    x2 = x ^ e1
    P1 = (x, E.F.mul(lam, x) ^ mu)
    P2 = (x2, E.F.mul(lam, x2) ^ mu)
    assert E.on_curve(P1) and E.on_curve(P2) and E.add(P1, P2) == R
    return tuple(sorted((P1, P2)))


def circuit(E, base, diffs):
    n = E.F.N
    c = GateCircuit(n, E.F.modulus)
    g = [c.var() for _ in diffs]
    z = [c.var() for _ in range(11)]

    def affine_field(index):
        bits = c.constant(base[index])
        for variable, change in zip(g, diffs):
            for j in range(n):
                if change[index] >> j & 1:
                    bits[j] = c.xor(bits[j], variable)
        return bits

    e1, e2 = affine_field(0), affine_field(1)
    x = z + [c.zero] * (n-len(z))
    result = c.field_add(c.field_add(c.field_square(x), c.field_mul(e1, x)), e2)
    for bit in result:
        c.clause([-bit])
    return c, g, z
