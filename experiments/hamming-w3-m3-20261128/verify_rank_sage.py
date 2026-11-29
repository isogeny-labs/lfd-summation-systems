#!/usr/bin/env sage -python
"""Independent Sage ranks for the saved projected coefficient rows."""

import hashlib
import json
from pathlib import Path

from sage.all import GF, matrix

HERE = Path(__file__).resolve().parent


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sage_rank(rows, columns, prime):
    mat = matrix(GF(prime), len(rows), columns, sparse=True)
    for i, row in enumerate(rows):
        for j, value in row:
            mat[i, j] = value
    return int(mat.rank())


def main():
    summary = json.loads((HERE / "rank_results.json").read_text())
    verified = []
    for cell in summary["cells"]:
        n, prime = cell["n"], cell["r"]
        sparse_path = HERE / f"rank_rows_n{n}.json"
        assert sha256(sparse_path) == cell["sparse_rows_sha256"]
        saved = json.loads(sparse_path.read_text())
        assert saved["r"] == prime and saved["source_rows_sha256"] == cell["source_rows_sha256"]
        assert sha256(HERE / f"full_rows_n{n}.txt") == cell["source_rows_sha256"]
        for arm in ("signed", "frobenius"):
            expected = cell[arm]
            columns = expected["columns"]
            assert len(saved[f"{arm}_columns"]) == columns
            rows = saved["rows"]
            assert len(rows) == expected["rows"]
            actual = sage_rank([entry[arm] for entry in rows], columns, prime)
            assert actual == expected["pooled_rank"], (n, arm, "pooled", actual)
            for kind, group in expected["strata"].items():
                indexes = {item["target_index"] for item in expected["targets"] if item["kind"] == kind}
                selected = [entry[arm] for entry in rows if entry["target_index"] in indexes]
                actual = sage_rank(selected, columns, prime)
                assert actual == group["rank"], (n, arm, kind, actual)
            for target in expected["targets"]:
                selected = [entry[arm] for entry in rows if entry["target_index"] == target["target_index"]]
                actual = sage_rank(selected, columns, prime)
                assert actual == target["rank"], (n, arm, target["target_index"], actual)
            verified.append({"n": n, "arm": arm, "targets": len(expected["targets"]),
                             "pooled_rank": expected["pooled_rank"]})
            print(n, arm, "verified", flush=True)
    result = {"schema": "hamming-w3-rank-sage-verification.v1",
              "rank_results_sha256": sha256(HERE / "rank_results.json"),
              "verified": verified}
    (HERE / "rank_sage_verification.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
