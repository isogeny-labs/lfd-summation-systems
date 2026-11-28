"""Exact S4-orbit count of four-point relations on frozen subgroup targets."""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from csd.gf2_ghs import GF2n  # noqa: E402
from csd.ic_dreg import BinaryCurve  # noqa: E402
from exact_subgroup_yield import digest, factor_base  # noqa: E402

MANIFEST = HERE / "m3_manifest.json"
OUTPUT = HERE / "exact_four_summand_yield.json"
BASE_SOURCE = HERE / "exact_subgroup_yield.py"


def convolution_identity(curve: BinaryCurve, histogram: Counter, cycles: tuple[int, ...]) -> int:
    """Ordered assignments to permutation cycles with quotient sum zero."""
    states = Counter({None: 1})
    for cycle_length in cycles:
        cycle_distribution = Counter()
        for coset, count in histogram.items():
            cycle_distribution[curve.mul(cycle_length, coset)] += count
        next_states = Counter()
        for current, ways in states.items():
            for coset, count in cycle_distribution.items():
                next_states[curve.add(current, coset)] += ways * count
        states = next_states
    return states[None]


def burnside_four(curve: BinaryCurve, histogram: Counter) -> tuple[int, dict]:
    """S4 cycle classes: 1^4, 2*1^2, 2^2, 3*1, and 4."""
    classes = (
        ("1111", (1, 1, 1, 1), 1),
        ("211", (2, 1, 1), 6),
        ("22", (2, 2), 3),
        ("31", (3, 1), 8),
        ("4", (4,), 6),
    )
    fixed = {
        label: convolution_identity(curve, histogram, cycles)
        for label, cycles, _ in classes
    }
    numerator = sum(multiplicity * fixed[label] for label, _, multiplicity in classes)
    assert numerator % 24 == 0
    return numerator // 24, fixed


def generating_function_four(curve: BinaryCurve, histogram: Counter) -> int:
    """Coefficient of z^4[0] in product_c (1-z[c])^(-count_c)."""
    states = {(0, None): 1}
    for coset, count in histogram.items():
        next_states = defaultdict(int)
        multiples = [curve.mul(j, coset) for j in range(5)]
        for (degree, current), ways in states.items():
            for chosen in range(5 - degree):
                selections = (
                    1 if chosen == 0 else math.comb(count + chosen - 1, chosen)
                )
                key = (degree + chosen, curve.add(current, multiples[chosen]))
                next_states[key] += ways * selections
        states = next_states
    return states.get((4, None), 0)


def count_cell(cell: dict) -> dict:
    n, k, q, h = (cell[key] for key in ("n", "k", "q", "cofactor"))
    assert q * h == cell["order"] and math.gcd(q, h) == 1
    curve = BinaryCurve(GF2n(n, cell["modulus"]), 0, cell["b"])
    points = factor_base(curve, k)
    assert len(points) == cell["factor_base_points"]
    assert digest(json.dumps(points, separators=(",", ":")).encode()) == cell[
        "factor_base_sha256"
    ]
    projected = [curve.mul(q, point) for point in points]
    histogram = Counter(projected)
    assert len(histogram) <= h
    assert all(curve.mul(h, coset) is None for coset in histogram)

    subgroup_count, fixed = burnside_four(curve, histogram)
    independent_count = generating_function_four(curve, histogram)
    assert subgroup_count == independent_count

    control = projected[:12]
    direct_control_count = sum(
        curve.add(curve.add(curve.add(u, v), w), z) is None
        for u, v, w, z in itertools.combinations_with_replacement(control, 4)
    )
    control_histogram = Counter(control)
    assert direct_control_count == burnside_four(curve, control_histogram)[0]
    assert direct_control_count == generating_function_four(curve, control_histogram)

    all_count = math.comb(len(points) + 3, 4)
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
        "burnside_fixed_counts": fixed,
        "independent_generating_function_count": independent_count,
        "direct_control_points": len(control),
        "direct_control_count": direct_control_count,
        "factor_base_sha256": cell["factor_base_sha256"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify frozen output")
    args = parser.parse_args()
    manifest_bytes = MANIFEST.read_bytes()
    result = {
        "method": "quotient by prime subgroup; S4 Burnside and group-ring counts",
        "manifest_sha256": digest(manifest_bytes),
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "base_source_sha256": hashlib.sha256(BASE_SOURCE.read_bytes()).hexdigest(),
        "cells": [count_cell(cell) for cell in json.loads(manifest_bytes)["cells"]],
    }
    encoded = (json.dumps(result, sort_keys=True, indent=2) + "\n").encode()
    if args.check:
        assert OUTPUT.read_bytes() == encoded, "frozen four-summand counts changed"
    elif OUTPUT.exists():
        assert OUTPUT.read_bytes() == encoded, "refusing to rewrite frozen counts"
    else:
        OUTPUT.write_bytes(encoded)
    for cell in result["cells"]:
        print(cell["n"], cell["k"], cell["mean_subgroup"])


if __name__ == "__main__":
    main()
