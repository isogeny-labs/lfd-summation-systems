#!/usr/bin/env python3
"""Fresh-process cold pair-table replay on the four frozen queries."""

import hashlib
import json
import resource
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASES = ((3, 0, 1, 0), (4, 0, 1, 0), (4, 0, 1, 8), (5, 0, 1, 0))
REPETITIONS = 10


def digest(value):
    return hashlib.sha256(value).hexdigest()


def main():
    raw = HERE / "raw-mitm"
    raw.mkdir(exist_ok=True)
    records = []
    for rep in range(REPETITIONS):
        for case in CASES[rep % len(CASES):] + CASES[:rep % len(CASES)]:
            n, a, b, target = case
            tag = f"n{n}_a{a}_b{b}_t{target}_r{rep}"
            output = raw / f"{tag}.json"
            cmd = [sys.executable, str(HERE / "direct_mitm.py"),
                   "--case", *map(str, case), "--output", str(output)]
            ru0 = resource.getrusage(resource.RUSAGE_CHILDREN)
            start = time.monotonic()
            try:
                proc = subprocess.run(cmd, capture_output=True, timeout=20)
                status = "completed" if proc.returncode == 0 else "error"
                rc, out, err = proc.returncode, proc.stdout, proc.stderr
            except subprocess.TimeoutExpired as exc:
                status, rc = "timeout_20s", None
                out, err = exc.stdout or b"", exc.stderr or b""
            elapsed = time.monotonic() - start
            ru1 = resource.getrusage(resource.RUSAGE_CHILDREN)
            record = {"n": n, "a": a, "b": b, "target": target,
                      "repetition": rep, "status": status, "returncode": rc,
                      "wall_s": elapsed,
                      "child_cpu_s": ru1.ru_utime + ru1.ru_stime -
                      ru0.ru_utime - ru0.ru_stime,
                      "output": str(output.relative_to(HERE))
                      if output.is_file() else None,
                      "output_sha256": digest(output.read_bytes())
                      if output.is_file() else None,
                      "stdout_sha256": digest(out),
                      "stderr_sha256": digest(err),
                      "stderr_excerpt": err.decode(errors="replace")[-1000:],
                      "command": cmd, "python_version": sys.version,
                      "timeout_s": 20}
            records.append(record)
            (HERE / "mitm-runs.json").write_text(json.dumps(records, indent=2) + "\n")
            print(json.dumps({k: record[k] for k in
                              ("n", "target", "repetition", "status", "wall_s")}),
                  flush=True)


if __name__ == "__main__":
    main()
