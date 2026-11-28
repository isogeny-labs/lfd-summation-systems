#!/usr/bin/env python3
"""Paired target accounting for the frozen S3 SAT run."""

import argparse
import hashlib
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "results.json"
OUTPUT = HERE / "analysis.json"


def summarize(records, seed):
    by_target = {}
    for record in records:
        by_target.setdefault(record["target_index"], {})[record["arm"]] = record
    pairs = [by_target[index] for index in sorted(by_target)]
    assert all(set(pair) == {"ordinary", "horner"} for pair in pairs)
    totals = {}
    for arm in ("ordinary", "horner"):
        selected = [pair[arm] for pair in pairs]
        totals[arm] = {
            "targets": len(selected),
            "complete": sum(r["status"] == "complete" for r in selected),
            "censored_or_capped": sum(r["status"] != "complete" for r in selected),
            "verified_rows": sum(r["verified_rows"] for r in selected),
            "models": sum(r["models"] for r in selected),
            "cpu_s": sum(r["cpu_s"] for r in selected),
            "wall_s": sum(r["wall_s"] for r in selected),
            "conflicts": sum(r["conflicts"] for r in selected),
        }
    ordinary, horner = totals["ordinary"], totals["horner"]
    assert ordinary["verified_rows"] and horner["verified_rows"]
    ratio = (horner["cpu_s"] / horner["verified_rows"]
             / (ordinary["cpu_s"] / ordinary["verified_rows"]))
    rng = random.Random(seed)
    bootstrap = []
    zero_denominator = 0
    for _ in range(10000):
        draw = [pairs[rng.randrange(len(pairs))] for _ in pairs]
        o_rows = sum(p["ordinary"]["verified_rows"] for p in draw)
        h_rows = sum(p["horner"]["verified_rows"] for p in draw)
        if not o_rows or not h_rows:
            zero_denominator += 1
            continue
        o_cpu = sum(p["ordinary"]["cpu_s"] for p in draw)
        h_cpu = sum(p["horner"]["cpu_s"] for p in draw)
        bootstrap.append((h_cpu / h_rows) / (o_cpu / o_rows))
    bootstrap.sort()
    interval = [bootstrap[int(0.025 * len(bootstrap))],
                bootstrap[int(0.975 * len(bootstrap))]]
    return {"ordinary": ordinary, "horner": horner,
            "cpu_per_row_ratio_horner_over_ordinary": ratio,
            "paired_bootstrap_95pct": interval,
            "bootstrap_zero_denominator_draws": zero_denominator}


def derive():
    source = SOURCE.read_bytes()
    data = json.loads(source)
    cells = []
    for cell in data["cells"]:
        groups = {}
        for stratum in ("random", "planted"):
            records = [r for r in cell["records"] if r["stratum"] == stratum]
            groups[stratum] = summarize(records, 20261128 + cell["n"]
                                        + (0 if stratum == "random" else 1000))
            controls = [r for r in cell["controls"] if r["stratum"] == stratum]
            groups[stratum]["control_wall_s"] = {
                "ordinary_direct": sum(r["direct"]["ordinary"]["wall_s"] for r in controls),
                "horner_direct": sum(r["direct"]["horner"]["wall_s"] for r in controls),
                "bsgs": sum(r["bsgs"]["wall_s"] for r in controls),
            }
        cells.append({"n": cell["n"], "ell": cell["ell"],
                      "base_setup_wall_s": cell["base_setup_wall_s"],
                      "direct_index_validation_wall_s": cell["direct_index_setup_wall_s"],
                      "strata": groups})
    return {"source_results_sha256": hashlib.sha256(source).hexdigest(),
            "cells": cells}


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
        for stratum, result in cell["strata"].items():
            print(cell["n"], stratum, result["cpu_per_row_ratio_horner_over_ordinary"],
                  result["paired_bootstrap_95pct"])


if __name__ == "__main__":
    main()
