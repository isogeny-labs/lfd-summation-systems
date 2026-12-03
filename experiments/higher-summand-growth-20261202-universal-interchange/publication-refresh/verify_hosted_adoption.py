"""Verify this exact hosted audit archive and adopt its unchanged canonical outputs.

Run from any directory after fetching the two Git objects recorded in
hosted-metadata.json. This performs no Lean execution, network request,
source edit, or manual receipt repair. Every adopted byte comes from the ZIP.
"""
from pathlib import Path
import hashlib
import io
import json
import re
import subprocess
import sys
import tarfile
import zipfile

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from lean_check_all import ALLOWED, PROHIBITED, parse_axioms  # noqa: E402
from verify_lean_fall_degrees import lean_code  # noqa: E402


def digest(data):
    return hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def main():
    metadata = json.loads((BASE / "hosted-metadata.json").read_text())
    head = metadata["published_head"]
    tested = metadata["tested_checkout"]
    tree = git("rev-parse", tested + "^{tree}").decode().strip()
    assert tree == git("rev-parse", head + "^{tree}").decode().strip()
    jobs = {j["id"]: j for j in metadata["jobs"]}
    job = jobs[metadata["lean_job_id"]]
    assert job["status"] == "completed" and job["conclusion"] == "success"
    assert all(s["conclusion"] == "success" for s in job["steps"])
    artifact = metadata["artifact"]
    assert artifact["workflow_run"]["head_sha"] == head
    assert artifact["workflow_run"]["id"] == metadata["run_id"]
    archive = BASE / "hosted-lean-audit-47057418333.zip"
    raw = archive.read_bytes()
    assert len(raw) == artifact["size_in_bytes"]
    assert "sha256:" + digest(raw) == artifact["digest"]
    canonical_prefix = "lfd-summation-systems/lfd-summation-systems/experiments/ic-lean/"
    expected_members = {
        canonical_prefix + name for name in ("verification.json", "build.log", "axioms.log")
    } | {"_temp/lean-check/" + name for name in ("summary.json", "build.log", "axioms.log")}
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        assert set(z.namelist()) == expected_members and len(z.namelist()) == 6
        assert z.testzip() is None
        members = {name: z.read(name) for name in z.namelist()}
    report = json.loads(members[canonical_prefix + "verification.json"])
    all_report = json.loads(members["_temp/lean-check/summary.json"])
    needed = ["formal", "scripts/verify_lean_fall_degrees.py", "scripts/lean_check_all.py",
              "scripts/check_publication_artifacts.py", "scripts/build_ic_curve_paper.py",
              ".github/workflows/ci.yml", "experiments/ic-lean/verification.json"]
    with tarfile.open(fileobj=io.BytesIO(git("archive", tested, *needed))) as tar:
        source = {m.name: tar.extractfile(m).read() for m in tar if m.isfile()}
    lean_files = sorted(n for n in source if n.endswith(".lean") and
                        (len(Path(n).parts) == 2 or n.startswith("formal/ICFallDegrees/")))
    configs = ["formal/lean-toolchain", "formal/lakefile.toml", "formal/lake-manifest.json"]
    expected_all = set(lean_files + configs)
    expected_default = expected_all | {"scripts/verify_lean_fall_degrees.py"}
    assert set(report["source_sha256"]) == expected_default
    assert set(all_report["source_sha256"]) == expected_all
    for receipt in (report, all_report):
        assert receipt["build"] == "passed"
        assert receipt["mathlib_revision"] == "c44e0c8ee63ca166450922a373c7409c5d26b00b"
        assert "4.19.0" in receipt["lean_version"] and "6caaee842e94" in receipt["lean_version"]
        assert set(receipt["allowed_foundational_axioms"]) == ALLOWED
        for name, expected in receipt["source_sha256"].items():
            assert digest(source[name]) == expected, name
            assert digest((ROOT / name).read_bytes()) == expected, name
    for name in needed[1:-1]:
        assert (ROOT / name).read_bytes() == source[name], name
    for name in lean_files:
        assert not PROHIBITED.search(lean_code(source[name].decode())), name
    assert not report["project_axioms"] and not report["placeholders"]
    assert report["native_decide_used"] is False and not all_report["other_axioms"]
    default_axioms = parse_axioms(members[canonical_prefix + "axioms.log"].decode())
    all_axioms_text = members["_temp/lean-check/axioms.log"].decode()
    all_axioms = parse_axioms(all_axioms_text)
    assert default_axioms == report["audited_declarations"]
    assert all_axioms == all_report["axioms_by_declaration"]
    for answers in (default_axioms, all_axioms):
        assert all(set(a) <= ALLOWED for a in answers.values())
    expected_default_names = set(re.findall(r"#print\s+axioms\s+([A-Za-z_][A-Za-z0-9_.]*)",
        lean_code(source["formal/ICFallDegrees/Audit.lean"].decode())))
    assert set(default_axioms) == expected_default_names
    printing = {n: len(re.findall(r"#print\s+axioms\s+", lean_code(source[n].decode())))
                for n in lean_files}
    printing = {n: count for n, count in printing.items() if count}
    assert printing == all_report["files_with_print_axioms"]
    exits = re.findall(r"^\[exit (\d+),", all_axioms_text, re.M)
    assert len(exits) == len(printing) and set(exits) == {"0"}
    build_exits = re.findall(r"^\[exit (\d+),", members["_temp/lean-check/build.log"].decode(), re.M)
    assert len(build_exits) == 2 and set(build_exits) == {"0"}
    printed_answers = len(re.findall(r"depends on axioms: \[|does not depend on any axioms",
                                    all_axioms_text))
    assert printed_answers == sum(printing.values())
    assert len(all_axioms) == all_report["audited_declarations"]
    n11 = json.loads((BASE.parent / "summary.json").read_text())
    assert digest(source[n11["source_path"]]) == n11["source_sha256"]
    assert printing[n11["source_path"]] == n11["declaration_count"] == 13
    assert all(all_axioms[n] == sorted(set(a)) for n, a in n11["declaration_axioms"].items())
    original = json.loads(source["experiments/ic-lean/verification.json"])
    assert {k: v for k, v in original.items() if k != "source_sha256"} == {
        k: v for k, v in report.items() if k != "source_sha256"}
    job_log = (BASE / "hosted-lean-job-144084336763.log").read_bytes()
    assert tested.encode() in job_log and b"python3 scripts/verify_lean_fall_degrees.py" in job_log
    for content in (job_log, (BASE / "hosted-metadata.json").read_bytes(), *members.values()):
        assert not re.search(rb"\b(?:sig=|github_pat_|ghp_|gho_|Bearer\s+[A-Za-z0-9])", content, re.I)
    outputs = {}
    for name in ("verification.json", "build.log", "axioms.log"):
        target = ROOT / "experiments/ic-lean" / name
        payload = members[canonical_prefix + name]
        outputs[str(target.relative_to(ROOT))] = {
            "before_sha256": digest(target.read_bytes()), "after_sha256": digest(payload)}
        target.write_bytes(payload)
    for name in ("summary.json", "build.log", "axioms.log"):
        (BASE / ("hosted-all-module-" + name)).write_bytes(members["_temp/lean-check/" + name])
    result = {
        "status": "adopted_verified_hosted_canonical_outputs", "repository": metadata["repository"],
        "workflow_run": metadata["run_id"], "workflow_head": head, "actual_checkout_merge": tested,
        "tested_and_published_tree": tree, "lean_job_id": metadata["lean_job_id"],
        "lean_job_conclusion": "success", "aggregate_job_conclusion": "failure",
        "aggregate_failure_scope": "Python saved-publication guard: old lakefile.toml hash; Lean succeeded.",
        "artifact_id": artifact["id"], "archive_sha256": digest(raw), "archive_bytes": len(raw),
        "zip_crc": "passed", "archive_members": {
            n: {"bytes": len(b), "sha256": digest(b)} for n, b in sorted(members.items())},
        "canonical_source_inventory": len(expected_default), "lean_source_files": len(lean_files),
        "source_hashes_match_exact_tested_tree_and_current_published_sources": True,
        "validation_scripts_and_workflow_match_tested_tree": True,
        "default_audited_declarations": len(default_axioms),
        "default_non_source_claim_fields_unchanged": True,
        "only_allowed_axioms": sorted(ALLOWED), "project_axioms": [], "placeholders": [],
        "all_module_audit": {"build": "passed", "targets_built": all_report["modules_built"],
            "audit_files": len(printing), "unique_declarations": len(all_axioms),
            "printed_axiom_answers": printed_answers, "every_logged_audit_exit": 0,
            "n11_declarations": n11["declaration_count"], "n11_matches_component_receipt": True},
        "sparse_demo": "Successful unchanged canonical verifier enforces its assertion. No new sparse-demo.log was uploaded; the existing local log remains historical.",
        "adopted_outputs": outputs, "job_log_sha256": digest(job_log),
        "validator_sha256": digest(Path(__file__).read_bytes()),
        "scope_limit": "The untracked N12+ continuation sources were not in this hosted tree. Their separate local receipts are not promoted by this adoption. No full higher-summand growth claim."
    }
    (BASE / "hosted-adoption.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("status", "canonical_source_inventory",
        "lean_source_files", "default_audited_declarations", "all_module_audit")}, indent=2))


if __name__ == "__main__":
    main()
