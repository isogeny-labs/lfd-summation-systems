#!/usr/bin/env python3
"""Check the torus-coordinate to prime-subgroup cofactor bridge."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
TORUS = HERE.parent / "curve25519-torus-coset-20261128" / "torus-coset.json"
ORDER8 = HERE.parent / "curve25519-order8-exponent-20261128" / "order8-check.json"
P = 2**255 - 19
A = 486662
L = 2**252 + 27742317777372353535851937790883648493
Point = tuple[int, int] | None


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rhs(u: int) -> int:
    return u*(u*u+A*u+1) % P


def lift(u: int) -> Point:
    value = rhs(u)
    if value == 0:
        return u, 0
    if pow(value, (P-1)//2, P) != 1:
        return None
    y = pow(value, (P+3)//8, P)
    if y*y % P != value:
        y = y*pow(2, (P-1)//4, P) % P
    assert y*y % P == value
    return u, min(y, P-y)


def neg(v: Point) -> Point:
    return None if v is None else (v[0], -v[1] % P)


def add(v: Point, w: Point) -> Point:
    if v is None:
        return w
    if w is None:
        return v
    x, y = v
    u, t = w
    if x == u and (y+t) % P == 0:
        return None
    if v == w:
        if y == 0:
            return None
        slope = (3*x*x+2*A*x+1)*pow(2*y, -1, P) % P
    else:
        slope = (t-y)*pow(u-x, -1, P) % P
    x3 = (slope*slope-A-x-u) % P
    y3 = (slope*(x-x3)-y) % P
    assert (y3*y3-rhs(x3)) % P == 0
    return x3, y3


def scale(v: Point, n: int) -> Point:
    out = None
    while n:
        if n & 1:
            out = add(out, v)
        v = add(v, v)
        n >>= 1
    return out


def encode(v: Point) -> list[str] | None:
    return None if v is None else [str(v[0]), str(v[1])]


def main() -> None:
    torus = json.loads(TORUS.read_text())
    order8 = json.loads(ORDER8.read_text())
    assert int(torus["p"]) == P and int(torus["montgomery_a"]) == A
    assert int(order8["l"]) == L
    assert P % 8 == 5 and pow(2, (P-1)//2, P) == P-1
    rows = []
    signed = set()
    for record in torus["sample_records"]:
        if record["character"] < 0:
            continue
        u = int(record["u"])
        v = lift(u)
        assert v is not None
        projected = scale(v, 8)
        assert projected is not None and scale(projected, L) is None
        signed.add((projected[0], min(projected[1], P-projected[1])))
        rows.append({"exponent": record["exponent"], "trace": record["u"],
                     "lift": encode(v), "projected": encode(projected)})
        if len(rows) == 32:
            break
    assert len(rows) == 32

    q = lift(9)
    assert q is not None and scale(q, L) is None and scale(q, 8) is not None
    inverse8 = pow(8, -1, L)
    q_preimage = scale(q, inverse8)
    assert scale(q_preimage, 8) == q
    torsion_u = int(order8["first_montgomery_u"])
    torsion_source = lift(torsion_u)
    assert torsion_source is not None
    t = scale(torsion_source, L)
    assert t is not None and scale(t, 8) is None and scale(t, 4) is not None
    torsion = [scale(t, k) for k in range(8)]
    assert len(set(torsion)) == 8
    preimages = [add(q_preimage, v) for v in torsion]
    assert len(set(preimages)) == 8
    assert all(scale(v, 8) == q for v in preimages)

    left = tuple(int(x) for x in rows[0]["lift"])
    right = tuple(int(x) for x in rows[1]["lift"])
    preimage_sum = add(left, right)
    projected_sum = scale(preimage_sum, 8)
    prime_preimage = scale(projected_sum, inverse8)
    difference = add(preimage_sum, neg(prime_preimage))
    assert difference in torsion

    out = {
        "schema": "curve25519-torus-projection/v1",
        "protocol_sha256": sha(HERE / "PROTOCOL.md"),
        "script_sha256": sha(Path(__file__)),
        "torus_source_sha256": sha(TORUS),
        "order8_source_sha256": sha(ORDER8),
        "sampled_lifts": len(rows), "distinct_signed_projected_columns": len(signed),
        "columns": rows, "basepoint": encode(q),
        "inverse_cofactor_mod_l": str(inverse8),
        "basepoint_preimage": encode(q_preimage),
        "order8_generator": encode(t),
        "target_preimages": [encode(v) for v in preimages],
        "two_point_preimage_sum": encode(preimage_sum),
        "two_point_projected_sum": encode(projected_sum),
        "two_point_torsion_difference": encode(difference),
        "qualification": "Exact sample and group bridge; no solver-cost claim",
    }
    (HERE / "projection.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"lifts": len(rows), "distinct_projected_signed": len(signed),
                      "target_preimages": len(preimages),
                      "two_point_torsion_index": torsion.index(difference)}))


if __name__ == "__main__":
    main()
