#!/usr/bin/env python3
"""Audit raw serial GB rows without promoting censored observations."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "curve25519-torus-five-solver-20261128"
ROUND = re.compile(r"^\s*(\d+)\s+\d+\s+\d+\s+(\d+)\s+x\s+(\d+)\s+")
ORDER = ("torus_direct", "torus_circuit", "random_direct")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    session = json.loads((HERE / "session.json").read_text())
    manifest_path = SOURCE / "manifest.json"
    assert digest(manifest_path) == session["source_manifest_sha256"]
    assert digest(HERE / "PROTOCOL.md") == session["protocol_sha256"]
    assert digest(HERE / "run.py") == session["runner_sha256"]
    manifest = json.loads(manifest_path.read_text())
    expected = {(v["kind"], v["branch"]): v for v in manifest["systems"]}
    assert len(expected) == 12
    rows = [json.loads(s) for s in (HERE / "runs.jsonl").read_text().splitlines()] if (HERE / "runs.jsonl").exists() else []
    observed = {}
    for row in rows:
        key = (row["kind"], row["branch"])
        assert key in expected and key not in observed
        assert row["input_sha256"] == expected[key]["sha256"]
        assert digest(SOURCE / expected[key]["file"]) == row["input_sha256"]
        assert row["preflight"]["qualified"]
        assert row["command"][-8:] == ["-g", "2", "-c", "0", "-v", "2", "-t", "1"]
        for label in ("stdout", "stderr", "output"):
            path = row[label]
            if path is None:
                assert row[label + "_sha256"] is None
            else:
                assert digest(HERE / path) == row[label + "_sha256"]
        log = (HERE / row["stderr"]).read_text() if row["stderr"] else ""
        rounds = [tuple(map(int, match.groups())) for line in log.splitlines()
                  if (match := ROUND.match(line))]
        parsed = {
            "status": row["status"], "wall_seconds": row["wall_seconds"],
            "child_cpu_seconds": row["child_user_seconds"]+row["child_system_seconds"],
            "f4_rounds_observed": len(rounds),
            "max_f4_degree_observed": max((d for d, _, _ in rounds), default=None),
            "matrix_cells_observed": sum(r*c for _, r, c in rounds),
        }
        if row["status"] == "completed":
            assert row["returncode"] == 0
            assert "#invalid equations               0" in log
            assert row["output"] is not None
            output = (HERE / row["output"]).read_text()
            basis = re.search(r"#length of basis:\s+(\d+)", output)
            assert basis is not None
            parsed["basis_elements"] = int(basis.group(1))
            parsed["exact_max_f4_degree"] = parsed["max_f4_degree_observed"]
        elif row["status"] == "censored_timeout":
            assert row["wall_seconds"] >= session["timeout_seconds"]-1
        else:
            assert row["status"] == "solver_error"
        observed[key] = parsed
    result = {
        "schema": "curve25519-torus-five-gb-audit/v1",
        "session_sha256": digest(HERE / "session.json"),
        "runs_sha256": digest(HERE / "runs.jsonl") if rows else None,
        "observed_rows": len(rows),
        "unrun": [{"kind": k, "branch": b} for k in ORDER for b in range(4)
                  if (k, b) not in observed],
        "arms": {k: [{"branch": b, **observed[(k, b)]} if (k, b) in observed
                     else {"branch": b, "status": "unrun"} for b in range(4)] for k in ORDER},
        "qualification": "Exact F4 degree only for completed rows; no total IC runtime claim",
    }
    (HERE / "audit.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"observed": len(rows), "unrun": len(result["unrun"]),
                      "completed": sum(v["status"] == "completed" for v in observed.values()),
                      "censored": sum(v["status"] == "censored_timeout" for v in observed.values())}))


if __name__ == "__main__":
    main()
