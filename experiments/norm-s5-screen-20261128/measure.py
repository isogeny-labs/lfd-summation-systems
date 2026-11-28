#!/usr/bin/env python3
"""Frozen matched S5 norm versus O-aware S3 GB-stage replay."""

import argparse
import hashlib
import json
import resource
import subprocess
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASELINE = HERE.parent / "crossed-s3-solver-20261128"
CASES = ((3, 0, 1, 0), (4, 0, 1, 0), (4, 0, 1, 8), (5, 0, 1, 0))
REPETITIONS = 3
TIMEOUT = 20


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(candidate):
    old = {(r["n"], r["a"], r["b"], r["target"]): r
           for r in json.loads((BASELINE / "manifest.json").read_text())
           if r["arm"] == "tree"}
    version = subprocess.run(["msolve", "-V"], capture_output=True, text=True,
                             check=True).stdout.strip()
    assert "0.11.0" in version, version
    arms = ("tree", candidate)
    raw = HERE / ("raw" if candidate == "norm" else f"raw-{candidate}")
    raw.mkdir(exist_ok=True)
    records = []
    for n, a, b, target in CASES:
        if candidate == "reciprocal" and target != 0:
            continue
        key = (n, a, b, target)
        baseline = old[key]
        paths = {"tree": BASELINE / baseline["input"],
                 candidate: HERE / "inputs" /
                 f"n{n}_a{a}_b{b}_t{target}_{candidate}.ms"}
        assert digest(paths["tree"]) == baseline["sha256"]
        for repetition in range(REPETITIONS):
            for arm in arms[repetition % 2:] + arms[:repetition % 2]:
                source = paths[arm]
                tag = f"n{n}_a{a}_b{b}_t{target}_{arm}_r{repetition}"
                stdout_path, stderr_path = raw / f"{tag}.stdout", raw / f"{tag}.stderr"
                output_path = raw / f"{tag}.out"
                cmd = ["msolve", "-f", str(source), "-o", str(output_path),
                       "-v", "2", "-g", "2", "-c", "0", "-t", "1",
                       "--random-seed", "12345"]
                ru0 = resource.getrusage(resource.RUSAGE_CHILDREN)
                start = time.monotonic()
                try:
                    proc = subprocess.run(cmd, capture_output=True, timeout=TIMEOUT)
                    status = "completed" if proc.returncode == 0 else "error"
                    rc, out, err = proc.returncode, proc.stdout, proc.stderr
                except subprocess.TimeoutExpired as exc:
                    status, rc = "timeout_20s", None
                    out, err = exc.stdout or b"", exc.stderr or b""
                elapsed = time.monotonic() - start
                ru1 = resource.getrusage(resource.RUSAGE_CHILDREN)
                stdout_path.write_bytes(out)
                stderr_path.write_bytes(err)
                record = {"n": n, "a": a, "b": b, "target": target,
                          "arm": arm, "repetition": repetition,
                          "status": status, "returncode": rc,
                          "wall_s": elapsed,
                          "child_cpu_s": ru1.ru_utime + ru1.ru_stime -
                          ru0.ru_utime - ru0.ru_stime,
                          "input": str(source.relative_to(HERE.parent)),
                          "input_sha256": digest(source),
                          "stdout": str(stdout_path.relative_to(HERE)),
                          "stdout_sha256": digest(stdout_path),
                          "stderr": str(stderr_path.relative_to(HERE)),
                          "stderr_sha256": digest(stderr_path),
                          "output": str(output_path.relative_to(HERE))
                          if output_path.exists() else None,
                          "output_sha256": digest(output_path)
                          if output_path.exists() else None,
                          "msolve_version": version, "command": cmd,
                          "timeout_s": TIMEOUT, "stage": "groebner_basis_only"}
                records.append(record)
                run_file = (HERE / ("runs.json" if candidate == "norm"
                                    else f"runs-{candidate}.json"))
                run_file.write_text(json.dumps(records, indent=2) + "\n")
                print(json.dumps({k: record[k] for k in
                                  ("n", "a", "target", "arm", "repetition",
                                   "status", "wall_s")}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidate", choices=("norm", "onewitness",
                                                "reciprocal"),
                        default="norm")
    main(parser.parse_args().candidate)
