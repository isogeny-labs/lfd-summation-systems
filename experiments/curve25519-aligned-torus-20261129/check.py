#!/usr/bin/env python3
"""Exact two-torsion aligned torus-trace and genus-branch screen."""
from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
TORUS_DIR = HERE.parent / "curve25519-torus-coset-20261128"
TORUS_JSON = TORUS_DIR / "torus-coset.json"
TORUS_CODE = TORUS_DIR / "check.py"
PROJECTION_CODE = HERE.parent / "curve25519-torus-projection-20261128" / "check.py"
TORUS_CODE_SHA256 = "79d86c7198a89734033547c906ae2ac92103707eb89a0c9ae720ee9d58494b78"
PROJECTION_CODE_SHA256 = "9be1aad24b261fabfa7cf221957abd4ab348de98eb1fe8886af42af32377c038"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


assert digest(TORUS_CODE) == TORUS_CODE_SHA256
assert digest(PROJECTION_CODE) == PROJECTION_CODE_SHA256


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


torus = load_module("torus_coset_arithmetic", TORUS_CODE)
curve = load_module("curve25519_projection_arithmetic", PROJECTION_CODE)
P, A, S = torus.P, torus.A, torus.S


def main() -> None:
    source = json.loads(TORUS_JSON.read_text())
    assert int(source["p"]) == P == curve.P and int(source["montgomery_a"]) == A
    assert source["subgroup_order"] == S and len(source["sample_records"]) == 1024
    assert P % 8 == 5 and A+2 not in (0, P)
    assert (2*(4+2*A+1)) % P != 0 and (-2*(4-2*A+1)) % P != 0
    # f(0)=0, f'(0)=1. Thus x has order 2 at the rational 2-torsion point.
    assert curve.rhs(0) == 0 and (1 % P) != 0
    assert curve.rhs(1) != 0 and curve.rhs(2) != 0 and curve.rhs(P-2) != 0

    h = torus.Fp2(-3, 2)
    z = torus.Fp2(int(source["z"][0]), int(source["z"][1]))
    c = int(source["dickson_target"])
    inverse4 = pow(4, -1, P)
    rows = []
    signed_projected = set()
    projected_count = 0
    counts = {"both_lift": 0, "original_only": 0,
              "aligned_only": 0, "neither_lifts": 0}
    for original in source["sample_records"]:
        k = original["exponent"]
        g = h*(z**k)
        t = 2*g.a % P
        assert t == int(original["u"])
        x = (t+2)*inverse4 % P
        w = g.b
        assert (w*w-2*x*(x-1)) % P == 0
        assert torus.dickson(S, (4*x-2) % P) == c
        lifted = curve.lift(x)
        character = -1 if lifted is None else (0 if lifted[1] == 0 else 1)
        old_lifts = original["character"] >= 0
        new_lifts = lifted is not None
        key = ("both_lift" if old_lifts and new_lifts else
               "original_only" if old_lifts else
               "aligned_only" if new_lifts else "neither_lifts")
        counts[key] += 1
        quotient_v = None
        if lifted is not None and x != 0:
            quotient_v = lifted[1]*w*pow(x, -1, P) % P
            assert quotient_v*quotient_v % P == (2*(x-1)*(x*x+A*x+1)) % P
        projected = None
        if lifted is not None and projected_count < 32:
            projected = curve.scale(lifted, 8)
            assert projected is not None and curve.scale(projected, curve.L) is None
            signed_projected.add((projected[0], min(projected[1], P-projected[1])))
            projected_count += 1
        rows.append({"exponent": k, "original_trace": str(t),
                     "aligned_x": str(x), "torus_w": str(w),
                     "character": character,
                     "lift_y": None if lifted is None else str(lifted[1]),
                     "second_elliptic_quotient_v": None if quotient_v is None else str(quotient_v),
                     "projected_first_32": None if projected is None else
                         [str(projected[0]), str(projected[1])]})
    assert projected_count == len(signed_projected) == 32
    assert counts["both_lift"]+counts["original_only"] == source["sample_lifts"]
    aligned_lifts = counts["both_lift"]+counts["aligned_only"]
    assert aligned_lifts == sum(row["character"] >= 0 for row in rows)
    assert len({row["aligned_x"] for row in rows}) == 1024

    out = {
        "schema": "curve25519-two-torsion-aligned-torus/v1",
        "protocol_sha256": digest(HERE / "PROTOCOL.md"),
        "script_sha256": digest(Path(__file__)),
        "torus_source_sha256": digest(TORUS_JSON),
        "torus_code_sha256": digest(TORUS_CODE),
        "projection_code_sha256": digest(PROJECTION_CODE),
        "p": str(P), "montgomery_a": A, "subgroup_order": S,
        "coordinate_map": "x=(trace+2)/4",
        "membership": "D_S(4x-2)=trace(h^S)",
        "cover_equations": ["y^2=x(x^2+A*x+1)", "w^2=2x(x-1)"],
        "cover_genus_branch_argument": {
            "aligned_odd_branch_x": [1], "aligned_geometric_branch_points": 2,
            "aligned_genus": 2,
            "unaligned_odd_branch_x": [-2, 2],
            "unaligned_geometric_branch_points": 4,
            "unaligned_genus": 3,
            "qualification": "Riemann-Hurwitz on normalization; pointwise checks do not replace genus proof",
        },
        "second_elliptic_quotient": "v^2=2(x-1)(x^2+A*x+1)",
        "sample_size": len(rows), "paired_lift_counts": counts,
        "aligned_sample_lifts": aligned_lifts,
        "first_32_distinct_signed_projected": len(signed_projected),
        "sample_records": rows,
        "qualification": "Exact identities and sample; no solver-degree or runtime claim",
    }
    (HERE / "aligned-torus.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"aligned_lifts": aligned_lifts,
                      "original_lifts": source["sample_lifts"],
                      "paired_lift_counts": counts,
                      "distinct_projected_first_32": len(signed_projected)}))


if __name__ == "__main__":
    main()
