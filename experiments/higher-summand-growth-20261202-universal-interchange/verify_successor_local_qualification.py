#!/usr/bin/env python3
"""Recheck frozen N12--N40 local evidence without running Lean or controls."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys


BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from lean_check_all import ALLOWED, PROHIBITED, parse_axioms  # noqa: E402
from verify_lean_fall_degrees import lean_code  # noqa: E402

PRIOR_SHA = "6a85b405b833da383b40f16258d8e61b5bde45bb15b42179ec7740a617c18a36"
MANIFEST_SHA = "98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547"
MATHLIB_REV = "c44e0c8ee63ca166450922a373c7409c5d26b00b"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def verify() -> dict:
    verified = {}

    def read(path: Path, expected: str | None = None) -> bytes:
        data = path.read_bytes()
        observed = sha(data)
        require(expected is None or observed == expected, f"Digest mismatch: {path}")
        verified[str(path.relative_to(ROOT))] = observed
        return data

    prior_path = BASE / "successor-local-qualification-n27.json"
    prior = json.loads(read(prior_path, PRIOR_SHA))
    for relative, digest in prior["all_verified_file_sha256"].items():
        read(ROOT / relative, digest)
    manifest = json.loads(read(ROOT / "formal/lake-manifest.json", MANIFEST_SHA))
    require(next(p for p in manifest["packages"] if p["name"] == "mathlib")["rev"]
            == MATHLIB_REV, "Mathlib revision differs")
    toolchain = read(ROOT / "formal/lean-toolchain")
    require(toolchain.decode().strip() == "leanprover/lean4:v4.19.0", "Toolchain differs")
    components = []
    all_names = []
    referenced = 0
    for number in range(12, 41):
        directories = list(BASE.glob(f"n{number}-*"))
        require(len(directories) == 1, f"Ambiguous component N{number}")
        directory = directories[0]
        summary_path = directory / "summary.json"
        summary = json.loads(read(summary_path))
        source_path = ROOT / summary["source_path"]
        source = read(source_path, summary["source_sha256"])
        blob = hashlib.sha1(b"blob " + str(len(source)).encode() + b"\0" + source).hexdigest()
        require(blob == summary["source_git_blob_sha1"], f"Blob mismatch: N{number}")
        code = lean_code(source.decode())
        require(PROHIBITED.search(code) is None, f"Prohibited source construct: N{number}")
        require(re.search(r"set_option\s+(?:maxHeartbeats|maxRecDepth|autoImplicit)", code)
                is None, f"Unapproved option override: N{number}")
        require(summary["exit_code"] == 0 and "4.19.0" in summary["lean_version"],
                f"Compiler qualification differs: N{number}")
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
        printed_names = re.findall(r"'([^']+)' (?:depends on axioms:|does not depend on any axioms)", log)
        require(len(names) == len(set(names)) == summary["declaration_count"]
                and sorted(printed_names) == sorted(names), f"Audit names/count differ: N{number}")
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
        review_receipts = []
        bound = summary["source_sha256"] in review
        for receipt_path in sorted(directory.glob("*review*receipt.json")):
            receipt = json.loads(read(receipt_path))
            require(receipt["source_sha256"] == summary["source_sha256"]
                    and receipt["source_git_blob_sha1"] == blob, f"Review binding differs: N{number}")
            bound = True
            for name, digest in receipt.get("evidence_sha256", {}).items():
                read(directory / name, digest)
                referenced += 1
            for key, target in [("summary_sha256", summary_path), ("compile_log_sha256", log_path)]:
                if key in receipt:
                    read(target, receipt[key])
                    referenced += 1
            review_receipts.append({"path": str(receipt_path.relative_to(ROOT)),
                                    "sha256": verified[str(receipt_path.relative_to(ROOT))],
                                    "source_binding_verified": True,
                                    "referenced_evidence_hashes_verified": True})
        require(bound, f"Independent review does not bind source: N{number}")
        component = {
            "component": directory.name, "source": summary["source_path"],
            "source_sha256": summary["source_sha256"], "source_git_blob_sha1": blob,
            "declarations": len(names), "audited_declaration_names": names,
            "declaration_axioms": axioms,
            "summary": str(summary_path.relative_to(ROOT)), "summary_sha256": sha(summary_path.read_bytes()),
            "compile_log": str(log_path.relative_to(ROOT)), "compile_log_sha256": summary["compile_log_sha256"],
            "compiler_command": summary["command"], "compiler_exit_code": 0,
            "elapsed_seconds": summary["elapsed_seconds"],
            "independent_review": str(review_path.relative_to(ROOT)),
            "independent_review_sha256": sha(review_path.read_bytes()),
            "review_receipts": review_receipts, "direct_project_dependency_sha256": dependencies,
        }
        if number <= 27:
            old = prior["components"][number - 12]
            for key in component:
                if key == "declaration_axioms":
                    require(component[key] == {k: sorted(set(v)) for k, v in old[key].items()},
                            f"Frozen axiom prefix differs: N{number}")
                else:
                    require(component[key] == old[key], f"Frozen prefix differs: N{number}/{key}")
            component = old
        components.append(component)
        all_names.extend(names)
    require(len(components) == 29 and len(all_names) == len(set(all_names)) == 249,
            "Frozen N12--N40 count differs")
    read(Path(__file__))
    read(BASE / "SUCCESSOR_LOCAL_QUALIFICATION_N40.md")
    return {
        "schema": "isogeny-labs.successor-local-qualification/v3", "status": "passed",
        "inspected_utc": datetime.now(timezone.utc).isoformat(), "inspector": "/root", "parent_pr": 370,
        "scope": "Exact-source custody recheck for independently reviewed N12--N40 local qualifications; no new Lean execution or hosted qualification.",
        "new_lean_execution": False, "scientific_controls_rerun": False,
        "read_only_verifier": {"path": str(Path(__file__).relative_to(ROOT)), "sha256": sha(Path(__file__).read_bytes()), "python": sys.version},
        "prior_inventory": {"path": str(prior_path.relative_to(ROOT)), "sha256": PRIOR_SHA, "frozen_components_revalidated": 16, "unchanged": True},
        "modules": 29, "audited_declarations": 249, "unique_audited_declarations": 249,
        "permitted_axioms": sorted(ALLOWED), "lean_version": "4.19.0", "mathlib_revision": MATHLIB_REV,
        "lake_manifest_sha256": MANIFEST_SHA, "receipt_referenced_evidence_hashes_rechecked": referenced,
        "components": components, "all_verified_file_sha256": dict(sorted(verified.items())),
        "not_attested": ["hosted qualification of this continuation", "formal verification of Rust interpolation or DFT", "global product formula", "coordinate support bound", "common-pole height bound", "spread/FEI bridge", "full higher-summand growth", "cryptanalytic performance"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write the recheck JSON; otherwise print it")
    args = parser.parse_args()
    output = json.dumps(verify(), indent=2) + "\n"
    if args.output is None:
        print(output, end="")
    else:
        args.output.write_text(output)
        print(f"Verified 29 modules and 249 exact local axiom answers; wrote {args.output}")


if __name__ == "__main__":
    main()
