"""Count frozen three-point multisets landing in the prime-order subgroup.

The quotient map P -> [q]P identifies E(F)/H with its image because the
frozen group order is q*h and gcd(q,h)=1. Two independent counts of degree-3
multisets in that small quotient must agree before a result is recorded.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from csd.gf2_ghs import GF2n  # noqa: E402
from csd.ic_dreg import BinaryCurve  # noqa: E402

HERE = Path(__file__).resolve().parent
MANIFEST = HERE / "m3_manifest.json"
OUTPUT = HERE / "exact_subgroup_yield.json"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def factor_base(curve: BinaryCurve, k: int):
    points = []
    for x in range(1 << k):
        point = curve.lift_x(x)
        if point is None:
            continue
        points.append(point)
        opposite = curve.neg(point)
        if opposite != point:
            points.append(opposite)
    return sorted(points)


def burnside_count(curve: BinaryCurve, histogram: Counter) -> tuple[int, dict]:
    """Count S3-orbits of ordered triples with quotient sum zero."""
    ordered = sum(
        count_u * count_v * histogram[curve.neg(curve.add(u, v))]
        for u, count_u in histogram.items()
        for v, count_v in histogram.items()
    )
    transposition = sum(
        count_u * histogram[curve.neg(curve.add(u, u))]
        for u, count_u in histogram.items()
    )
    three_cycle = sum(
        count_u
        for u, count_u in histogram.items()
        if curve.add(curve.add(u, u), u) is None
    )
    numerator = ordered + 3 * transposition + 2 * three_cycle
    assert numerator % 6 == 0
    return numerator // 6, {
        "ordered_fixed": ordered,
        "transposition_fixed": transposition,
        "three_cycle_fixed": three_cycle,
    }


def generating_function_count(curve: BinaryCurve, histogram: Counter) -> int:
    """Coefficient of z^3[0] in product_c (1-z[c])^(-count_c)."""
    states = {(0, None): 1}
    for coset, count in histogram.items():
        next_states = defaultdict(int)
        multiples = [curve.mul(j, coset) for j in range(4)]
        for (degree, current), ways in states.items():
            for chosen in range(4 - degree):
                selections = (
                    1 if chosen == 0 else math.comb(count + chosen - 1, chosen)
                )
                key = (degree + chosen, curve.add(current, multiples[chosen]))
                next_states[key] += ways * selections
        states = next_states
    return states.get((3, None), 0)


def count_cell(cell: dict) -> dict:
    n, k, q, h = (cell[key] for key in ("n", "k", "q", "cofactor"))
    assert math.gcd(q, h) == 1 and q * h == cell["order"]
    curve = BinaryCurve(GF2n(n, cell["modulus"]), 0, cell["b"])
    points = factor_base(curve, k)
    assert len(points) == cell["factor_base_points"]
    assert digest(json.dumps(points, separators=(",", ":")).encode()) == cell[
        "factor_base_sha256"
    ]

    projected = [curve.mul(q, point) for point in points]
    histogram = Counter(projected)
    assert sum(histogram.values()) == len(points)
    assert len(histogram) <= h
    assert all(curve.mul(h, coset) is None for coset in histogram)

    subgroup_count, burnside_terms = burnside_count(curve, histogram)
    independent_count = generating_function_count(curve, histogram)
    assert subgroup_count == independent_count

    # Directly enumerate a small prefix as a control on both formulas.
    control_points = projected[:12]
    control_direct = sum(
        curve.add(curve.add(u, v), w) is None
        for u, v, w in itertools.combinations_with_replacement(control_points, 3)
    )
    control_histogram = Counter(control_points)
    assert control_direct == burnside_count(curve, control_histogram)[0]
    assert control_direct == generating_function_count(curve, control_histogram)
    all_count = math.comb(len(points) + 2, 3)
    assert 0 <= subgroup_count <= all_count

    return {
        "n": n,
        "k": k,
        "B": len(points),
        "q": q,
        "N": cell["order"],
        "cofactor": h,
        "quotient_classes_present": len(histogram),
        "all_group_multisets": all_count,
        "subgroup_landing_multisets": subgroup_count,
        "mean_full_group": round(all_count / cell["order"], 9),
        "mean_subgroup": round(subgroup_count / q, 9),
        "subgroup_vs_full_ppm": round(
            1_000_000 * (subgroup_count * cell["order"] - all_count * q)
            / (all_count * q), 3
        ),
        "burnside_terms": burnside_terms,
        "independent_generating_function_count": independent_count,
        "direct_control_points": len(control_points),
        "direct_control_count": control_direct,
        "factor_base_sha256": cell["factor_base_sha256"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify frozen output")
    args = parser.parse_args()

    manifest_bytes = MANIFEST.read_bytes()
    manifest = json.loads(manifest_bytes)
    result = {
        "method": "quotient-by-prime-subgroup; Burnside and group-ring counts",
        "manifest_sha256": digest(manifest_bytes),
        "source_sha256": digest(Path(__file__).read_bytes()),
        "cells": [count_cell(cell) for cell in manifest["cells"]],
    }
    encoded = (json.dumps(result, sort_keys=True, indent=2) + "\n").encode()
    if args.check:
        assert OUTPUT.read_bytes() == encoded, "frozen subgroup counts changed"
    elif OUTPUT.exists():
        assert OUTPUT.read_bytes() == encoded, "refusing to rewrite frozen counts"
    else:
        OUTPUT.write_bytes(encoded)
    for cell in result["cells"]:
        print(cell["n"], cell["k"], cell["mean_subgroup"])


if __name__ == "__main__":
    main()
