#!/usr/bin/env sage -python
"""Sage group-law oracle for the fixed five-summand target branches."""
from __future__ import annotations

import hashlib
import itertools
import json
from pathlib import Path

from sage.all import EllipticCurve, GF, ZZ
from sage.version import version as sage_version

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "curve25519-torus-yield-20261128" / "yield.json"
INPUT = HERE.parent / "curve25519-torus-five-solver-20261128" / "manifest.json"
P, A, R = 11549, 486662 % 11549, 2851


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def encode(point) -> list[int] | None:
    return None if point.is_zero() else [int(point[0]), int(point[1])]


def main() -> None:
    source = json.loads(SOURCE.read_text())
    frozen = json.loads(INPUT.read_text())
    assert (source["p"], source["montgomery_a"], source["prime_subgroup_order"]) == (P, A, R)
    assert (frozen["p"], frozen["a"], frozen["subgroup_order"]) == (P, A, R)
    field = GF(P)
    curve = EllipticCurve(field, [0, A, 0, 1, 0])
    assert curve.cardinality() == 4*R and ZZ(R).is_prime()
    generator = curve(*source["generator"])
    assert generator.order() == R
    q = curve(*source["same_target"])
    assert q == 37*generator
    query = source["queries"][0]
    target = query["a"]*generator + query["b"]*q
    assert encode(target) == frozen["target_point"]
    branches = [curve(*row["target_preimage"])
                for row in frozen["systems"] if row["kind"] == "torus_direct"]
    assert len(branches) == 4 and len({int(v[0]) for v in branches}) == 4
    assert all(4*v == target for v in branches)

    torus = []
    for row in source["torus_columns"]:
        lifted = curve.lift_x(field(row["trace"]), all=True)
        projected = curve(*row["projected_point"])
        candidates = [v for v in lifted if 4*v == projected]
        assert len(candidates) == 1
        torus.append(candidates[0])
    control_logs = source["arms"]["8"]["random_controls"][0]["base_logs"]
    inverse4 = pow(4, -1, R)
    random_base = [((inverse4*k) % R)*generator for k in control_logs]
    assert all(4*v == k*generator for v, k in zip(random_base, control_logs))
    assert len({int(v[0]) for v in torus}) == 8
    assert len({int(v[0]) for v in random_base}) == 8

    arms = {}
    for name, base in (("torus", torus), ("random", random_base)):
        signed = base + [-v for v in base]
        counts = [0]*4
        matches = []
        for ids in itertools.combinations_with_replacement(range(16), 5):
            total = curve(0)
            for i in ids:
                total += signed[i]
            if total.is_zero():
                continue
            for branch, preimage in enumerate(branches):
                if total[0] == preimage[0]:
                    assert 4*total in (target, -target)
                    counts[branch] += 1
                    matches.append({"signed_indices": ids, "branch": branch,
                                    "sum": encode(total),
                                    "projected_sign": 1 if 4*total == target else -1})
        arms[name] = {"base_points": [encode(v) for v in base],
                      "branch_counts": counts, "matches": matches,
                      "total_matches": len(matches)}
        yield_arm = (source["arms"]["8"]["torus"] if name == "torus"
                     else source["arms"]["8"]["random_controls"][0])
        assert len(matches) == 2*yield_arm["query_representations"][0]

    out = {
        "schema": "curve25519-small-prime-branch-oracle/v1",
        "protocol_sha256": digest(HERE / "PROTOCOL.md"),
        "checker_sha256": digest(Path(__file__)),
        "yield_sha256": digest(SOURCE), "input_manifest_sha256": digest(INPUT),
        "sage_version": sage_version,
        "p": P, "curve_order": int(curve.cardinality()),
        "subgroup_order": R, "generator": encode(generator),
        "query": query, "target": encode(target),
        "target_preimages": [encode(v) for v in branches],
        "arms": arms,
        "qualification": "Independent offline oracle; not a relation-finding runtime",
    }
    (HERE / "oracle.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps({name: data["branch_counts"] for name, data in arms.items()}))


if __name__ == "__main__":
    main()
