#!/usr/bin/env python3
"""Independent Python field/group enumeration of every saved native row."""

from collections import defaultdict
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from csd.ic_dreg import BinaryCurve  # noqa: E402
from screen import base_points, field_and_basis  # noqa: E402


def replay(cell):
    n = cell["n"]
    field, modulus, alpha, conjugates = field_and_basis(n)
    assert modulus == cell["modulus"] and alpha == cell["normal_alpha"]
    curve = BinaryCurve(field, 0, 1)
    points, _ = base_points(n, curve, conjugates)
    pairs = defaultdict(list)
    for j, point in enumerate(points):
        for k in range(j, len(points)):
            pairs[curve.add(point, points[k])].append((j, k))
    lines = []
    for target_index, row in enumerate(cell["targets"]):
        target = None if row["target"] is None else tuple(row["target"])
        count = 0
        for i, point in enumerate(points):
            complement = curve.add(target, curve.neg(point))
            for j, k in pairs.get(complement, ()):
                if j < i:
                    continue
                assert curve.add(point, curve.add(points[j], points[k])) == target
                lines.append(f"{target_index} {i} {j} {k}\n")
                count += 1
        assert count == row["unordered_point_triples"], (n, target_index, count)
    raw = "".join(lines).encode()
    native_path = HERE / f"full_rows_n{n}.txt"
    assert native_path.read_bytes() == raw, f"native/Python row mismatch at n={n}"
    return {"n": n, "rows": len(lines), "sha256": hashlib.sha256(raw).hexdigest()}


def main():
    data = json.loads((HERE / "results.json").read_text())
    for cell in data["cells"]:
        print(json.dumps(replay(cell)))


if __name__ == "__main__":
    main()
