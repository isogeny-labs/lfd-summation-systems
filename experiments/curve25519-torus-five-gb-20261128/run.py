#!/usr/bin/env python3
"""Serial, source-pinned GB-stage replay with fail-closed host preflight."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import resource
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "curve25519-torus-five-solver-20261128"
MANIFEST = SOURCE / "manifest.json"
MANIFEST_SHA = "7c09bc9243e6c5f36bb53ec17c9b16a227bb0caca1858a24c9b3e2574d89d92c"
CAP_SECONDS = 30
MIN_IDLE_PERCENT = 65.0
ORDER = ("torus_direct", "torus_circuit", "random_direct")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat()


def append_jsonl(path: Path, value: dict) -> None:
    with path.open("a") as f:
        f.write(json.dumps(value, sort_keys=True) + "\n")
        f.flush()
        os.fsync(f.fileno())


def preflight() -> dict:
    top = subprocess.run(["top", "-l", "1", "-n", "0"],
                         capture_output=True, text=True, check=True)
    match = re.search(r"CPU usage:.*?([\d.]+)% idle", top.stdout)
    assert match is not None, "Cannot parse macOS idle CPU"
    idle = float(match.group(1))
    ps = subprocess.run(["ps", "-axo", "pid=,comm="],
                        capture_output=True, text=True, check=True)
    competitors = []
    for line in ps.stdout.splitlines():
        parts = line.strip().split(None, 1)
        if len(parts) != 2:
            continue
        pid, command = int(parts[0]), parts[1]
        if pid == os.getpid():
            continue
        name = Path(command).name
        if (name in {"msolve", "cargo", "rustc"}
                or "/data/solver/" in command
                or "/data/collection/" in command):
            competitors.append({"pid": pid, "command": command})
    return {"utc": now(), "idle_cpu_percent": idle,
            "minimum_idle_percent": MIN_IDLE_PERCENT,
            "competitors": competitors,
            "qualified": idle >= MIN_IDLE_PERCENT and not competitors}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--preflight", action="store_true")
    args = parser.parse_args()
    assert digest(MANIFEST) == MANIFEST_SHA
    manifest = json.loads(MANIFEST.read_text())
    systems = manifest["systems"]
    assert [(row["kind"], row["branch"]) for row in systems] == [
        (kind, branch) for kind in ORDER for branch in range(4)]
    for row in systems:
        assert digest(SOURCE / row["file"]) == row["sha256"]
    binary_name = shutil.which("msolve")
    assert binary_name is not None
    binary = Path(binary_name).resolve()
    version = subprocess.run([str(binary), "-V"], capture_output=True,
                             text=True, check=True)
    version_text = version.stdout + version.stderr
    assert "0.11.0" in version_text, version_text
    session = {
        "schema": "curve25519-torus-five-gb-session/v1",
        "protocol_sha256": digest(HERE / "PROTOCOL.md"),
        "runner_sha256": digest(Path(__file__)),
        "source_manifest_sha256": digest(MANIFEST),
        "binary": str(binary), "binary_sha256": digest(binary),
        "version": version_text.strip(),
        "command_flags": ["-g", "2", "-c", "0", "-v", "2", "-t", "1"],
        "timeout_seconds": CAP_SECONDS,
    }
    session_path = HERE / "session.json"
    if session_path.exists():
        assert json.loads(session_path.read_text()) == session
    else:
        session_path.write_text(json.dumps(session, indent=2, sort_keys=True) + "\n")
    check = preflight()
    append_jsonl(HERE / "prechecks.jsonl", check)
    print(json.dumps(check, sort_keys=True), flush=True)
    if args.preflight or not check["qualified"]:
        return 0 if args.preflight else 2

    raw = HERE / "raw"
    raw.mkdir(exist_ok=True)
    index = HERE / "runs.jsonl"
    done = {}
    if index.exists():
        for line in index.read_text().splitlines():
            row = json.loads(line)
            key = (row["kind"], row["branch"])
            assert key not in done
            done[key] = row
            for label in ("stdout", "stderr", "output"):
                path = row[label]
                if path is not None:
                    assert digest(HERE / path) == row[label + "_sha256"]
    for item in systems:
        key = (item["kind"], item["branch"])
        if key in done:
            continue
        check = preflight()
        append_jsonl(HERE / "prechecks.jsonl", check)
        if not check["qualified"]:
            print(json.dumps({"stopped_before": key, "preflight": check}), flush=True)
            return 2
        stem = f"{key[0]}_branch{key[1]}"
        stdout_path = raw / f"{stem}.stdout.txt"
        stderr_path = raw / f"{stem}.stderr.txt"
        output_path = raw / f"{stem}.out.txt"
        assert not stdout_path.exists() and not stderr_path.exists() and not output_path.exists()
        command = [str(binary), "-f", str(SOURCE / item["file"]),
                   "-o", str(output_path), "-g", "2", "-c", "0",
                   "-v", "2", "-t", "1"]
        usage_before = resource.getrusage(resource.RUSAGE_CHILDREN)
        started = now()
        start = time.perf_counter()
        timed_out = False
        with stdout_path.open("wb") as stdout, stderr_path.open("wb") as stderr:
            proc = subprocess.Popen(command, stdout=stdout, stderr=stderr)
            try:
                returncode = proc.wait(timeout=CAP_SECONDS)
            except subprocess.TimeoutExpired:
                proc.kill()
                returncode = proc.wait()
                timed_out = True
        elapsed = time.perf_counter()-start
        usage_after = resource.getrusage(resource.RUSAGE_CHILDREN)
        row = {
            "kind": key[0], "branch": key[1], "status":
                "censored_timeout" if timed_out else ("completed" if returncode == 0 else "solver_error"),
            "input": str((SOURCE / item["file"]).relative_to(HERE.parent)),
            "input_sha256": item["sha256"], "command": command,
            "started_utc": started, "ended_utc": now(),
            "wall_seconds": elapsed,
            "child_user_seconds": usage_after.ru_utime-usage_before.ru_utime,
            "child_system_seconds": usage_after.ru_stime-usage_before.ru_stime,
            "returncode": returncode, "timeout_seconds": CAP_SECONDS,
            "preflight": check,
        }
        for label, path in (("stdout", stdout_path), ("stderr", stderr_path),
                            ("output", output_path)):
            row[label] = str(path.relative_to(HERE)) if path.exists() else None
            row[label + "_sha256"] = digest(path) if path.exists() else None
        append_jsonl(index, row)
        print(json.dumps({"kind": key[0], "branch": key[1],
                          "status": row["status"], "wall_seconds": elapsed}), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
