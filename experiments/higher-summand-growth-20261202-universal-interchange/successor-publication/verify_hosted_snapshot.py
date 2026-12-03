#!/usr/bin/env python3
"""Validate an immutable N40/N49 hosted Lean snapshot; adopt only with --adopt.

No Lean execution, network operation, checkout, or canonical verifier invocation
is performed. Validation writes only immutable evidence to --output-dir.
Canonical outputs can change only in explicit --adopt mode, after the complete
current formal/scripts/workflow source tree matches the tested Git snapshot.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import shlex
import stat
import subprocess
import sys
import tempfile
import zipfile


REPOSITORY = "isogeny-labs/lfd-summation-systems"
MATHLIB_REV = "c44e0c8ee63ca166450922a373c7409c5d26b00b"
MANIFEST_SHA = "98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547"
LEAN_VERSION = "Lean (version 4.19.0, x86_64-unknown-linux-gnu, commit 6caaee842e94, Release)"
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
PROHIBITED = re.compile(r"\b(?:sorry|admit|axiom|unsafe|native_decide|implemented_by|extern)\b")
SECRET = re.compile(rb"\b(?:sig=|github_pat_|ghp_|gho_|Bearer\s+[A-Za-z0-9])", re.I)
SCOPE = ("formal/", "scripts/", ".github/workflows/")
CONFIGS = {"formal/lean-toolchain", "formal/lakefile.toml", "formal/lake-manifest.json"}
CANONICAL = "experiments/ic-lean/"
ZIP_CANONICAL = "lfd-summation-systems/lfd-summation-systems/" + CANONICAL
ZIP_ALL = "_temp/lean-check/"
CANONICAL_NAMES = ("verification.json", "build.log", "axioms.log")
ALL_NAMES = ("summary.json", "build.log", "axioms.log")
ZIP_MEMBERS = {ZIP_CANONICAL + n for n in CANONICAL_NAMES} | {ZIP_ALL + n for n in ALL_NAMES}
HEADLINE = "ICFallDegrees.GrowthFixedE6PrimeSequence.exists_actual_growing_prime_theta_sequence"
ADDITIONS = [
    "ICFallDegrees.GrowthEllipticSpread.actual_spread_bound",
    "ICFallDegrees.GrowthEllipticSpread.actual_fei",
    "ICFallDegrees.GrowthEllipticSpread.actual_fei_linear",
    "ICFallDegrees.HigherSummandGrowth.e0_discriminant",
    "ICFallDegrees.HigherSummandGrowth.e0_good_characteristic",
    "ICFallDegrees.HigherSummandGrowth.inputs_lfd_bound",
    "ICFallDegrees.HigherSummandGrowth.e0_inputs_lfd_gt",
    "ICFallDegrees.HigherSummandGrowth.exists_prime_growth",
    "ICFallDegrees.HigherSummandGrowth.exists_lastFallDegree_of_bounds",
    "ICFallDegrees.HigherSummandGrowth.exists_prime_lfd_window",
]
REFERENCE_SHA = "1e8f560500c1452f2b0225d4c5778d97dfd285dc66629f3dd5779c2ffb435adc"
FROZEN_VERIFIERS = {
    "scripts/verify_lean_fall_degrees.py": "30e73945f10dfbdaabe076874579f272a06a545d8312b8165576839682a5b1f3",
    "scripts/lean_check_all.py": "58aff36263ab99bd40e9a89512f96daa748240609708f878dffa5d2610ef073c",
}


class ValidationError(Exception):
    """An evidence check failed; canonical outputs must not be adopted."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def json_bytes(value: object) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode()


def load_json(raw: bytes) -> dict:
    def unique_keys(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, f"Duplicate JSON key: {key}")
            result[key] = value
        return result
    value = json.loads(raw, object_pairs_hook=unique_keys)
    require(isinstance(value, dict), "Expected a JSON object")
    return value


def relative_name(name: str) -> str:
    p = PurePosixPath(name)
    require(bool(name) and not p.is_absolute() and ".." not in p.parts
            and "\\" not in name and "\0" not in name and str(p) == name,
            f"Unsafe or noncanonical evidence path: {name!r}")
    return name


def git(root: Path, *args: str, data: bytes | None = None) -> bytes:
    result = subprocess.run(["git", *args], cwd=root, input=data, capture_output=True)
    require(result.returncode == 0,
            "Read-only Git command failed: " + " ".join(args[:3]) + ": "
            + result.stderr.decode(errors="replace")[:1000])
    return result.stdout


def immutable_commit(root: Path, value: str) -> str:
    require(re.fullmatch(r"[0-9a-f]{40}", value) is not None, "Expected a full immutable commit SHA")
    resolved = git(root, "rev-parse", "--verify", value + "^{commit}").decode().strip()
    require(resolved == value, "Commit did not resolve to its supplied immutable SHA")
    return resolved


def git_files(root: Path, commit: str, paths: list[str]) -> dict[str, bytes]:
    """Read exact blobs, without checkout or git-archive export filters."""
    for name in paths:
        relative_name(name)
    listing = git(root, "ls-tree", "-r", "-z", "--full-tree", commit, "--", *paths)
    entries = []
    for entry in listing.split(b"\0"):
        if not entry:
            continue
        header, raw_name = entry.split(b"\t", 1)
        mode, kind, oid = header.decode().split()
        name = relative_name(raw_name.decode())
        require(kind == "blob" and mode in {"100644", "100755"},
                f"Non-regular tracked evidence file: {name}")
        entries.append((name, oid))
    require(len({n for n, _ in entries}) == len(entries), "Duplicate Git source path")
    if not entries:
        return {}
    batch = git(root, "cat-file", "--batch", data=("\n".join(o for _, o in entries) + "\n").encode())
    result, offset = {}, 0
    for name, oid in entries:
        end = batch.find(b"\n", offset)
        require(end >= 0, "Truncated Git blob batch")
        fields = batch[offset:end].decode().split()
        require(len(fields) == 3 and fields[:2] == [oid, "blob"], "Unexpected Git blob header")
        size = int(fields[2])
        offset = end + 1
        result[name] = batch[offset:offset + size]
        offset += size
        require(len(result[name]) == size and batch[offset:offset + 1] == b"\n", "Truncated Git blob")
        offset += 1
    require(offset == len(batch), "Unexpected trailing Git batch bytes")
    return result


def lean_code(text: str) -> str:
    """The frozen scanner's nested-comment/string rule, without importing it."""
    out, i, depth, quoted = [], 0, 0, False
    while i < len(text):
        if depth:
            if text.startswith("/-", i):
                depth += 1
                i += 2
            elif text.startswith("-/", i):
                depth -= 1
                i += 2
            else:
                i += 1
        elif quoted:
            if text[i] == "\\":
                i += 2
            elif text[i] == '"':
                quoted = False
                i += 1
            else:
                i += 1
        elif text.startswith("/-", i):
            depth, i = 1, i + 2
            out.append(" ")
        elif text.startswith("--", i):
            end = text.find("\n", i)
            i = len(text) if end < 0 else end
            out.append(" ")
        elif text[i] == '"':
            quoted, i = True, i + 1
            out.append(" ")
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def source_prints(data: bytes) -> list[str]:
    return re.findall(r"#print\s+axioms\s+([A-Za-z_][A-Za-z0-9_.]*)", lean_code(data.decode()))


def axiom_answers(text: str) -> list[tuple[str, list[str]]]:
    require("sorryAx" not in text and "Lean.ofReduceBool" not in text, "Prohibited audit axiom")
    pattern = re.compile(r"'([^']+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)", re.S)
    answers = [(m[1], sorted(set(re.findall(r"[A-Za-z_][A-Za-z0-9_.]*", m[2] or ""))))
               for m in pattern.finditer(text)]
    markers = re.findall(r"depends on axioms: \[|does not depend on any axioms", text)
    require(len(answers) == len(markers), "Unparsed axiom answer")
    require(all(set(a) <= ALLOWED for _, a in answers), "Unapproved foundational axiom")
    return answers


def answer_map(answers: list[tuple[str, list[str]]]) -> dict[str, list[str]]:
    result = {}
    for name, axioms in answers:
        require(name not in result or result[name] == axioms, f"Conflicting repeated audit answer: {name}")
        result[name] = axioms
    return result


def match_prints(names: list[str], answers: list[tuple[str, list[str]]], label: str) -> None:
    require(len(names) == len(answers), f"Printed-answer count differs: {label}")
    for command_name, (printed_name, _) in zip(names, answers):
        name = command_name.removeprefix("_root_.")
        require(printed_name == name or printed_name.endswith("." + name),
                f"Ordered source/audit name differs: {label}: {command_name} / {printed_name}")


def command_blocks(text: str) -> list[dict]:
    pattern = re.compile(r"^\$ (?P<command>[^\n]+)\n(?P<body>.*?)^\[exit (?P<code>-?\d+), (?P<duration>[^\]\n]+)\]\n?", re.M | re.S)
    blocks, offset = [], 0
    for m in pattern.finditer(text):
        require(not text[offset:m.start()].strip(), "Unaccounted log bytes before command/exit block")
        require(int(m["code"]) == 0, f"Nonzero hosted command exit: {m['command']}")
        require(re.search(r"\berror:", m["body"]) is None, f"Error in successful command: {m['command']}")
        blocks.append({"command": shlex.split(m["command"]), "body": m["body"], "exit_code": 0})
        offset = m.end()
    require(blocks and not text[offset:].strip(), "Missing command/exit evidence or trailing log bytes")
    return blocks


def read_archive(raw: bytes, artifact: dict) -> dict[str, bytes]:
    require(len(raw) == artifact["size_in_bytes"], "Original ZIP byte count differs")
    require("sha256:" + digest(raw) == artifact["digest"], "Original ZIP SHA256 differs")
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        names = archive.namelist()
        require(len(names) == 6 and set(names) == ZIP_MEMBERS, "ZIP must contain exactly the six expected members")
        for entry in archive.infolist():
            require(not entry.flag_bits & 1 and not stat.S_ISLNK(entry.external_attr >> 16),
                    "Encrypted or symbolic-link ZIP member")
        require(archive.testzip() is None, "ZIP CRC verification failed")
        return {name: archive.read(name) for name in names}


def clean_job_log(raw: bytes) -> str:
    text = raw.decode()
    text = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", text)
    text = re.sub(r"\\u001b\[[0-9;]*[A-Za-z]", "", text)
    return re.sub(r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?Z\s?", "", text, flags=re.M)


def checkout_in_log(text: str, tested: str) -> None:
    lines = text.splitlines()
    matches = [i for i, line in enumerate(lines) if "[command]" in line and "git log -1 --format=%H" in line]
    require(matches and all(i + 1 < len(lines) and lines[i + 1].strip() == tested for i in matches),
            "Raw job log does not bind the actual tested checkout")


def log_input(metadata_path: Path, metadata: dict, key: str, default: str) -> tuple[bytes, dict]:
    spec = metadata.get(key, default)
    spec = {"path": spec} if isinstance(spec, str) else spec
    require(isinstance(spec, dict) and isinstance(spec.get("path"), str), f"Invalid {key} locator")
    path = Path(spec["path"])
    path = path if path.is_absolute() else metadata_path.parent / path
    raw = path.read_bytes()
    if "sha256" in spec:
        require(digest(raw) == spec["sha256"], f"Original {key} SHA256 differs")
    if "bytes" in spec:
        require(len(raw) == spec["bytes"], f"Original {key} size differs")
    return raw, {"bytes": len(raw), "sha256": digest(raw)}


def publication_guard(text: str) -> dict:
    decoder = json.JSONDecoder()
    records = []
    for match in re.finditer(r"^\{", text, re.M):
        try:
            record, _ = decoder.raw_decode(text[match.start():])
        except json.JSONDecodeError:
            continue
        if isinstance(record, dict) and "artifact consistency only" in str(record.get("scope", "")):
            records.append(record)
    require(len(records) == 1, "Expected one exact Python saved-publication guard report")
    record = records[0]
    require(record.get("status") in {"passed", "failed"} and isinstance(record.get("failures"), list),
            "Malformed saved-publication guard report")
    require(all(isinstance(x, str) for x in record["failures"]), "Malformed publication failure list")
    require((record["status"] == "passed") == (not record["failures"]), "Guard status/failures disagree")
    return record


def source_scope(files: dict[str, bytes]) -> dict[str, bytes]:
    return {n: b for n, b in files.items() if n.startswith(SCOPE)}


def current_scope(root: Path) -> dict[str, bytes]:
    """Include untracked/ignored sources; exclude only named managed caches."""
    result = {}
    for prefix in SCOPE:
        start = root / prefix
        require(start.is_dir() and not start.is_symlink(), f"Missing or symlinked current source root: {prefix}")
        for directory, subdirs, files in os.walk(start, followlinks=False):
            base = Path(directory)
            kept = []
            for name in subdirs:
                path = base / name
                rel = path.relative_to(root).as_posix()
                if rel == "formal/.lake" or name == "__pycache__":
                    continue
                require(not path.is_symlink(), f"Symlinked current source directory: {rel}")
                kept.append(name)
            subdirs[:] = kept
            for name in files:
                path = base / name
                if path.suffix in {".pyc", ".pyo"}:
                    continue
                rel = path.relative_to(root).as_posix()
                require(path.is_file() and not path.is_symlink(), f"Non-regular current source: {rel}")
                result[rel] = path.read_bytes()
    return result


def verify_current_identity(root: Path, expected: dict[str, bytes]) -> dict:
    observed = current_scope(root)
    added, missing = sorted(set(observed) - set(expected)), sorted(set(expected) - set(observed))
    changed = sorted(n for n in set(observed) & set(expected) if observed[n] != expected[n])
    require(not (added or missing or changed), "Adoption requires complete current source identity: "
            + json.dumps({"added": added, "missing": missing, "changed": changed}))
    return {n: digest(b) for n, b in sorted(observed.items())}


def verify_components(inventory: dict, inventory_raw: bytes, inventory_rel: str,
                      source: dict[str, bytes], all_maps: dict[str, dict], all_axioms: dict) -> list[dict]:
    require(source.get(inventory_rel) == inventory_raw, "Local inventory differs from immutable tested Git inventory")
    require(inventory["status"] == "passed", "Local qualification inventory did not pass")
    last = {"isogeny-labs.successor-local-qualification/v3": 40,
            "isogeny-labs.successor-local-qualification/v4": 49}.get(inventory["schema"])
    require(last is not None, "Only passed N40 and N49 inventory schemas are supported")
    require(inventory["lean_version"] == "4.19.0" and inventory["mathlib_revision"] == MATHLIB_REV
            and inventory["lake_manifest_sha256"] == MANIFEST_SHA
            and set(inventory["permitted_axioms"]) == ALLOWED, "Inventory dependency/policy pin differs")
    components = inventory["components"]
    numbers = [int(re.fullmatch(r"n(\d+)-.+", c["component"])[1]) for c in components]
    require(numbers == list(range(12, last + 1)) and inventory["modules"] == len(components),
            "Inventory does not cover every component in its exact N12 successor range")
    for name, expected in inventory["all_verified_file_sha256"].items():
        require(name in source and digest(source[name]) == expected, f"Immutable inventory evidence differs: {name}")
    bound, all_names = [], []
    for component in components:
        path, names = component["source"], component["audited_declaration_names"]
        require(path in source and digest(source[path]) == component["source_sha256"], f"Component source differs: {path}")
        blob = hashlib.sha1(b"blob " + str(len(source[path])).encode() + b"\0" + source[path]).hexdigest()
        require(blob == component["source_git_blob_sha1"], f"Component Git blob differs: {path}")
        require(len(names) == len(set(names)) == component["declarations"]
                and source_prints(source[path]) == names, f"Component source audit inventory differs: {path}")
        axioms = {n: sorted(set(a)) for n, a in component["declaration_axioms"].items()}
        require(set(axioms) == set(names) and all_maps.get(path) == axioms,
                f"Component does not match its actual all-module audit block: {path}")
        require(all(all_axioms.get(n) == axioms[n] for n in names), f"Aggregate component answers differ: {path}")
        require(component["compiler_exit_code"] == 0, f"Local component compiler failed: {path}")
        for key, hash_key in [("summary", "summary_sha256"), ("compile_log", "compile_log_sha256"),
                              ("independent_review", "independent_review_sha256")]:
            evidence_path = component[key]
            require(evidence_path in source and digest(source[evidence_path]) == component[hash_key],
                    f"Component evidence differs: {evidence_path}")
        for dependency, expected in component["direct_project_dependency_sha256"].items():
            name = "formal/" + relative_name(dependency)
            require(name in source and digest(source[name]) == expected, f"Component import differs: {name}")
        summary = load_json(source[component["summary"]])
        require(summary["exit_code"] == 0 and summary["source_sha256"] == component["source_sha256"]
                and summary["declaration_count"] == len(names)
                and {n: sorted(set(a)) for n, a in summary["declaration_axioms"].items()} == axioms,
                f"Component qualification summary differs: {path}")
        bound.append({"component": component["component"], "source": path,
                      "source_sha256": component["source_sha256"], "declarations": len(names),
                      "exact_per_file_and_aggregate_axioms_match": True})
        all_names.extend(names)
    require(len(all_names) == len(set(all_names)) == inventory["audited_declarations"]
            == inventory["unique_audited_declarations"], "Inventory declaration totals differ")
    return bound


def validate(root: Path, metadata_path: Path, archive_path: Path, inventory_path: Path) -> tuple[dict, dict, dict]:
    metadata_raw, archive_raw, inventory_raw = metadata_path.read_bytes(), archive_path.read_bytes(), inventory_path.read_bytes()
    metadata, inventory = load_json(metadata_raw), load_json(inventory_raw)
    require(metadata["repository"] == REPOSITORY, "Unexpected repository")
    head = immutable_commit(root, metadata["published_head"])
    tested = immutable_commit(root, metadata["tested_checkout"])
    run_id = metadata["run_id"]
    jobs = metadata["jobs"]
    require(len({j["id"] for j in jobs}) == len(jobs), "Duplicate job IDs")
    job = next((j for j in jobs if j["id"] == metadata["lean_job_id"]), None)
    require(job is not None and job["name"] == "Lean build and axiom audit"
            and job["run_id"] == run_id and job["status"] == "completed" and job["conclusion"] == "success",
            "Exact hosted Lean job did not complete successfully")
    require(job["steps"] and all(s["status"] == "completed" and s["conclusion"] == "success" for s in job["steps"]),
            "A hosted Lean step did not pass")
    needed_steps = {"Build everything", "Source scan, Mathlib pin check and axiom audit",
                    "Every module and every printed axiom list", "Keep the audit"}
    require(needed_steps <= {s["name"] for s in job["steps"]}, "Required hosted Lean step absent")
    artifact = metadata["artifact"]
    require(artifact["name"] == "lean-audit" and artifact["workflow_run"]["id"] == run_id
            and artifact["workflow_run"]["head_sha"] == head, "Artifact run/head identity differs")
    members = read_archive(archive_raw, artifact)
    lean_raw, lean_log_info = log_input(metadata_path, metadata, "lean_job_log", f"hosted-lean-job-{job['id']}.log")
    lean_log = clean_job_log(lean_raw)
    checkout_in_log(lean_log, tested)
    require("python3 scripts/verify_lean_fall_degrees.py" in lean_log
            and "python3 scripts/lean_check_all.py" in lean_log, "Canonical hosted verifier commands absent")
    python_jobs = [j for j in jobs if j["name"] == "Python self-tests"]
    require(len(python_jobs) == 1, "Expected one exact Python job")
    python_job = python_jobs[0]
    require(python_job["run_id"] == run_id and python_job["status"] == "completed", "Python job is not complete for this run")
    python_raw, python_log_info = log_input(metadata_path, metadata, "python_job_log", f"hosted-python-job-{python_job['id']}.log")
    python_log = clean_job_log(python_raw)
    checkout_in_log(python_log, tested)
    require("scripts/check_publication_artifacts.py" in python_log, "Saved-publication guard command absent")
    guard = publication_guard(python_log)
    guard_steps = [s for s in python_job["steps"] if s["name"].startswith("Saved hashes, audit report,")]
    require(len(guard_steps) == 1 and guard_steps[0]["conclusion"] == ("success" if guard["status"] == "passed" else "failure"),
            "Publication guard metadata/log conclusion differs")
    if guard["status"] == "failed":
        require(python_job["conclusion"] == "failure", "Failed publication guard is hidden by Python job status")
    inventory_rel = inventory_path.resolve().relative_to(root).as_posix()
    evidence_names = [relative_name(n) for n in inventory["all_verified_file_sha256"]]
    source = git_files(root, tested, ["formal", "scripts", ".github/workflows", CANONICAL + "verification.json",
                                      CANONICAL + "axioms.log", inventory_rel, *evidence_names])
    published = git_files(root, head, ["formal", "scripts", ".github/workflows"])
    scoped = source_scope(source)
    require(scoped == source_scope(published), "Tested and published formal/scripts/workflow snapshots differ")
    for name, expected in FROZEN_VERIFIERS.items():
        require(name in source and digest(source[name]) == expected, f"Frozen canonical verifier source differs: {name}")
    library = sorted(n for n in source if n.startswith("formal/ICFallDegrees/") and len(PurePosixPath(n).parts) == 3 and n.endswith(".lean"))
    top = sorted(n for n in source if n.startswith("formal/") and len(PurePosixPath(n).parts) == 2 and n.endswith(".lean"))
    lean_files = library + top
    require(set(lean_files) == {n for n in scoped if n.endswith(".lean")}, "Unsupported Lean source outside canonical scanners' inventory")
    for name in lean_files:
        require(PROHIBITED.search(lean_code(source[name].decode())) is None, f"Prohibited tested Lean construct: {name}")
    require(source["formal/lean-toolchain"].decode().strip() == "leanprover/lean4:v4.19.0", "Toolchain pin differs")
    require(digest(source["formal/lake-manifest.json"]) == MANIFEST_SHA, "Pinned manifest bytes differ")
    manifest = load_json(source["formal/lake-manifest.json"])
    require([p["rev"] for p in manifest["packages"] if p["name"] == "mathlib"] == [MATHLIB_REV], "Mathlib manifest revision differs")
    report, all_report = load_json(members[ZIP_CANONICAL + "verification.json"]), load_json(members[ZIP_ALL + "summary.json"])
    for current, expected in [(report, set(lean_files) | CONFIGS | {"scripts/verify_lean_fall_degrees.py"}),
                              (all_report, set(lean_files) | CONFIGS)]:
        require(current["build"] == "passed" and current["lean_version"] == LEAN_VERSION
                and current["mathlib_revision"] == MATHLIB_REV and set(current["allowed_foundational_axioms"]) == ALLOWED,
                "Hosted build/version/axiom policy differs")
        require(set(current["source_sha256"]) == expected, "Hosted source inventory differs from tested Git source")
        for name, expected_hash in current["source_sha256"].items():
            require(digest(source[name]) == expected_hash, f"Hosted source hash differs: {name}")
    require(report["project_axioms"] == [] and report["placeholders"] == []
            and report["native_decide_used"] is False and all_report["other_axioms"] == [], "Hosted trust claims are not clean")
    default_names = source_prints(source["formal/ICFallDegrees/Audit.lean"])
    default_answers = axiom_answers(members[ZIP_CANONICAL + "axioms.log"].decode())
    match_prints(default_names, default_answers, "canonical Audit.lean")
    default_axioms = answer_map(default_answers)
    require(len(default_names) == len(set(default_names)) == len(default_axioms)
            and set(default_axioms) == set(default_names)
            and default_axioms == report["audited_declarations"], "Canonical exact audit map differs")
    default_build = members[ZIP_CANONICAL + "build.log"].decode()
    require("Build completed successfully." in default_build and re.search(r"\berror:", default_build) is None,
            "Canonical build log does not record success")
    printing = {n: source_prints(source[n]) for n in lean_files if source_prints(source[n])}
    blocks = command_blocks(members[ZIP_ALL + "axioms.log"].decode())
    require(len(blocks) == len(printing), "All-module audit file count differs")
    all_maps, combined_answers = {}, []
    for (name, names), block in zip(printing.items(), blocks):
        require(block["command"] == ["lake", "env", "lean", str(PurePosixPath(name).relative_to("formal"))],
                f"All-module audit command/order differs: {name}")
        answers = axiom_answers(block["body"])
        match_prints(names, answers, name)
        all_maps[name] = answer_map(answers)
        combined_answers.extend(answers)
    all_axioms = answer_map(combined_answers)
    require(all_maps["formal/ICFallDegrees/Audit.lean"] == default_axioms, "Default and all-module canonical audits disagree")
    require(all_report["files_with_print_axioms"] == {n: len(v) for n, v in printing.items()}
            and all_report["audited_declarations"] == len(all_axioms)
            and all_report["axioms_by_declaration"] == all_axioms,
            "All-module summary/count/axiom inventory differs")
    modules = ["ICFallDegrees", "PaddedResultantProof"] + ["ICFallDegrees." + PurePosixPath(n).stem for n in library]
    builds = command_blocks(members[ZIP_ALL + "build.log"].decode())
    require(len(builds) == 2 and builds[0]["command"] == ["lake", "build", "ICFallDegrees.GeneratedPrimeUpper"]
            and builds[1]["command"] == ["lake", "build", *modules]
            and all("Build completed successfully." in b["body"] for b in builds), "Exact all-module build commands differ")
    require(all_report["modules_built"] == len(modules) and all_report["library_files"] == len(library)
            and all_report["top_level_files"] == len(top), "All-module source/target counts differ")
    require(all_report["headline"] == {HEADLINE: all_axioms.get(HEADLINE)} and HEADLINE in all_axioms, "Headline audit missing or different")
    components = verify_components(inventory, inventory_raw, inventory_rel, source, all_maps, all_axioms)
    last = int(re.fullmatch(r"n(\d+)-.+", components[-1]["component"])[1])
    original = load_json(source[CANONICAL + "verification.json"])
    require({k: v for k, v in original.items() if k not in {"source_sha256", "audited_declarations"}}
            == {k: v for k, v in report.items() if k not in {"source_sha256", "audited_declarations"}},
            "Non-source/non-audit canonical claim fields changed")
    old_axioms = original["audited_declarations"]
    require(answer_map(axiom_answers(source[CANONICAL + "axioms.log"].decode())) == old_axioms, "Prior canonical log/report disagree")
    require(all(default_axioms.get(n) == a for n, a in old_axioms.items()), "An old canonical axiom answer changed or disappeared")
    added = set(default_axioms) - set(old_axioms)
    if last == 40:
        require(len(default_axioms) == len(old_axioms) == 679 and not added, "N40 must retain the unchanged 679-name default audit")
    else:
        require(len(default_axioms) == 689 and set(ADDITIONS) <= set(default_axioms), "N49 must have its exact 689-name default audit")
        require((len(old_axioms) == 679 and added == set(ADDITIONS))
                or (len(old_axioms) == 689 and not added), "Unexpected canonical audit expansion")
    stale = sorted("ic-lean:source_sha256:" + n for n, h in original["source_sha256"].items()
                   if n not in source or digest(source[n]) != h)
    expected_guard = stale + ([] if set(old_axioms) == set(default_names) else ["audit declarations match source"])
    for raw in [metadata_raw, inventory_raw, lean_raw, python_raw, *members.values()]:
        require(SECRET.search(raw) is None, "Credential-like material in evidence; refusing to copy it")
    outputs = {"original-metadata.json": metadata_raw, "original-lean-audit.zip": archive_raw,
               "original-local-inventory.json": inventory_raw,
               "hosted-lean-job.log": lean_raw, "hosted-python-job.log": python_raw}
    outputs.update({"hosted-" + n: members[ZIP_CANONICAL + n] for n in CANONICAL_NAMES})
    outputs.update({"hosted-all-module-" + n: members[ZIP_ALL + n] for n in ALL_NAMES})
    receipt = {
        "schema": "isogeny-labs.hosted-successor-snapshot/v1", "status": "validated_immutable_hosted_lean_snapshot",
        "repository": REPOSITORY, "run_id": run_id, "lean_job_id": job["id"], "lean_job_conclusion": "success",
        "published_head": head, "tested_checkout": tested,
        "published_tree": git(root, "rev-parse", head + "^{tree}").decode().strip(),
        "tested_tree": git(root, "rev-parse", tested + "^{tree}").decode().strip(),
        "tested_and_published_scoped_sources_identical": True,
        "immutable_scoped_source_sha256": {n: digest(b) for n, b in sorted(scoped.items())},
        "current_worktree_identity_required_for_validation": False,
        "artifact_id": artifact["id"], "archive_bytes": len(archive_raw), "archive_sha256": digest(archive_raw),
        "zip_crc": "passed", "archive_members": {n: {"bytes": len(b), "sha256": digest(b)} for n, b in sorted(members.items())},
        "lean_version": LEAN_VERSION, "mathlib_revision": MATHLIB_REV,
        "default_source_inventory": len(report["source_sha256"]), "all_module_source_inventory": len(all_report["source_sha256"]),
        "default_audited_declarations": len(default_axioms), "old_default_audited_declarations": len(old_axioms),
        "new_default_audited_names": sorted(added), "old_default_axiom_answers_unchanged": True,
        "non_source_non_audit_claim_fields_unchanged": True,
        "all_module_audit": {"build": "passed", "targets_built": len(modules), "lean_source_files": len(lean_files),
                             "audit_files": len(printing), "printed_axiom_answers": len(combined_answers),
                             "unique_declarations": len(all_axioms), "every_logged_exit": 0},
        "local_inventory": {"path": inventory_rel, "sha256": digest(inventory_raw), "last_component": last,
                            "components": len(components), "exact_bound_declarations": sum(c["declarations"] for c in components),
                            "immutable_recorded_evidence_files": len(inventory["all_verified_file_sha256"]), "bindings": components},
        "allowed_axioms": sorted(ALLOWED), "job_log": lean_log_info,
        "python_job": {"id": python_job["id"], "status": python_job["status"], "conclusion": python_job["conclusion"],
                       "raw_log": python_log_info, "publication_guard": guard,
                       "expected_stale_canonical_guard_failures": sorted(expected_guard),
                       "guard_failures_match_only_expected_canonical_staleness": sorted(guard["failures"]) == sorted(expected_guard)},
        "jobs": [{"id": j["id"], "name": j["name"], "status": j["status"], "conclusion": j["conclusion"]} for j in jobs],
        "overall_ci_success_claimed": False,
        "sparse_demo": "The successful frozen canonical verifier enforces its assertion; no sparse-demo log is in the six-member artifact and none is synthesized or adopted.",
        "reference_validator_sha256": REFERENCE_SHA, "validator_sha256": digest(Path(__file__).read_bytes()),
        "evidence_sha256": {n: digest(b) for n, b in sorted(outputs.items())},
        "scope": "Hosted Lean qualification of the exact immutable snapshot and every supplied N40/N49 component; no claim for later working-tree changes, native interpolation correctness, or other CI jobs.",
    }
    outputs["validation-receipt.json"] = json_bytes(receipt)
    return receipt, outputs, {"scoped_source": scoped, "canonical": {n: members[ZIP_CANONICAL + n] for n in CANONICAL_NAMES}}


def safe_output_directory(root: Path, output: Path) -> None:
    for forbidden in [root / "formal", root / "scripts", root / ".github/workflows", root / CANONICAL]:
        require(output != forbidden and forbidden not in output.parents, "Evidence output directory overlaps protected sources/canonical outputs")
    for parent in [output, *output.parents]:
        require(not parent.is_symlink(), f"Symlinked evidence output path: {parent}")


def preflight_outputs(output: Path, payloads: dict[str, bytes]) -> None:
    for name, raw in payloads.items():
        target = output / relative_name(name)
        for parent in [target, *target.parents]:
            if parent == output.parent:
                break
            require(not parent.is_symlink(), f"Symlinked evidence target: {parent}")
        if target.exists():
            require(target.is_file() and target.read_bytes() == raw, f"Refusing to overwrite differing evidence: {target}")


def write_immutable_outputs(output: Path, payloads: dict[str, bytes]) -> None:
    preflight_outputs(output, payloads)
    for name, raw in payloads.items():
        target = output / name
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            require(target.read_bytes() == raw, f"Evidence changed during validation: {target}")
        else:
            with target.open("xb") as stream:
                stream.write(raw)


def adopt(root: Path, output: Path, receipt: dict, outputs: dict, context: dict) -> None:
    identity = verify_current_identity(root, context["scoped_source"])
    before = {}
    for name in CANONICAL_NAMES:
        target = root / CANONICAL / name
        require(target.is_file() and not target.is_symlink(), f"Missing/non-regular canonical output: {name}")
        before[name] = target.read_bytes()
    adoption = {
        "schema": "isogeny-labs.hosted-successor-adoption/v1", "status": "adopted_original_verified_archive_bytes",
        "validation_receipt_sha256": digest(outputs["validation-receipt.json"]),
        "published_head": receipt["published_head"], "tested_checkout": receipt["tested_checkout"],
        "archive_sha256": receipt["archive_sha256"], "current_complete_scoped_source_sha256": identity,
        "canonical_outputs": {CANONICAL + n: {"before_sha256": digest(before[n]), "after_sha256": digest(context["canonical"][n])}
                              for n in CANONICAL_NAMES},
        "canonical_report_manually_edited": False, "overall_ci_success_claimed": False,
    }
    extra = {"canonical-before/" + n: b for n, b in before.items()}
    extra["adoption-receipt.json"] = json_bytes(adoption)
    preflight_outputs(output, {**outputs, **extra})
    # Preserve every original byte first; validate the write preconditions again.
    write_immutable_outputs(output, {**outputs, **{n: b for n, b in extra.items() if n != "adoption-receipt.json"}})
    verify_current_identity(root, context["scoped_source"])
    require(all((root / CANONICAL / n).read_bytes() == before[n] for n in CANONICAL_NAMES),
            "Canonical outputs changed during adoption preparation")
    prepared, replaced = [], []
    try:
        for name in CANONICAL_NAMES:
            target = root / CANONICAL / name
            fd, temporary = tempfile.mkstemp(prefix=".hosted-adopt-", dir=target.parent)
            with os.fdopen(fd, "wb") as stream:
                stream.write(context["canonical"][name])
                stream.flush()
                os.fsync(stream.fileno())
            prepared.append((Path(temporary), target))
        for temporary, target in prepared:
            os.replace(temporary, target)
            replaced.append(target)
        require(all((root / CANONICAL / n).read_bytes() == context["canonical"][n] for n in CANONICAL_NAMES),
                "Canonical adoption bytes differ after replacement")
        write_immutable_outputs(output, {"adoption-receipt.json": extra["adoption-receipt.json"]})
    except BaseException:
        # The three replacements are individually atomic. If a later operation
        # fails, restore the already replaced files from the preserved originals.
        for target in reversed(replaced):
            fd, temporary = tempfile.mkstemp(prefix=".hosted-restore-", dir=target.parent)
            try:
                with os.fdopen(fd, "wb") as stream:
                    stream.write(before[target.name])
                    stream.flush()
                    os.fsync(stream.fileno())
                os.replace(temporary, target)
            finally:
                if Path(temporary).exists():
                    Path(temporary).unlink()
        raise
    finally:
        for temporary, _ in prepared:
            if temporary.exists():
                temporary.unlink()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--metadata", type=Path, required=True)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--local-inventory", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[3], help="Git repository containing the immutable commits")
    parser.add_argument("--adopt", action="store_true", help="Explicitly replace only the three canonical outputs with validated original ZIP bytes")
    args = parser.parse_args(argv)
    try:
        root, output = args.repo_root.resolve(), args.output_dir.absolute()
        safe_output_directory(root, output)
        output = output.resolve()
        safe_output_directory(root, output)
        receipt, outputs, context = validate(root, args.metadata.resolve(), args.archive.resolve(), args.local_inventory.resolve())
        if args.adopt:
            adopt(root, output, receipt, outputs, context)
        else:
            write_immutable_outputs(output, outputs)
        print(json.dumps({"status": "adopted" if args.adopt else "validated_read_only",
                          "run_id": receipt["run_id"], "last_component": receipt["local_inventory"]["last_component"],
                          "components": receipt["local_inventory"]["components"],
                          "default_audited_declarations": receipt["default_audited_declarations"],
                          "bound_component_declarations": receipt["local_inventory"]["exact_bound_declarations"],
                          "python_job_conclusion": receipt["python_job"]["conclusion"],
                          "publication_guard_failures": receipt["python_job"]["publication_guard"]["failures"],
                          "overall_ci_success_claimed": False}, indent=2))
        return 0
    except (ValidationError, KeyError, TypeError, ValueError, OSError, zipfile.BadZipFile) as error:
        print("Hosted snapshot validation refused: " + str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
