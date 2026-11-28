#!/usr/bin/env python3
"""Verify cold pair-table outputs against independent Sage tuple hashes."""

import hashlib
import json
import statistics
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASELINE = HERE.parent / "crossed-s3-solver-20261128"


def digest(value):
    return hashlib.sha256(value).hexdigest()


def main():
    rows = json.loads((HERE / "mitm-runs.json").read_text())
    assert len(rows) == 40
    independent = {(r["n"], r["a"], r["b"], r["target"]): r
                   for r in json.loads((BASELINE / "sage-replay.json").read_text())}
    grouped = defaultdict(list)
    for row in rows:
        assert row["status"] == "completed" and row["returncode"] == 0
        assert row["timeout_s"] == 20
        assert row["stdout_sha256"] == digest(b"")
        assert row["stderr_sha256"] == digest(b"")
        path = HERE / row["output"]
        assert path.is_file() and digest(path.read_bytes()) == row["output_sha256"]
        case = (row["n"], row["a"], row["b"], row["target"])
        data = json.loads(path.read_text())
        reference = independent[case]
        assert data["base"] == reference["base"]
        assert data["modulus"] == reference["modulus"]
        assert len(data["relations"]) == reference["relations"]
        tuples = [entry["x"] for entry in data["relations"]]
        assert tuples == sorted(tuples) and len(tuples) == len(set(map(tuple, tuples)))
        tuple_hash = digest(json.dumps(tuples, separators=(",", ":")).encode())
        assert tuple_hash == reference["tuple_sha256"]
        grouped[case].append({**row, "tuple_sha256": tuple_hash,
                              "relations": len(tuples),
                              "group_additions_including_verification":
                              data["group_additions_including_verification"]})
    assert len(grouped) == 4
    setup = json.loads((HERE / "analysis-setup.json").read_text())
    cases = []
    for case, reps in sorted(grouped.items()):
        assert sorted(r["repetition"] for r in reps) == list(range(10))
        assert len({r["output_sha256"] for r in reps}) == 1
        wall = statistics.median(r["wall_s"] for r in reps)
        cpu = statistics.median(r["child_cpu_s"] for r in reps)
        comparisons = [r for r in setup["matched_comparisons"] if
                       (r["n"], r["a"], r["b"], r["target"]) == case]
        cases.append({"n": case[0], "a": case[1], "b": case[2],
                      "target": case[3], "relations": reps[0]["relations"],
                      "tuple_sha256": reps[0]["tuple_sha256"],
                      "output_sha256": reps[0]["output_sha256"],
                      "group_additions_including_verification":
                      reps[0]["group_additions_including_verification"],
                      "median_wall_s": wall, "median_child_cpu_s": cpu,
                      "wall_s": [r["wall_s"] for r in reps],
                      "child_cpu_s": [r["child_cpu_s"] for r in reps],
                      "algebraic_setup_plus_gb_over_complete_mitm": [
                          {"candidate": c["candidate"],
                           "lower_bound_ratio":
                           c["candidate_derived_setup_plus_gb_wall_s"] / wall}
                          for c in comparisons]})
    result = {"scope": "cold direct pair table with all signed witnesses, supplied factor base; algebraic ratios are lower bounds from setup plus GB only",
              "verified_runs": len(rows), "cases": cases}
    (HERE / "analysis-mitm.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"verified_runs": len(rows), "cases": [
        {"n": c["n"], "target": c["target"],
         "relations": c["relations"],
         "mitm_wall_s": round(c["median_wall_s"], 4),
         "algebraic_lower_bound_ratios": [
             {"candidate": x["candidate"],
              "ratio": round(x["lower_bound_ratio"], 2)}
             for x in c["algebraic_setup_plus_gb_over_complete_mitm"]]}
        for c in cases]}, indent=2))


if __name__ == "__main__":
    main()
