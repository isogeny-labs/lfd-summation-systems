#!/usr/bin/env python3
"""Recheck the frozen N12--N40 prefix and reviewed N41--N49 local evidence.

This performs no Lean execution and makes no hosted-build attestation.
An output is written only on explicit request, and existing files are never
overwritten. The historical N40 verifier and inventory remain unchanged.
Replay time and the interpreter's descriptive version string are recorded
separately from the exact frozen source, command and proof evidence.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys

import verify_successor_local_qualification as prior_verifier


BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[1]
require = prior_verifier.require
sha = prior_verifier.sha
lean_code = prior_verifier.lean_code
parse_axioms = prior_verifier.parse_axioms
ALLOWED = prior_verifier.ALLOWED
PROHIBITED = prior_verifier.PROHIBITED
MANIFEST_SHA = prior_verifier.MANIFEST_SHA
MATHLIB_REV = prior_verifier.MATHLIB_REV
PRIOR_SHA = "d98a28b5edbb51dc591f19e9644d9759885d4d45aaebaa5520c8c55d61feb145"
PRIOR_VERIFIER_SHA = "33c277107d798e73512e05433bf41fac11d35fcbda737aadb6c850fd7767efce"
QUALIFICATION_CWD = "/workspace/scratch/0fa0dde44471/lfd-summation-systems/formal"
AUTHORS = {
    41: "/root/runtime_restore", 42: "/root/interchange_proof",
    43: "/root/interchange_review", 44: "/root/interchange_proof",
    45: "/root/runtime_restore", 46: "/root/interchange_review",
    47: "/root/interchange_proof", 48: "/root", 49: "/root/runtime_restore",
}


def verify() -> dict:
    prior_path = BASE / "successor-local-qualification-n40.json"
    prior_bytes = prior_path.read_bytes()
    require(sha(prior_bytes) == PRIOR_SHA, "Frozen N40 inventory differs")
    require(sha(Path(prior_verifier.__file__).read_bytes()) == PRIOR_VERIFIER_SHA,
            "Historical N40 verifier differs")
    prior = json.loads(prior_bytes)
    replay = prior_verifier.verify()
    def stable(report: dict) -> dict:
        result = {k: v for k, v in report.items() if k != "inspected_utc"}
        result["read_only_verifier"] = {
            k: v for k, v in report["read_only_verifier"].items() if k != "python"
        }
        return result

    require(stable(prior) == stable(replay), "Frozen N12--N40 replay differs")
    verified = dict(replay["all_verified_file_sha256"])
    referenced = replay["receipt_referenced_evidence_hashes_rechecked"]

    def read(path: Path, expected: str | None = None) -> bytes:
        data = path.read_bytes()
        observed = sha(data)
        require(expected is None or observed == expected, f"Digest mismatch: {path}")
        verified[str(path.relative_to(ROOT))] = observed
        return data

    read(prior_path, PRIOR_SHA)
    for filename in (
        "SUCCESSOR_LOCAL_QUALIFICATION_N40_INDEPENDENT_REVIEW.md",
        "successor-local-qualification-n40-review-receipt.json",
    ):
        read(BASE / filename)
    prefix_review = json.loads((BASE / "successor-local-qualification-n40-review-receipt.json").read_text())
    for relative, digest in prefix_review.get("evidence_sha256", {}).items():
        read(ROOT / relative, digest)
        referenced += 1

    components = list(prior["components"])
    all_names = [name for component in components for name in component["audited_declaration_names"]]
    for number in range(41, 50):
        directories = list(BASE.glob(f"n{number}-*"))
        require(len(directories) == 1, f"Ambiguous component N{number}")
        directory = directories[0]
        summary_path = directory / "summary.json"
        summary = json.loads(read(summary_path))
        source = read(ROOT / summary["source_path"], summary["source_sha256"])
        blob = hashlib.sha1(b"blob " + str(len(source)).encode() + b"\0" + source).hexdigest()
        require(blob == summary["source_git_blob_sha1"], f"Blob mismatch: N{number}")
        code = lean_code(source.decode())
        require(PROHIBITED.search(code) is None, f"Prohibited source construct: N{number}")
        require(re.search(r"set_option\s+(?:maxHeartbeats|maxRecDepth|autoImplicit|synthInstance\.maxHeartbeats)", code)
                is None, f"Unapproved option override: N{number}")
        require(summary["exit_code"] == 0 and "4.19.0" in summary["lean_version"],
                f"Compiler qualification differs: N{number}")
        relative_source = str(Path(summary["source_path"]).relative_to("formal"))
        expected_artifact = str(Path(".lake/build/lib/lean") / Path(relative_source).with_suffix(".olean"))
        require(summary["command"] == ["lake", "env", "lean", "-o", expected_artifact, relative_source],
                f"Qualified command does not match source/artifact: N{number}")
        require(summary["working_directory"] == QUALIFICATION_CWD,
                f"Historical qualification working directory differs: N{number}")
        require(summary["mathlib_revision"] == MATHLIB_REV
                and summary["lake_manifest_sha256"] == MANIFEST_SHA,
                f"Dependency pin differs: N{number}")
        log_path = directory / "compile.log"
        log = read(log_path, summary["compile_log_sha256"]).decode()
        require("$ " + " ".join(summary["command"]) in log
                and re.search(r"\[exit 0,", log) is not None,
                f"Command/exit absent from log: N{number}")
        require(re.search(r"\b(?:error|warning):", log) is None,
                f"Diagnostic in successful log: N{number}")
        names = re.findall(r"#print\s+axioms\s+([A-Za-z_][A-Za-z0-9_.]*)", code)
        printed = re.findall(r"'([^']+)' (?:depends on axioms:|does not depend on any axioms)", log)
        require(len(names) == len(set(names)) == summary["declaration_count"]
                and sorted(names) == sorted(printed), f"Audit names/count differ: N{number}")
        axioms = parse_axioms(log)
        require(axioms == {k: sorted(set(v)) for k, v in summary["declaration_axioms"].items()},
                f"Printed axiom map differs: N{number}")
        require(all(set(v) <= ALLOWED for v in axioms.values()), f"Unapproved axiom: N{number}")
        imports = set()
        for line in re.findall(r"^import\s+([^\n]+)", code, re.M):
            for module in line.split():
                relative = module.replace(".", "/") + ".lean"
                if (ROOT / "formal" / relative).is_file():
                    imports.add(relative)
        dependencies = summary["direct_project_dependency_sha256"]
        require(imports == set(dependencies), f"Direct import set differs: N{number}")
        for relative, digest in dependencies.items():
            read(ROOT / "formal" / relative, digest)

        review_path = directory / "INDEPENDENT_REVIEW.md"
        review = read(review_path).decode()
        require(summary["source_sha256"] in review, f"Review text lacks exact source: N{number}")
        review_receipts = []
        for receipt_path in sorted(directory.glob("*review*receipt.json")):
            receipt = json.loads(read(receipt_path))
            require(receipt["source_sha256"] == summary["source_sha256"]
                    and receipt["source_git_blob_sha1"] == blob, f"Review binding differs: N{number}")
            require(receipt.get("reviewer") and receipt["reviewer"] != AUTHORS[number],
                    f"Review is not independent of source author: N{number}")
            require(receipt.get("status") == "passed" or receipt.get("verdict", "").startswith("pass"),
                    f"Review did not pass: N{number}")
            for name, digest in receipt.get("evidence_sha256", {}).items():
                read(directory / name, digest)
                referenced += 1
            for key, target in [("summary_sha256", summary_path), ("compile_log_sha256", log_path)]:
                if key in receipt:
                    read(target, receipt[key])
                    referenced += 1
            review_receipts.append({
                "path": str(receipt_path.relative_to(ROOT)),
                "sha256": verified[str(receipt_path.relative_to(ROOT))],
                "source_binding_verified": True, "referenced_evidence_hashes_verified": True,
                "reviewer_distinct_from_source_author": True,
            })
        require(review_receipts, f"No independent review receipt: N{number}")
        components.append({
            "component": directory.name, "source": summary["source_path"],
            "source_sha256": summary["source_sha256"], "source_git_blob_sha1": blob,
            "declarations": len(names), "audited_declaration_names": names, "declaration_axioms": axioms,
            "summary": str(summary_path.relative_to(ROOT)), "summary_sha256": sha(summary_path.read_bytes()),
            "compile_log": str(log_path.relative_to(ROOT)), "compile_log_sha256": summary["compile_log_sha256"],
            "compiler_command": summary["command"], "compiler_exit_code": 0,
            "elapsed_seconds": summary["elapsed_seconds"],
            "independent_review": str(review_path.relative_to(ROOT)),
            "independent_review_sha256": sha(review_path.read_bytes()),
            "review_receipts": review_receipts, "direct_project_dependency_sha256": dependencies,
        })
        all_names.extend(names)
    require(len(components) == 38, "N12--N49 component count differs")
    require(len(all_names) == len(set(all_names)), "Duplicate audited declaration across components")
    read(Path(__file__))
    return {
        "schema": "isogeny-labs.successor-local-qualification/v4", "status": "passed",
        "inspected_utc": datetime.now(timezone.utc).isoformat(), "inspector": "/root", "parent_pr": 370,
        "scope": "Exact-source custody recheck of independently reviewed N12--N49 local qualifications.",
        "new_lean_execution": False, "scientific_controls_rerun": False,
        "read_only_verifier": {"path": str(Path(__file__).relative_to(ROOT)), "sha256": sha(Path(__file__).read_bytes()), "python": sys.version},
        "prior_inventory": {"path": str(prior_path.relative_to(ROOT)), "sha256": PRIOR_SHA,
                            "frozen_components_revalidated": 29, "unchanged": True,
                            "replay_comparison_ignored_metadata": ["inspected_utc", "read_only_verifier.python"],
                            "historical_python": prior["read_only_verifier"]["python"],
                            "replay_python": replay["read_only_verifier"]["python"]},
        "modules": len(components), "audited_declarations": len(all_names), "unique_audited_declarations": len(set(all_names)),
        "permitted_axioms": sorted(ALLOWED), "lean_version": "4.19.0", "mathlib_revision": MATHLIB_REV,
        "lake_manifest_sha256": MANIFEST_SHA,
        "receipt_referenced_evidence_hashes_rechecked": referenced,
        "components": components, "all_verified_file_sha256": dict(sorted(verified.items())),
        "not_attested": ["hosted qualification of the final continuation", "formal verification of Rust interpolation or DFT",
                         "a fixed-prime all-depth family", "cryptanalytic performance"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write a new recheck JSON; existing files are refused")
    args = parser.parse_args()
    if args.output is not None:
        require(not args.output.exists(), f"Refusing to overwrite evidence: {args.output}")
    report = verify()
    output = json.dumps(report, indent=2) + "\n"
    if args.output is None:
        print(output, end="")
    else:
        with args.output.open("x") as stream:
            stream.write(output)
        print(f"Verified {report['modules']} modules and {report['audited_declarations']} exact local axiom answers; wrote {args.output}")


if __name__ == "__main__":
    main()
