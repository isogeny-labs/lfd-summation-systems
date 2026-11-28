#!/usr/bin/env python3
"""Verify custody and summarize the three frozen paired GB-stage panels."""

import hashlib
import json
import re
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROUND = re.compile(r"^\s*(\d+)\s+\d+\s+\d+\s+(\d+)\s+x\s+(\d+)\s+")
PANELS = {"norm": 24, "onewitness": 24, "reciprocal": 18}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse(row):
    for key in ("stdout", "stderr", "output"):
        relative = row[key]
        assert relative is not None, (row, key)
        path = HERE / relative
        assert path.is_file(), path
        assert digest(path) == row[f"{key}_sha256"], path
    source = HERE.parent / row["input"]
    assert source.is_file() and digest(source) == row["input_sha256"]
    assert row["status"] == "completed" and row["returncode"] == 0
    assert row["msolve_version"] == "0.11.0"
    assert row["command"][row["command"].index("-g"):] == [
        "-g", "2", "-c", "0", "-t", "1", "--random-seed", "12345"]
    assert row["timeout_s"] == 20 and row["stage"] == "groebner_basis_only"
    log = (HERE / row["stderr"]).read_text()
    assert "#invalid equations               0" in log
    rounds = [tuple(map(int, match.groups())) for line in log.splitlines()
              if (match := ROUND.match(line))]
    assert rounds
    basis = re.search(r"#length of basis:\s+(\d+)",
                      (HERE / row["output"]).read_text())
    assert basis is not None
    return {"max_f4_degree": max(degree for degree, _, _ in rounds),
            "f4_rounds": len(rounds),
            "cumulative_matrix_cells": sum(rows*cols for _, rows, cols in rounds),
            "largest_matrix_cells": max(rows*cols for _, rows, cols in rounds),
            "basis_elements": int(basis.group(1)),
            "rows_reduced": int(re.search(r"#rows reduced\s+(\d+)", log).group(1)),
            "zero_reductions": int(re.search(r"#zero reductions\s+(\d+)", log).group(1))}


def main():
    panels = {}
    for candidate, expected_count in PANELS.items():
        path = HERE / ("runs.json" if candidate == "norm"
                       else f"runs-{candidate}.json")
        records = json.loads(path.read_text())
        assert len(records) == expected_count
        grouped = {}
        for row in records:
            assert row["arm"] in ("tree", candidate)
            key = (row["n"], row["a"], row["b"], row["target"])
            grouped.setdefault(key, {}).setdefault(row["arm"], []).append(
                {**row, **parse(row)})
        assert len(grouped) == expected_count // 6
        cases = []
        for key, arms in sorted(grouped.items()):
            assert set(arms) == {"tree", candidate}
            summary = {}
            for arm, repetitions in arms.items():
                assert sorted(row["repetition"] for row in repetitions) == [0, 1, 2]
                keys = ("max_f4_degree", "f4_rounds",
                        "cumulative_matrix_cells", "largest_matrix_cells",
                        "basis_elements", "rows_reduced", "zero_reductions")
                assert all(tuple(row[k] for k in keys) ==
                           tuple(repetitions[0][k] for k in keys)
                           for row in repetitions)
                summary[arm] = {k: repetitions[0][k] for k in keys}
                summary[arm].update({
                    "median_wall_s": statistics.median(row["wall_s"]
                                                        for row in repetitions),
                    "median_child_cpu_s": statistics.median(row["child_cpu_s"]
                                                             for row in repetitions),
                    "wall_s": [row["wall_s"] for row in repetitions],
                    "child_cpu_s": [row["child_cpu_s"] for row in repetitions],
                    "input_sha256": repetitions[0]["input_sha256"]})
                assert all(row["input_sha256"] == summary[arm]["input_sha256"]
                           for row in repetitions)
            tree, trial = summary["tree"], summary[candidate]
            cases.append({"n": key[0], "a": key[1], "b": key[2],
                          "target": key[3], "arms": summary,
                          "candidate_over_tree_wall": trial["median_wall_s"] /
                          tree["median_wall_s"],
                          "candidate_over_tree_cpu": trial["median_child_cpu_s"] /
                          tree["median_child_cpu_s"],
                          "candidate_over_tree_matrix_cells":
                          trial["cumulative_matrix_cells"] /
                          tree["cumulative_matrix_cells"]})
        panels[candidate] = {"run_count": len(records), "cases": cases}
    result = {"scope": "GB stage only; input generation, extraction, failures, and verification excluded",
              "panels": panels, "verified_runs": sum(x["run_count"] for x in panels.values())}
    (HERE / "analysis.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({candidate: [
        {"n": case["n"], "target": case["target"],
         "wall_ratio": round(case["candidate_over_tree_wall"], 3),
         "cpu_ratio": round(case["candidate_over_tree_cpu"], 3),
         "matrix_ratio": round(case["candidate_over_tree_matrix_cells"], 3),
         "f4_degree": (case["arms"]["tree"]["max_f4_degree"],
                       case["arms"][candidate]["max_f4_degree"])}
        for case in panel["cases"]]
        for candidate, panel in panels.items()}, indent=2))


if __name__ == "__main__":
    main()
