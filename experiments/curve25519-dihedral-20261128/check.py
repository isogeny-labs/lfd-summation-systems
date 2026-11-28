#!/usr/bin/env python3
"""Exact Curve25519 Edwards quarter-turn and quotient-coordinate checks."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = 2**255 - 19
A = 486662
L = 2**252 + 0x14DEF9DEA2F79CD65812631A5CF5D3ED
U0 = 9
V0 = 14781619447589544791020593568409986887264606134616475288964881837755586237401
O = (0, 1)
T = (1, 0)


def inv(a: int) -> int:
    assert a % P
    return pow(a, P - 2, P)


def sqrt_p(a: int) -> int:
    a %= P
    x = pow(a, (P + 3) // 8, P)
    if x * x % P != a:
        x = x * pow(2, (P - 1) // 4, P) % P
    assert x * x % P == a
    return min(x, P - x)


C = sqrt_p(A + 2)
D = (A - 2) * inv(A + 2) % P


def on_edwards(point: tuple[int, int]) -> bool:
    x, y = point
    return (x * x + y * y - 1 - D * x * x * y * y) % P == 0


def add(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
    x, y = left
    a, b = right
    t = D * x * a * y * b % P
    assert (1 + t) % P and (1 - t) % P
    out = ((x * b + y * a) * inv(1 + t) % P,
           (y * b - x * a) * inv(1 - t) % P)
    assert on_edwards(out)
    return out


def mul(n: int, point: tuple[int, int]) -> tuple[int, int]:
    out = O
    while n:
        if n & 1:
            out = add(out, point)
        point = add(point, point)
        n >>= 1
    return out


def rotate(point: tuple[int, int]) -> tuple[int, int]:
    x, y = point
    return (y, -x % P)


def negate(point: tuple[int, int]) -> tuple[int, int]:
    x, y = point
    return (-x % P, y)


def z_edwards(point: tuple[int, int]) -> int:
    x, y = point
    return x * x * y * y % P


def to_montgomery(point: tuple[int, int]) -> tuple[int, int] | None:
    x, y = point
    if x == 0 or y == 1:
        return None
    u = (1 + y) * inv(1 - y) % P
    v = C * u * inv(x) % P
    assert (v * v - u * (u * u + A * u + 1)) % P == 0
    return u, v


def z_montgomery(u: int) -> int | None:
    denominator = (u * u + A * u + 1) * (u + 1) ** 2 % P
    if denominator == 0:
        return None
    return (A + 2) * u * (u - 1) ** 2 * inv(denominator) % P


def montgomery_add_t(u: int, v: int) -> tuple[int, int] | None:
    """Independent chord-and-tangent addition by (1,c)."""
    if u == 1:
        return None
    slope = (v - C) * inv(u - 1) % P
    next_u = (slope * slope - A - u - 1) % P
    next_v = (slope * (u - next_u) - v) % P
    assert (next_v * next_v - next_u * (next_u * next_u + A * next_u + 1)) % P == 0
    return next_u, next_v


def orbit(point: tuple[int, int]) -> list[tuple[int, int]]:
    out = []
    current = point
    for _ in range(4):
        out.extend((current, negate(current)))
        current = rotate(current)
    assert current == point
    return out


def main() -> None:
    assert P % 8 == 5
    assert pow(D, (P - 1) // 2, P) == P - 1
    assert (V0 * V0 - U0 * (U0 * U0 + A * U0 + 1)) % P == 0
    base = (C * U0 * inv(V0) % P, (U0 - 1) * inv(U0 + 1) % P)
    assert on_edwards(base)
    assert to_montgomery(base) == (U0, V0)
    assert add(T, T) == (0, P - 1)
    assert mul(4, T) == O
    assert to_montgomery(T) == (1, C)
    assert mul(L, base) == O
    assert base != O

    rows = []
    exceptional = []
    for scalar in range(1, 9):
        point = mul(scalar, base)
        assert add(point, T) == rotate(point)
        assert add(point, negate(point)) == O
        assert rotate(rotate(point)) == (-point[0] % P, -point[1] % P)
        assert negate(rotate(negate(point))) == rotate(rotate(rotate(point)))
        fiber = orbit(point)
        assert len(set(fiber)) == 8
        z = z_edwards(point)
        assert {z_edwards(q) for q in fiber} == {z}
        projected = mul(8, point)
        projected_orbit = {mul(8, q) for q in fiber}
        assert projected_orbit == {projected, negate(projected)}
        for label, q in enumerate(fiber):
            uv = to_montgomery(q)
            if uv is None or z_montgomery(uv[0]) is None:
                exceptional.append({"scalar": scalar, "orbit_label": label})
                continue
            assert z_montgomery(uv[0]) == z
            translated = montgomery_add_t(*uv)
            assert translated == to_montgomery(rotate(q))
            assert translated[0] == (uv[1] - C * uv[0]) * inv(uv[1] + C * uv[0]) % P
        rows.append({"scalar": scalar, "orbit_size": len(set(fiber)),
                     "cofactor_projected_orbit_size": len(projected_orbit),
                     "z": str(z)})

    twice = add(base, base)
    translated = add(add(base, T), base)
    assert z_edwards(base) == z_edwards(add(base, T))
    assert translated == add(twice, T) and translated != twice
    assert len(set(orbit(base))) == 8
    assert (A + 2) % P and 4 * (A + 2) % P

    result = {
        "schema": "curve25519-dihedral-quotient/v1",
        "protocol_sha256": hashlib.sha256((HERE / "PROTOCOL.md").read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "p": str(P), "A": A, "l": str(L), "d": str(D), "c": str(C),
        "rfc_base_u": U0, "rfc_base_v": str(V0),
        "edwards_base_x": str(base[0]), "edwards_base_y": str(base[1]),
        "torsion_order": 4,
        "orbit_checks": rows,
        "exceptional_denominators": exceptional,
        "quotient_map": "z=(A+2)u(u-1)^2/((u^2+A*u+1)(u+1)^2)",
        "generic_map_degree": 8,
        "relation_ambiguity": {
            "z_base_equals_z_base_plus_T": True,
            "two_base_points_differ_from_translated_sum": True,
            "difference": "T",
        },
    }
    (HERE / "curve25519-dihedral.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": "passed", "checked_orbits": len(rows),
                      "exceptional_denominators": len(exceptional),
                      "generic_map_degree": 8}))


if __name__ == "__main__":
    main()
