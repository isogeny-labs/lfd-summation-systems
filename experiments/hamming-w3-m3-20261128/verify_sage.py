#!/usr/bin/env sage -python
"""Independent Sage point-law replay of saved Hamming-base witnesses."""

from itertools import combinations
import json
from pathlib import Path

from sage.all import EllipticCurve, GF, PolynomialRing

HERE = Path(__file__).resolve().parent
record = json.loads((HERE / "results.json").read_text())


def integer(element):
    return sum(int(bit) << i for i, bit in enumerate(element.list()))


for cell in record["cells"]:
    n = cell["n"]
    poly = PolynomialRing(GF(2), "z")
    modulus = poly([cell["modulus"] >> i & 1 for i in range(n+1)])
    field = GF(2**n, name="z", modulus=modulus)
    curve = EllipticCurve(field, [1, 0, 0, 0, 1])
    assert curve.cardinality() == cell["group_order"]
    alpha = field(poly([cell["normal_alpha"] >> i & 1 for i in range(n)]))
    conjugates = [alpha**(2**i) for i in range(n)]
    xs = {field(0)}
    for weight in range(1, 4):
        for indices in combinations(range(n), weight):
            xs.add(sum((conjugates[i] for i in indices), field(0)))
    assert len(xs) == cell["abscissas_before_lift"]
    points = []
    for x in xs:
        points.extend(curve.lift_x(x, all=True))
    points.sort(key=lambda p: (integer(p[0]), integer(p[1])))
    assert len(points) == cell["signed_base_points"]
    q = curve(field(poly([cell["subgroup_generator"][0] >> i & 1
                          for i in range(n)])),
              field(poly([cell["subgroup_generator"][1] >> i & 1
                          for i in range(n)])))
    assert cell["subgroup_order"] * q == curve(0)
    for row in cell["targets"]:
        target = curve(0) if row["target"] is None else curve(
            field(poly([row["target"][0] >> i & 1 for i in range(n)])),
            field(poly([row["target"][1] >> i & 1 for i in range(n)])))
        if row["scalar"] is not None:
            assert row["scalar"] * q == target
        if row["planted_indices"] is not None:
            assert sum((points[i] for i in row["planted_indices"]), curve(0)) == target
        if row["witness_indices"] is not None:
            assert sum((points[i] for i in row["witness_indices"]), curve(0)) == target
        assert (row["ordered_triples"] > 0) == (row["witness_indices"] is not None)
    print(f"n={n}: Sage checked order, base, targets and 12 witnesses")
