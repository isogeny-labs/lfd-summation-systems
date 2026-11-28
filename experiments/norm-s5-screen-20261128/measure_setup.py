#!/usr/bin/env python3
"""Frozen fresh-process, single-target input-generation replay."""

import hashlib
import json
import resource
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASELINE = HERE.parent / "crossed-s3-solver-20261128"
CASES = ((3, 0, 1, 0), (4, 0, 1, 0), (4, 0, 1, 8), (5, 0, 1, 0))
REPETITIONS = 10


def digest_bytes(value):
    return hashlib.sha256(value).hexdigest()


def main():
    source = json.loads((BASELINE / "manifest.json").read_text())
    baseline = {(row["n"], row["a"], row["b"], row["target"]): row
                for row in source if row["arm"] == "tree"}
    records = []
    for case in CASES:
        n, a, b, target = case
        arms = ("tree", "onewitness", "reciprocal") if target == 0 \
            else ("tree", "onewitness")
        for rep in range(REPETITIONS):
            ordered = arms[rep % len(arms):] + arms[:rep % len(arms)]
            for arm in ordered:
                name = f"n{n}_a{a}_b{b}_t{target}_{arm}.ms"
                frozen = (BASELINE / baseline[case]["input"] if arm == "tree"
                          else HERE / "inputs" / name)
                frozen_hash = digest_bytes(frozen.read_bytes())
                with tempfile.TemporaryDirectory(prefix="cold-norm-") as tmp:
                    cmd = [sys.executable, str(HERE / "cold_generate.py"),
                           "--candidate", arm, "--case", *map(str, case),
                           "--output-dir", tmp]
                    ru0 = resource.getrusage(resource.RUSAGE_CHILDREN)
                    start = time.monotonic()
                    try:
                        proc = subprocess.run(cmd, capture_output=True,
                                              timeout=20)
                        status = "completed" if proc.returncode == 0 else "error"
                        rc = proc.returncode
                        out, err = proc.stdout, proc.stderr
                    except subprocess.TimeoutExpired as exc:
                        status, rc = "timeout_20s", None
                        out, err = exc.stdout or b"", exc.stderr or b""
                    elapsed = time.monotonic() - start
                    ru1 = resource.getrusage(resource.RUSAGE_CHILDREN)
                    generated = Path(tmp) / name
                    generated_hash = (digest_bytes(generated.read_bytes())
                                      if generated.is_file() else None)
                    if status == "completed" and generated_hash != frozen_hash:
                        status = "hash_mismatch"
                    record = {"n": n, "a": a, "b": b, "target": target,
                              "arm": arm, "repetition": rep,
                              "status": status, "returncode": rc,
                              "wall_s": elapsed,
                              "child_cpu_s": ru1.ru_utime + ru1.ru_stime -
                              ru0.ru_utime - ru0.ru_stime,
                              "command": cmd, "python_version": sys.version,
                              "frozen_input": str(frozen.relative_to(HERE.parent)),
                              "frozen_sha256": frozen_hash,
                              "generated_sha256": generated_hash,
                              "stdout_sha256": digest_bytes(out),
                              "stderr_sha256": digest_bytes(err),
                              "stderr_excerpt": err.decode(errors="replace")[-1000:],
                              "timeout_s": 20}
                    records.append(record)
                    (HERE / "setup-runs.json").write_text(
                        json.dumps(records, indent=2) + "\n")
                    print(json.dumps({k: record[k] for k in
                                      ("n", "target", "arm", "repetition",
                                       "status", "wall_s")}), flush=True)


if __name__ == "__main__":
    main()
