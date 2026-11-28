#!/usr/bin/env python3
"""Exact complete-scan probe accounting from the frozen row counts."""

import argparse
import hashlib
import json
from fractions import Fraction
from math import comb
from pathlib import Path


HERE = Path(__file__).resolve().parent
COUNTS = HERE / "results.json"
OUTPUT = HERE / "scan_cost.json"


def derive():
    source = COUNTS.read_bytes()
    cells = json.loads(source)["cells"]
    result = []
    for cell in cells:
        b, m = cell["signed_base_points"], cell["m"]
        ordinary_probes = comb(b + m - 1, m)
        horner_probes = b**m
        ordinary_rows = cell["plain_distinct_rows"]
        horner_rows = cell["horner_distinct_rows"]
        ratio = Fraction(horner_probes * ordinary_rows,
                         ordinary_probes * horner_rows)
        result.append({
            "n": cell["n"], "m": m, "ell": cell["ell"],
            "ordinary_canonical_probes": ordinary_probes,
            "horner_ordered_probes": horner_probes,
            "ordinary_rows": ordinary_rows, "horner_rows": horner_rows,
            "horner_over_ordinary_probes_per_row_numerator": ratio.numerator,
            "horner_over_ordinary_probes_per_row_denominator": ratio.denominator,
            "horner_over_ordinary_probes_per_row": float(ratio),
        })
    return {"input_results_sha256": hashlib.sha256(source).hexdigest(),
            "scope": "complete enumeration probes per distinct subgroup row",
            "cells": result}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    assert args.write != args.check
    encoded = (json.dumps(derive(), indent=2, sort_keys=True) + "\n").encode()
    if args.write:
        OUTPUT.write_bytes(encoded)
    else:
        assert OUTPUT.read_bytes() == encoded
    for cell in json.loads(encoded)["cells"]:
        print(f"n={cell['n']} m={cell['m']} ell={cell['ell']} "
              f"Horner/ordinary probes per row="
              f"{cell['horner_over_ordinary_probes_per_row']:.6f}")


if __name__ == "__main__":
    main()
