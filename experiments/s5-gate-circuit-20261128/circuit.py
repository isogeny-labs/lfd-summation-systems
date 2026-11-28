"""Functional gate CNF for the existing O-aware one-witness S5 predicate."""
from __future__ import annotations

import hashlib
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "experiments/tau-horner-s3-cost-20261128/circuit.py"
EXPECTED_SHA = "e30a00a48bc961ea98f5900dec3964e1c9c17a01c9a9ae07885c1a7faff3b7b0"
if hashlib.sha256(SOURCE.read_bytes()).hexdigest() != EXPECTED_SHA:
    raise AssertionError("frozen gate primitive changed")
spec = importlib.util.spec_from_file_location("_tau_s3_circuit", SOURCE)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
Circuit = module.Circuit


class GateCircuit(Circuit):
    def __init__(self, n, modulus):
        self.gates = []
        super().__init__(n, modulus)

    def and_(self, a, b):
        old = self.nvars
        out = super().and_(a, b)
        if self.nvars != old:
            self.gates.append((out, "and", a, b))
        return out

    def xor(self, a, b):
        old = self.nvars
        out = super().xor(a, b)
        if self.nvars != old:
            self.gates.append((out, "xor", a, b))
        return out

    def evaluate_clauses(self, inputs):
        values = {self.zero: False, self.one: True, **inputs}

        def lit(v):
            return values[abs(v)] if v > 0 else not values[abs(v)]

        for out, kind, a, b in self.gates:
            values[out] = (lit(a) and lit(b)) if kind == "and" else (lit(a) != lit(b))
        if len(values) != self.nvars:
            raise AssertionError("unassigned circuit variable")
        return all(any(lit(v) for v in clause) for clause in self.clauses)


def add(c, *vectors):
    result = vectors[0]
    for vector in vectors[1:]:
        result = c.field_add(result, vector)
    return result


def inner_resultant(c, x, y, u, t):
    mul, sq = c.field_mul, c.field_square
    xy = mul(x, y)
    g2, g1, g0 = sq(add(c, x, y)), xy, add(c, sq(xy), c.constant(1))
    ut = mul(u, t)
    h2, h1, h0 = sq(add(c, u, t)), ut, add(c, sq(ut), c.constant(1))
    a = add(c, mul(g2, h0), mul(g0, h2))
    b = add(c, mul(g2, h1), mul(g1, h2))
    d = add(c, mul(g1, h0), mul(g0, h1))
    return add(c, sq(a), mul(b, d))


def build(n, modulus, k, allowed, target):
    c = GateCircuit(n, modulus)
    leaf_bits = []
    leaves = []
    for _ in range(4):
        bits = [c.var() for _ in range(k)]
        c.force_base_x(bits, set(allowed))
        leaf_bits.append(bits)
        leaves.append(bits + [c.zero] * (n-k))
    u_bits = [c.var() for _ in range(n)]
    o = c.var()
    x1, x2, x3, x4 = leaves
    t = c.constant(target)
    # Finite branch (o=0).
    for bit in c.s3(x1, x2, u_bits):
        c.clause([o, -bit])
    for bit in inner_resultant(c, x3, x4, u_bits, t):
        c.clause([o, -bit])
    # Infinity branch (o=1); zero u bits to remove dummy witnesses.
    for a, b in zip(x1, x2):
        c.clause([-o, -c.xor(a, b)])
    for bit in u_bits:
        c.clause([-o, -bit])
    for bit in c.s3(x3, x4, t):
        c.clause([-o, -bit])
    return c, leaf_bits, u_bits, o
