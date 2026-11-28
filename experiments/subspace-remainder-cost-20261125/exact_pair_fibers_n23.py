"""Exhaust the unordered pair-sum fibers on the frozen (n,k)=(23,11) cell."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from csd.gf2_ghs import GF2n  # noqa: E402
from csd.ic_dreg import BinaryCurve  # noqa: E402
from exact_subgroup_yield import digest, factor_base  # noqa: E402

MANIFEST = HERE / "m3_manifest.json"
OUTPUT = HERE / "exact_pair_fibers_n23.json"
BASE_SOURCE = HERE / "exact_subgroup_yield.py"


def point_json(point):
    return None if point is None else list(point)


def direct_fiber(curve: BinaryCurve, points: list, index: dict, target) -> int:
    """Independent lookup of unordered pairs with the specified sum."""
    count = 0
    for i, point in enumerate(points):
        complement = curve.add(target, curve.neg(point))
        j = index.get(complement)
        if j is not None and j >= i:
            count += 1
    return count


def calculate() -> dict:
    manifest_bytes = MANIFEST.read_bytes()
    cells = json.loads(manifest_bytes)["cells"]
    cell = next(c for c in cells if (c["n"], c["k"]) == (23, 11))
    curve = BinaryCurve(GF2n(cell["n"], cell["modulus"]), 0, cell["b"])
    points = factor_base(curve, cell["k"])
    assert len(points) == cell["factor_base_points"]
    assert digest(json.dumps(points, separators=(",", ":")).encode()) == cell[
        "factor_base_sha256"
    ]
    assert len(points) == len(set(points))

    fibers = Counter(
        curve.add(points[i], points[j])
        for i in range(len(points))
        for j in range(i, len(points))
    )
    pair_count = math.comb(len(points) + 1, 2)
    assert sum(fibers.values()) == pair_count
    assert all(fibers[target] == fibers[curve.neg(target)] for target in fibers)

    two_torsion = sum(curve.neg(point) == point for point in points)
    assert fibers[None] == (len(points) - two_torsion) // 2 + two_torsion
    nonidentity = Counter(count for target, count in fibers.items() if target is not None)
    top = sorted(
        ((target, count) for target, count in fibers.items() if target is not None),
        key=lambda item: (-item[1], item[0]),
    )[:10]
    index = {point: i for i, point in enumerate(points)}
    for target, count in [(None, fibers[None]), *top]:
        assert direct_fiber(curve, points, index, target) == count

    return {
        "n": cell["n"],
        "k": cell["k"],
        "B": len(points),
        "N": cell["order"],
        "pair_multisets": pair_count,
        "distinct_pair_sums": len(fibers),
        "identity_fiber_count": fibers[None],
        "factor_base_two_torsion_points": two_torsion,
        "nonidentity_fiber_histogram": dict(sorted(nonidentity.items())),
        "nonidentity_max_fiber": max(nonidentity),
        "nonidentity_sums_with_at_least_two_pairs": sum(
            number for size, number in nonidentity.items() if size >= 2
        ),
        "nonidentity_equal_sum_pair_collisions": sum(
            math.comb(size, 2) * number for size, number in nonidentity.items()
        ),
        "top_nonidentity_fibers": [
            {"sum": point_json(target), "representations": count}
            for target, count in top
        ],
        "direct_lookup_checks": 1 + len(top),
        "full_group_mean_pair_representations": round(pair_count / cell["order"], 9),
        "factor_base_sha256": cell["factor_base_sha256"],
        "manifest_sha256": digest(manifest_bytes),
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "base_source_sha256": hashlib.sha256(BASE_SOURCE.read_bytes()).hexdigest(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify frozen output")
    args = parser.parse_args()
    encoded = (json.dumps(calculate(), sort_keys=True, indent=2) + "\n").encode()
    if args.check:
        assert OUTPUT.read_bytes() == encoded, "frozen pair fibers changed"
    elif OUTPUT.exists():
        assert OUTPUT.read_bytes() == encoded, "refusing to rewrite frozen pair fibers"
    else:
        OUTPUT.write_bytes(encoded)
    print("Exact n=23 pair fibers verified")


if __name__ == "__main__":
    main()
