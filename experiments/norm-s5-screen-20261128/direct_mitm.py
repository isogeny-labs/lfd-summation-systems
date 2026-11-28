#!/usr/bin/env python3
"""Cold direct pair-table relation finder on the frozen binary-curve queries."""

import argparse
import importlib.util
import itertools
import json
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BASELINE = ROOT / "crossed-s3-solver-20261128"
SOURCE = ROOT / "binary-crossed-s3-witness-20261128" / "run.py"
spec = importlib.util.spec_from_file_location("ec", SOURCE)
ec = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ec)
CASES = ((3, 0, 1, 0), (4, 0, 1, 0), (4, 0, 1, 8), (5, 0, 1, 0))


def negate(point):
    return None if point is None else (point[0], point[1] ^ point[0])


def key(point):
    return (-1, -1) if point is None else point


def find(n, a, b, target, modulus, base):
    field = range(1 << n)
    lifts = {x: tuple((x, y) for y in field
                      if ec.on_curve((x, y), a, b, modulus)) for x in base}
    targets = tuple((target, y) for y in field
                    if ec.on_curve((target, y), a, b, modulus))
    assert targets and all(lifts[x] for x in base)
    table = defaultdict(list)
    additions = 0
    for x, y in itertools.product(base, repeat=2):
        for p, q in itertools.product(lifts[x], lifts[y]):
            summation = ec.add(p, q, a, modulus)
            additions += 1
            table[summation].append((x, y, p, q))
    relations = {}
    for target_point in targets:
        for left_sum, left_rows in table.items():
            right_sum = ec.add(target_point, negate(left_sum), a, modulus)
            additions += 1
            for left, right in itertools.product(left_rows, table.get(right_sum, ())):
                quad = (left[0], left[1], right[0], right[1])
                witness = (*left[2:], *right[2:])
                if quad not in relations or witness < relations[quad][1]:
                    relations[quad] = (target_point, witness)
    output = []
    for quad in sorted(relations):
        target_point, witness = relations[quad]
        summation = None
        for point in witness:
            assert point is not None and ec.on_curve(point, a, b, modulus)
            summation = ec.add(summation, point, a, modulus)
            additions += 1
        assert summation == target_point
        output.append({"x": quad, "target_point": target_point,
                       "witness_points": witness})
    return {"n": n, "a": a, "b": b, "target": target,
            "modulus": modulus, "base": base,
            "target_lifts": len(targets), "pair_table_entries":
            sum(map(len, table.values())), "pair_table_keys": len(table),
            "group_additions_including_verification": additions,
            "relations": output}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", nargs=4, type=int, required=True,
                        metavar=("N", "A", "B", "TARGET"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    case = tuple(args.case)
    assert case in CASES
    rows = json.loads((BASELINE / "manifest.json").read_text())
    row = next(r for r in rows if r["arm"] == "tree" and
               (r["n"], r["a"], r["b"], r["target"]) == case)
    data = find(*case, row["modulus"], row["base"])
    args.output.write_text(json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
