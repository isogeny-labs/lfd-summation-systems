#!/usr/bin/env python3
"""Audit A4 cold receipts and compare component floors to complete direct queries."""

import hashlib
import json
import statistics
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def digest(value):
    return hashlib.sha256(value).hexdigest()


def main():
    rows = json.loads((HERE / "runs-cold.json").read_text())
    assert len(rows) == 270
    manifest = {(r["n"], r["a"], r["b"], r["target"], r["arm"]): r
                for r in json.loads((HERE / "manifest.json").read_text())}
    sage = {(r["n"], r["a"], r["b"], r["target"]): r
            for r in json.loads((HERE / "sage-replay.json").read_text())}
    gb = {(r["n"], r["a"], r["b"], r["target"]): r
          for r in json.loads((HERE / "analysis-gb.json").read_text())["cases"]}
    grouped = defaultdict(list)
    for row in rows:
        assert row["status"] == "completed" and row["returncode"] == 0
        assert row["timeout_s"] == 20
        assert row["stdout_sha256"] == digest(b"")
        assert row["stderr_sha256"] == digest(b"")
        assert row["command"][2:4] == ["--arm", row["arm"]]
        path = HERE / row["output"]
        assert path.is_file() and digest(path.read_bytes()) == row["output_sha256"]
        case = (row["n"], row["a"], row["b"], row["target"])
        if row["arm"] == "direct":
            data = json.loads(path.read_text())
            reference = sage[case]
            assert data["base"] == reference["base"]
            assert data["modulus"] == reference["modulus"]
            tuples = [r["x"] for r in data["relations"]]
            assert tuples == sorted(tuples)
            assert len(tuples) == len(set(map(tuple, tuples)))
            assert len(tuples) == reference["relations"]
            tuple_hash = digest(json.dumps(tuples, separators=(",", ":")).encode())
            assert tuple_hash == reference["tuple_sha256"]
        else:
            assert row["output_sha256"] == manifest[(*case, row["arm"])]["sha256"]
        grouped[(*case, row["arm"])].append(row)
    assert len(grouped) == 27
    cases = []
    for case in sorted(sage):
        summaries = {}
        for arm in ("tree", "crossed", "direct"):
            reps = grouped[(*case, arm)]
            assert sorted(r["repetition"] for r in reps) == list(range(10))
            assert len({r["output_sha256"] for r in reps}) == 1
            summaries[arm] = {
                "median_wall_s": statistics.median(r["wall_s"] for r in reps),
                "median_child_cpu_s": statistics.median(r["child_cpu_s"] for r in reps),
                "wall_s": [r["wall_s"] for r in reps],
                "child_cpu_s": [r["child_cpu_s"] for r in reps],
                "output_sha256": reps[0]["output_sha256"]}
        gb_case = gb[case]
        assert gb_case["relations"] == sage[case]["relations"]
        tree_floor = summaries["tree"]["median_wall_s"] + \
            gb_case["arms"]["tree"]["median_wall_s"]
        crossed_floor = summaries["crossed"]["median_wall_s"] + \
            gb_case["arms"]["crossed"]["median_wall_s"]
        direct_wall = summaries["direct"]["median_wall_s"]
        tree_cpu_floor = summaries["tree"]["median_child_cpu_s"] + \
            gb_case["arms"]["tree"]["median_child_cpu_s"]
        crossed_cpu_floor = summaries["crossed"]["median_child_cpu_s"] + \
            gb_case["arms"]["crossed"]["median_child_cpu_s"]
        direct_cpu = summaries["direct"]["median_child_cpu_s"]
        cases.append({"n": case[0], "a": case[1], "b": case[2],
                      "target": case[3], "relations": sage[case]["relations"],
                      "tuple_sha256": sage[case]["tuple_sha256"],
                      "arms": summaries,
                      "tree_derived_setup_plus_gb_wall_s": tree_floor,
                      "crossed_derived_setup_plus_gb_wall_s": crossed_floor,
                      "tree_derived_setup_plus_gb_cpu_s": tree_cpu_floor,
                      "crossed_derived_setup_plus_gb_cpu_s": crossed_cpu_floor,
                      "tree_floor_over_complete_direct": tree_floor/direct_wall,
                      "crossed_floor_over_complete_direct": crossed_floor/direct_wall,
                      "tree_cpu_floor_over_complete_direct":
                      tree_cpu_floor/direct_cpu,
                      "crossed_cpu_floor_over_complete_direct":
                      crossed_cpu_floor/direct_cpu})
    result = {"scope": "nine identical targets and bases; direct is complete relation query; algebraic setup-plus-GB sums are derived component floors, not extracted query times",
              "verified_cold_runs": len(rows), "cases": cases,
              "crossed_floor_loses_cases": sum(
                  r["crossed_floor_over_complete_direct"] > 1 for r in cases)}
    (HERE / "analysis-cold.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"verified_cold_runs": len(rows),
                      "crossed_floor_loses_cases":
                      result["crossed_floor_loses_cases"],
                      "cases": [
        {"n": c["n"], "a": c["a"], "target": c["target"],
         "direct_s": round(c["arms"]["direct"]["median_wall_s"], 4),
         "crossed_floor_s": round(c["crossed_derived_setup_plus_gb_wall_s"], 4),
         "ratio": round(c["crossed_floor_over_complete_direct"], 2),
         "cpu_ratio": round(c["crossed_cpu_floor_over_complete_direct"], 2)}
        for c in cases]}, indent=2))


if __name__ == "__main__":
    main()
