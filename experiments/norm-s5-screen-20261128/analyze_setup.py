#!/usr/bin/env python3
"""Verify cold input-generation receipts and derive setup-plus-GB estimates."""

import hashlib
import json
import statistics
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    rows = json.loads((HERE / "setup-runs.json").read_text())
    assert len(rows) == 110
    grouped = defaultdict(list)
    for row in rows:
        assert row["status"] == "completed" and row["returncode"] == 0
        assert row["generated_sha256"] == row["frozen_sha256"]
        assert row["stdout_sha256"] == hashlib.sha256(b"").hexdigest()
        assert row["stderr_sha256"] == hashlib.sha256(b"").hexdigest()
        assert row["timeout_s"] == 20
        frozen = HERE.parent / row["frozen_input"]
        assert frozen.is_file() and digest(frozen) == row["frozen_sha256"]
        assert row["command"][2:4] == ["--candidate", row["arm"]]
        grouped[(row["n"], row["a"], row["b"], row["target"],
                 row["arm"])].append(row)
    assert len(grouped) == 11
    gb = json.loads((HERE / "analysis.json").read_text())["panels"]
    cases = []
    for key, group in sorted(grouped.items()):
        assert sorted(row["repetition"] for row in group) == list(range(10))
        n, a, b, target, arm = key
        setup_wall = statistics.median(row["wall_s"] for row in group)
        setup_cpu = statistics.median(row["child_cpu_s"] for row in group)
        if arm == "tree":
            panel = gb["onewitness"]
        else:
            panel = gb[arm]
        matched = next(c for c in panel["cases"] if
                       (c["n"], c["a"], c["b"], c["target"]) ==
                       (n, a, b, target))
        gb_arm = matched["arms"][arm]
        cases.append({"n": n, "a": a, "b": b, "target": target,
                      "arm": arm, "runs": len(group),
                      "median_setup_wall_s": setup_wall,
                      "median_setup_cpu_s": setup_cpu,
                      "median_gb_wall_s": gb_arm["median_wall_s"],
                      "median_gb_cpu_s": gb_arm["median_child_cpu_s"],
                      "derived_setup_plus_gb_wall_s":
                      setup_wall + gb_arm["median_wall_s"],
                      "derived_setup_plus_gb_cpu_s":
                      setup_cpu + gb_arm["median_child_cpu_s"]})
    by_key = {(c["n"], c["a"], c["b"], c["target"], c["arm"]): c
              for c in cases}
    comparisons = []
    for candidate in ("onewitness", "reciprocal"):
        for panel_case in gb[candidate]["cases"]:
            key = (panel_case["n"], panel_case["a"], panel_case["b"],
                   panel_case["target"])
            tree_setup = by_key[(*key, "tree")]
            trial_setup = by_key[(*key, candidate)]
            tree_gb = panel_case["arms"]["tree"]
            trial_gb = panel_case["arms"][candidate]
            tree_total = (tree_setup["median_setup_wall_s"] +
                          tree_gb["median_wall_s"])
            trial_total = (trial_setup["median_setup_wall_s"] +
                           trial_gb["median_wall_s"])
            comparisons.append({"n": key[0], "a": key[1], "b": key[2],
                                "target": key[3], "candidate": candidate,
                                "tree_derived_setup_plus_gb_wall_s": tree_total,
                                "candidate_derived_setup_plus_gb_wall_s":
                                trial_total,
                                "candidate_over_tree": trial_total/tree_total})
    result = {"scope": "supplied factor base; equation generation and GB only; sums of separately measured medians are derived, not full queries",
              "verified_setup_runs": len(rows), "cases": cases,
              "matched_comparisons": comparisons}
    (HERE / "analysis-setup.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"verified_setup_runs": len(rows),
                      "matched_comparisons": [
        {"n": c["n"], "target": c["target"],
         "candidate": c["candidate"],
         "tree_s": round(c["tree_derived_setup_plus_gb_wall_s"], 4),
         "candidate_s": round(c["candidate_derived_setup_plus_gb_wall_s"], 4),
         "ratio": round(c["candidate_over_tree"], 3)}
        for c in comparisons]}, indent=2))


if __name__ == "__main__":
    main()
