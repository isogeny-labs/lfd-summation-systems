#!/usr/bin/env python3
"""Exact order-eight Curve25519 action; no solver timing claim."""
from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "curve25519-dihedral-20261128" / "check.py"
PREVIOUS_SHA256 = "2a75add025bd99d10b8ba41909dc39a34f90927e6b2be4c6a22b52565a067b40"
assert hashlib.sha256(PREVIOUS.read_bytes()).hexdigest() == PREVIOUS_SHA256
spec = importlib.util.spec_from_file_location("curve25519_previous_check", PREVIOUS)
assert spec and spec.loader
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def montgomery_add(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
    u, v = left
    a, b = right
    assert u != a
    slope = (v - b) * m.inv(u - a) % m.P
    u3 = (slope * slope - m.A - u - a) % m.P
    v3 = (slope * (u - u3) - v) % m.P
    assert (v3 * v3 - u3 * (u3 * u3 + m.A * u3 + 1)) % m.P == 0
    return u3, v3


def translated(point: tuple[int, int], a: int) -> tuple[int, int]:
    x, y = point
    t = m.D * a * a * x * y % m.P
    assert (1 + t) % m.P and (1 - t) % m.P
    return (a * (x + y) * m.inv(1 + t) % m.P,
            a * (y - x) * m.inv(1 - t) % m.P)


def main() -> None:
    candidate = None
    for u in range(2, 100):
        rhs = u * (u * u + m.A * u + 1) % m.P
        if pow(rhs, (m.P - 1) // 2, m.P) != 1:
            continue
        v = m.sqrt_p(rhs)
        point = (m.C * u * m.inv(v) % m.P,
                 (u - 1) * m.inv(u + 1) % m.P)
        s = m.mul(m.L, point)
        if m.mul(8, s) == m.O and m.mul(4, s) != m.O:
            candidate = (u, s)
            break
    assert candidate is not None
    u, s = candidate
    a, b = s
    assert a == b and m.on_edwards(s)
    assert m.mul(2, s) == m.T
    assert m.mul(4, s) == (0, m.P - 1)
    assert m.mul(8, s) == m.O
    assert (m.D * a**4 - 2 * a*a + 1) % m.P == 0
    j = 256 * pow(m.A*m.A - 3, 3, m.P) * m.inv(m.A*m.A - 4) % m.P
    assert j not in (0, 1728)

    base = (m.C * m.U0 * m.inv(m.V0) % m.P,
            (m.U0 - 1) * m.inv(m.U0 + 1) % m.P)
    assert m.mul(m.L, base) == m.O
    s_uv = m.to_montgomery(s)
    assert s_uv is not None
    rows = []
    exceptions = []
    for i in range(1, 9):
        point = m.mul(i, base)
        assert m.negate(m.add(m.negate(point), s)) == m.add(point, m.mul(7, s))
        fiber = set()
        for k in range(8):
            q = m.add(point, m.mul(k, s))
            fiber.add(q)
            fiber.add(m.negate(q))
            if m.add(q, s) != translated(q, a):
                exceptions.append({"scalar": i, "translate": k, "kind": "Edwards map"})
            q_uv = m.to_montgomery(q)
            next_uv = m.to_montgomery(m.add(q, s))
            if q_uv is None or next_uv is None or q_uv[0] == s_uv[0]:
                exceptions.append({"scalar": i, "translate": k, "kind": "Montgomery exceptional"})
            elif montgomery_add(q_uv, s_uv) != next_uv:
                exceptions.append({"scalar": i, "translate": k, "kind": "Montgomery mismatch"})
        assert len(fiber) == 16
        projected = {m.mul(8, q) for q in fiber}
        assert projected == {m.mul(8, point), m.negate(m.mul(8, point))}
        rows.append({"base_scalar": i, "orbit_size": len(fiber),
                     "cofactor_projected_orbit_size": len(projected)})

    result = {
        "schema": "curve25519-order8-exponent/v1",
        "protocol_sha256": hashlib.sha256((HERE / "PROTOCOL.md").read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "previous_script_sha256": hashlib.sha256(PREVIOUS.read_bytes()).hexdigest(),
        "p": str(m.P), "l": str(m.L), "d": str(m.D), "j": str(j),
        "first_montgomery_u": u, "order8_generator": [str(a), str(b)],
        "twice_generator": [str(v) for v in m.T],
        "orbit_checks": rows, "exceptions": exceptions,
        "five_sum_unordered_support": "binomial(2*B+4,5), with B columns up to sign",
        "max_uniform_target_hit_probability": "min(1,binomial(2*B+4,5)/l)",
        "proof_scope": "support bound and exact point identities only",
    }
    (HERE / "order8-check.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": "passed", "generator_u": u,
                      "checked_orbits": len(rows), "exceptions": len(exceptions)}))


if __name__ == "__main__":
    main()
