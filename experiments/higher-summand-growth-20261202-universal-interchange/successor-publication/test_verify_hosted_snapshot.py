"""Synthetic provenance/refusal tests. No Lean or hosted proof is executed.

Temporary Git commits and synthetic audit logs exercise only the validator's
evidence and write boundaries. They are not mathematical qualification records.
"""
from __future__ import annotations

import contextlib
import copy
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest import mock
import zipfile


HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[2]
SPEC = importlib.util.spec_from_file_location("successor_snapshot_validator", HERE / "verify_hosted_snapshot.py")
V = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(V)


def answers(names):
    return "".join(f"'{n}' depends on axioms: [propext]\n" for n in names)


class Fixture:
    def __init__(self, base: Path, last=40):
        self.root, self.incoming, self.output = base / "repo", base / "incoming", base / "validation"
        self.root.mkdir(parents=True)
        self.incoming.mkdir()
        self.last = last
        self.git("init", "-q")
        self.git("config", "user.name", "Synthetic validator fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.write("formal/lean-toolchain", b"leanprover/lean4:v4.19.0\n")
        self.write("formal/lake-manifest.json", (PROJECT / "formal/lake-manifest.json").read_bytes())
        self.write("formal/lakefile.toml", b'name = "synthetic_fixture"\n')
        for name in V.FROZEN_VERIFIERS:
            self.write(name, (PROJECT / name).read_bytes())
        self.write(".github/workflows/ci.yml", b"# Isolated synthetic fixture, never run by CI.\n")
        self.write("formal/ICFallDegrees/GeneratedPrimeUpper.lean", b"-- Synthetic fixture only.\n")
        old_names = [V.HEADLINE] + [f"Synthetic.old{i}" for i in range(1, 679)]
        new_names = old_names + (V.ADDITIONS if last == 49 else [])
        self.write("formal/ICFallDegrees/Audit.lean", ("import ICFallDegrees\n" + "".join(f"#print axioms {n}\n" for n in new_names)).encode())
        components, evidence = [], {}
        imports = []
        for number in range(12, last + 1):
            names = V.ADDITIONS[:3] if number == 48 else V.ADDITIONS[3:] if number == 49 else [f"Synthetic.n{number}"]
            module = f"ICFallDegrees.FixtureN{number}"
            source_path = "formal/" + module.replace(".", "/") + ".lean"
            source = ("-- Synthetic control-flow fixture; no Lean execution.\n" + "".join(f"#print axioms {n}\n" for n in names)).encode()
            self.write(source_path, source)
            imports.append("import " + module + "\n")
            lane = f"experiments/fixture/n{number}-synthetic"
            summary_path, log_path, review_path = (lane + "/" + n for n in ["summary.json", "compile.log", "INDEPENDENT_REVIEW.md"])
            ax = {n: ["propext"] for n in names}
            summary = {"exit_code": 0, "source_sha256": V.digest(source), "declaration_count": len(names), "declaration_axioms": ax}
            log = ("$ synthetic fixture; not a Lean execution\n" + answers(names)).encode()
            review = ("Synthetic receipt fixture " + V.digest(source) + "\n").encode()
            self.write(summary_path, V.json_bytes(summary))
            self.write(log_path, log)
            self.write(review_path, review)
            for name in [source_path, summary_path, log_path, review_path]:
                evidence[name] = V.digest((self.root / name).read_bytes())
            components.append({
                "component": f"n{number}-synthetic", "source": source_path, "source_sha256": V.digest(source),
                "source_git_blob_sha1": hashlib.sha1(b"blob " + str(len(source)).encode() + b"\0" + source).hexdigest(),
                "declarations": len(names), "audited_declaration_names": names, "declaration_axioms": ax,
                "compiler_exit_code": 0, "summary": summary_path, "summary_sha256": evidence[summary_path],
                "compile_log": log_path, "compile_log_sha256": evidence[log_path],
                "independent_review": review_path, "independent_review_sha256": evidence[review_path],
                "direct_project_dependency_sha256": {},
            })
        self.write("formal/ICFallDegrees.lean", "".join(imports).encode())
        self.inventory_path = self.root / f"experiments/fixture/successor-local-qualification-n{last}.json"
        count = sum(c["declarations"] for c in components)
        inventory = {
            "schema": f"isogeny-labs.successor-local-qualification/v{3 if last == 40 else 4}",
            "status": "passed", "lean_version": "4.19.0", "mathlib_revision": V.MATHLIB_REV,
            "lake_manifest_sha256": V.MANIFEST_SHA, "permitted_axioms": sorted(V.ALLOWED),
            "modules": len(components), "audited_declarations": count, "unique_audited_declarations": count,
            "components": components, "all_verified_file_sha256": evidence,
        }
        self.write(self.inventory_path.relative_to(self.root).as_posix(), V.json_bytes(inventory))
        library = sorted(p.relative_to(self.root).as_posix() for p in (self.root / "formal/ICFallDegrees").glob("*.lean"))
        top = sorted(p.relative_to(self.root).as_posix() for p in (self.root / "formal").glob("*.lean"))
        lean_files = library + top
        hashed = {n: V.digest((self.root / n).read_bytes()) for n in lean_files + sorted(V.CONFIGS)}
        self.report = {
            "lean_version": V.LEAN_VERSION, "mathlib_revision": V.MATHLIB_REV, "build": "passed",
            "allowed_foundational_axioms": sorted(V.ALLOWED), "project_axioms": [], "placeholders": [],
            "native_decide_used": False, "untouched_claim": {"value": "must not change"},
            "source_sha256": {**hashed, "scripts/verify_lean_fall_degrees.py": V.digest((self.root / "scripts/verify_lean_fall_degrees.py").read_bytes())},
            "audited_declarations": {n: ["propext"] for n in new_names},
        }
        original = copy.deepcopy(self.report)
        original["audited_declarations"] = {n: ["propext"] for n in old_names}
        original["source_sha256"]["formal/lakefile.toml"] = "0" * 64
        self.write(V.CANONICAL + "verification.json", V.json_bytes(original))
        self.write(V.CANONICAL + "axioms.log", answers(old_names).encode())
        self.write(V.CANONICAL + "build.log", b"Original synthetic canonical build log.\n")
        printing = {n: V.source_prints((self.root / n).read_bytes()) for n in lean_files if V.source_prints((self.root / n).read_bytes())}
        all_axioms = {name: ["propext"] for names in printing.values() for name in names}
        modules = ["ICFallDegrees", "PaddedResultantProof"] + ["ICFallDegrees." + Path(n).stem for n in library]
        self.all_report = {
            "lean_version": V.LEAN_VERSION, "mathlib_revision": V.MATHLIB_REV, "build": "passed",
            "allowed_foundational_axioms": sorted(V.ALLOWED), "other_axioms": [],
            "source_sha256": hashed, "files_with_print_axioms": {n: len(v) for n, v in printing.items()},
            "audited_declarations": len(all_axioms), "axioms_by_declaration": all_axioms,
            "modules_built": len(modules), "library_files": len(library), "top_level_files": len(top),
            "headline": {V.HEADLINE: ["propext"]},
        }
        all_log = "".join("$ lake env lean " + str(Path(n).relative_to("formal")) + "\n" + answers(names)
                          + "\n[exit 0, 0 s]\n\n" for n, names in printing.items())
        builds = "$ lake build ICFallDegrees.GeneratedPrimeUpper\nBuild completed successfully.\n[exit 0, 0 s]\n\n"
        builds += "$ lake build " + " ".join(modules) + "\nBuild completed successfully.\n[exit 0, 0 s]\n"
        self.members = {
            V.ZIP_CANONICAL + "verification.json": V.json_bytes(self.report),
            V.ZIP_CANONICAL + "build.log": b"Build completed successfully.\n",
            V.ZIP_CANONICAL + "axioms.log": answers(new_names).encode(),
            V.ZIP_ALL + "summary.json": V.json_bytes(self.all_report),
            V.ZIP_ALL + "build.log": builds.encode(), V.ZIP_ALL + "axioms.log": all_log.encode(),
        }
        self.git("add", ".")
        self.git("commit", "-qm", "Synthetic provenance fixture; no Lean execution")
        commit = self.git("rev-parse", "HEAD").decode().strip()
        lean_steps = [{"name": n, "status": "completed", "conclusion": "success"} for n in [
            "Build everything", "Source scan, Mathlib pin check and axiom audit", "Every module and every printed axiom list", "Keep the audit"]]
        guard_failures = ["ic-lean:source_sha256:formal/lakefile.toml"]
        if last == 49:
            guard_failures.append("audit declarations match source")
        guard = {"status": "failed", "scope": "artifact consistency only; synthetic fixture, not Lean",
                 "failures": guard_failures, "checks": 459}
        checkout = "[command]/usr/bin/git log -1 --format=%H\n" + commit + "\n"
        lean_log = (checkout + "python3 scripts/verify_lean_fall_degrees.py\npython3 scripts/lean_check_all.py\n").encode()
        python_log = (checkout + "python scripts/check_publication_artifacts.py\n" + json.dumps(guard, indent=2) + "\n").encode()
        (self.incoming / "lean.log").write_bytes(lean_log)
        (self.incoming / "python.log").write_bytes(python_log)
        self.metadata = {
            "repository": V.REPOSITORY, "run_id": 1, "published_head": commit, "tested_checkout": commit, "lean_job_id": 101,
            "artifact": {"id": 201, "name": "lean-audit", "workflow_run": {"id": 1, "head_sha": commit}},
            "lean_job_log": {"path": "lean.log", "sha256": V.digest(lean_log)},
            "python_job_log": {"path": "python.log", "sha256": V.digest(python_log)},
            "jobs": [
                {"id": 101, "name": "Lean build and axiom audit", "run_id": 1, "status": "completed", "conclusion": "success", "steps": lean_steps},
                {"id": 102, "name": "Python self-tests", "run_id": 1, "status": "completed", "conclusion": "failure", "steps": [
                    {"name": "Saved hashes, audit report, sweep counts, submission abstract and PDF metadata", "conclusion": "failure", "status": "completed"}]},
                {"id": 103, "name": "check", "run_id": 1, "status": "completed", "conclusion": "failure", "steps": []},
            ],
        }
        self.metadata_path, self.archive_path = self.incoming / "metadata.json", self.incoming / "archive.zip"
        self.repack()

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, stderr=subprocess.STDOUT)

    def write(self, name, raw):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)

    def repack(self):
        data = io.BytesIO()
        with zipfile.ZipFile(data, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for name, payload in self.members.items():
                archive.writestr(name, payload)
        raw = data.getvalue()
        self.archive_path.write_bytes(raw)
        self.metadata["artifact"].update(size_in_bytes=len(raw), digest="sha256:" + V.digest(raw))
        self.metadata_path.write_bytes(V.json_bytes(self.metadata))

    def validate(self):
        return V.validate(self.root, self.metadata_path, self.archive_path, self.inventory_path)

    def canonical(self):
        return {n: (self.root / V.CANONICAL / n).read_bytes() for n in V.CANONICAL_NAMES}

    def run(self, adopt=False):
        args = ["--metadata", str(self.metadata_path), "--archive", str(self.archive_path),
                "--local-inventory", str(self.inventory_path), "--output-dir", str(self.output), "--repo-root", str(self.root)]
        if adopt:
            args.append("--adopt")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            status = V.main(args)
        return status, out.getvalue(), err.getvalue()


class HostedSnapshotTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="hosted-snapshot-test-")
        self.addCleanup(self.temporary.cleanup)
        self.fixture = Fixture(Path(self.temporary.name))

    def test_historical_read_only_ignores_newer_current_sources(self):
        f = self.fixture
        before = f.canonical()
        f.write("formal/ICFallDegrees/NewerUntracked.lean", b"-- Newer source, outside historical snapshot.\n")
        status, _, err = f.run()
        self.assertEqual(status, 0, err)
        self.assertEqual(f.canonical(), before)
        receipt = json.loads((f.output / "validation-receipt.json").read_bytes())
        self.assertEqual(receipt["local_inventory"]["components"], 29)
        self.assertEqual(receipt["default_audited_declarations"], 679)
        self.assertEqual(receipt["python_job"]["conclusion"], "failure")
        self.assertFalse(receipt["overall_ci_success_claimed"])
        self.assertEqual(f.run()[0], 0)

    def test_adoption_refuses_newer_current_sources_without_writes(self):
        f = self.fixture
        before = f.canonical()
        f.write("formal/ICFallDegrees/NewerUntracked.lean", b"-- Newer source.\n")
        status, _, err = f.run(adopt=True)
        self.assertEqual(status, 1)
        self.assertIn("complete current source identity", err)
        self.assertEqual(f.canonical(), before)
        self.assertFalse(f.output.exists())

    def test_ignored_source_cannot_bypass_adoption_identity(self):
        f = self.fixture
        with (f.root / ".git/info/exclude").open("a") as stream:
            stream.write("\nformal/ICFallDegrees/IgnoredNewer.lean\n")
        f.write("formal/ICFallDegrees/IgnoredNewer.lean", b"-- Ignored by Git, still a real source.\n")
        before = f.canonical()
        status, _, err = f.run(adopt=True)
        self.assertEqual(status, 1)
        self.assertIn("IgnoredNewer.lean", err)
        self.assertEqual(f.canonical(), before)

    def test_exact_adoption_preserves_original_bytes(self):
        f = self.fixture
        before = f.canonical()
        status, _, err = f.run(adopt=True)
        self.assertEqual(status, 0, err)
        for name in V.CANONICAL_NAMES:
            self.assertEqual(f.canonical()[name], f.members[V.ZIP_CANONICAL + name])
            self.assertEqual((f.output / "canonical-before" / name).read_bytes(), before[name])
        self.assertTrue((f.output / "adoption-receipt.json").exists())

    def test_replacement_failure_restores_originals_and_has_no_success_receipt(self):
        f = self.fixture
        before = f.canonical()
        real_replace, calls = V.os.replace, []
        def fail_second(source, target):
            calls.append((source, target))
            if len(calls) == 2:
                raise OSError("synthetic second-file replacement failure")
            return real_replace(source, target)
        with mock.patch.object(V.os, "replace", side_effect=fail_second):
            status, _, err = f.run(adopt=True)
        self.assertEqual(status, 1)
        self.assertIn("synthetic second-file replacement failure", err)
        self.assertEqual(f.canonical(), before)
        self.assertFalse((f.output / "adoption-receipt.json").exists())
        for name in V.CANONICAL_NAMES:
            self.assertEqual((f.output / "canonical-before" / name).read_bytes(), before[name])

    def test_n49_accepts_only_the_ten_exact_new_audits(self):
        f = Fixture(Path(self.temporary.name) / "n49", last=49)
        receipt, _, _ = f.validate()
        self.assertEqual(receipt["default_audited_declarations"], 689)
        self.assertEqual(set(receipt["new_default_audited_names"]), set(V.ADDITIONS))
        self.assertEqual(receipt["local_inventory"]["components"], 38)

    def test_refuses_archive_digest_mismatch(self):
        f = self.fixture
        f.archive_path.write_bytes(f.archive_path.read_bytes() + b"changed")
        with self.assertRaisesRegex(V.ValidationError, "byte count"):
            f.validate()

    def test_refuses_extra_archive_member(self):
        f = self.fixture
        f.members["unexpected.txt"] = b"extra"
        f.repack()
        with self.assertRaisesRegex(V.ValidationError, "six expected"):
            f.validate()

    def test_refuses_duplicate_archive_member(self):
        f = self.fixture
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)
            with zipfile.ZipFile(f.archive_path, "a") as archive:
                name = next(iter(f.members))
                archive.writestr(name, f.members[name])
        raw = f.archive_path.read_bytes()
        artifact = {"size_in_bytes": len(raw), "digest": "sha256:" + V.digest(raw)}
        with self.assertRaisesRegex(V.ValidationError, "six expected"):
            V.read_archive(raw, artifact)

    def test_refuses_wrong_source_hash(self):
        f = self.fixture
        report = copy.deepcopy(f.report)
        report["source_sha256"]["formal/ICFallDegrees/FixtureN12.lean"] = "0" * 64
        f.members[V.ZIP_CANONICAL + "verification.json"] = V.json_bytes(report)
        f.repack()
        with self.assertRaisesRegex(V.ValidationError, "Hosted source hash differs"):
            f.validate()

    def test_refuses_nonzero_audit_exit(self):
        f = self.fixture
        f.members[V.ZIP_ALL + "axioms.log"] = f.members[V.ZIP_ALL + "axioms.log"].replace(b"[exit 0,", b"[exit 1,", 1)
        f.repack()
        with self.assertRaisesRegex(V.ValidationError, "Nonzero hosted command"):
            f.validate()

    def test_refuses_missing_audit_block(self):
        f = self.fixture
        raw = f.members[V.ZIP_ALL + "axioms.log"]
        end = raw.index(b"[exit 0, 0 s]\n\n") + len(b"[exit 0, 0 s]\n\n")
        f.members[V.ZIP_ALL + "axioms.log"] = raw[end:]
        f.repack()
        with self.assertRaisesRegex(V.ValidationError, "file count"):
            f.validate()

    def test_refuses_misnamed_component_answer(self):
        f = self.fixture
        f.members[V.ZIP_ALL + "axioms.log"] = f.members[V.ZIP_ALL + "axioms.log"].replace(b"'Synthetic.n12'", b"'Synthetic.other12'")
        f.repack()
        with self.assertRaisesRegex(V.ValidationError, "source/audit name"):
            f.validate()

    def test_refuses_mutated_local_inventory(self):
        f = self.fixture
        data = json.loads(f.inventory_path.read_bytes())
        data["components"][0]["source_sha256"] = "0" * 64
        f.inventory_path.write_bytes(V.json_bytes(data))
        with self.assertRaisesRegex(V.ValidationError, "differs from immutable tested Git inventory"):
            f.validate()

    def test_refuses_non_source_claim_change(self):
        f = self.fixture
        report = copy.deepcopy(f.report)
        report["untouched_claim"]["value"] = "silently changed"
        f.members[V.ZIP_CANONICAL + "verification.json"] = V.json_bytes(report)
        f.repack()
        with self.assertRaisesRegex(V.ValidationError, "Non-source/non-audit"):
            f.validate()

    def test_refuses_changed_old_axioms_even_when_new_logs_and_reports_agree(self):
        f = self.fixture
        name = "Synthetic.old1"
        report, all_report = copy.deepcopy(f.report), copy.deepcopy(f.all_report)
        report["audited_declarations"][name] = ["Classical.choice"]
        all_report["axioms_by_declaration"][name] = ["Classical.choice"]
        f.members[V.ZIP_CANONICAL + "verification.json"] = V.json_bytes(report)
        f.members[V.ZIP_ALL + "summary.json"] = V.json_bytes(all_report)
        old = f"'{name}' depends on axioms: [propext]".encode()
        new = f"'{name}' depends on axioms: [Classical.choice]".encode()
        for member in [V.ZIP_CANONICAL + "axioms.log", V.ZIP_ALL + "axioms.log"]:
            f.members[member] = f.members[member].replace(old, new)
        f.repack()
        with self.assertRaisesRegex(V.ValidationError, "old canonical axiom answer changed"):
            f.validate()

    def test_refuses_unsupported_axiom(self):
        with self.assertRaisesRegex(V.ValidationError, "Unapproved foundational"):
            V.axiom_answers("'Some.result' depends on axioms: [propext, extraAxiom]")

    def test_refuses_conflicting_repeated_answer(self):
        with self.assertRaisesRegex(V.ValidationError, "Conflicting repeated"):
            V.answer_map([("Some.result", ["propext"]), ("Some.result", [])])

    def test_refuses_wrong_artifact_run(self):
        f = self.fixture
        f.metadata["artifact"]["workflow_run"]["id"] = 2
        f.repack()
        with self.assertRaisesRegex(V.ValidationError, "run/head"):
            f.validate()

    def test_refuses_wrong_actual_checkout_log(self):
        f = self.fixture
        log = (f.incoming / "lean.log").read_bytes().replace(f.metadata["tested_checkout"].encode(), b"0" * 40)
        (f.incoming / "lean.log").write_bytes(log)
        f.metadata["lean_job_log"]["sha256"] = V.digest(log)
        f.repack()
        with self.assertRaisesRegex(V.ValidationError, "actual tested checkout"):
            f.validate()

    def test_refuses_differing_evidence_before_canonical_write(self):
        f = self.fixture
        before = f.canonical()
        f.output.mkdir()
        target = f.output / "hosted-all-module-axioms.log"
        target.write_bytes(b"existing immutable evidence\n")
        status, _, err = f.run(adopt=True)
        self.assertEqual(status, 1)
        self.assertIn("Refusing to overwrite differing evidence", err)
        self.assertEqual(f.canonical(), before)
        self.assertEqual(target.read_bytes(), b"existing immutable evidence\n")
        self.assertEqual(list(f.output.iterdir()), [target])

    def test_refuses_duplicate_json_keys(self):
        with self.assertRaisesRegex(V.ValidationError, "Duplicate JSON key"):
            V.load_json(b'{"build":"failed","build":"passed"}')

    def test_output_path_cannot_alias_canonical_directory(self):
        f = self.fixture
        f.output = f.root / "formal" / ".." / "experiments" / "ic-lean"
        before = f.canonical()
        status, _, err = f.run()
        self.assertEqual(status, 1)
        self.assertIn("overlaps protected", err)
        self.assertEqual(f.canonical(), before)


if __name__ == "__main__":
    unittest.main(verbosity=2)
