#!/usr/bin/env python3
"""Build and measure the frozen native direct pair-table control."""

import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import tempfile
import time

HERE = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    source = HERE / "native_direct.cpp"
    input_path = HERE / "native_input.txt"
    frozen = HERE / "results.json"
    with tempfile.TemporaryDirectory(prefix="hamming-native-") as temp:
        binary = Path(temp) / "native_direct"
        command = ["c++", "-std=c++20", "-O3", "-DNDEBUG", str(source),
                   "-o", str(binary)]
        subprocess.run(command, check=True)
        runs = []
        for repetition, order in enumerate(((17, 19), (19, 17), (17, 19))):
            for n in order:
                start = time.perf_counter()
                process = subprocess.run([str(binary), str(input_path), str(n)],
                                         text=True, capture_output=True)
                outer_wall = time.perf_counter()-start
                entry = {"repetition": repetition, "n": n,
                         "exit_code": process.returncode,
                         "outer_wall_seconds": outer_wall,
                         "stdout": process.stdout, "stderr": process.stderr}
                if process.returncode:
                    runs.append(entry)
                    (HERE / "native_runs.json").write_text(json.dumps(runs, indent=2)+"\n")
                    raise RuntimeError(f"native degree {n} failed: {process.stderr}")
                parsed = json.loads(process.stdout)
                assert parsed["n"] == n and parsed["targets_checked"] == 12
                entry["metrics"] = parsed
                runs.append(entry)
        report = {
            "schema": "hamming-w3-native-direct.v1",
            "source_sha256": digest(source),
            "input_sha256": digest(input_path),
            "frozen_json_sha256": digest(frozen),
            "binary_sha256": digest(binary),
            "compiler": subprocess.check_output(["c++", "--version"], text=True).splitlines()[0],
            "platform": platform.platform(),
            "build_command": ["c++", "-std=c++20", "-O3", "-DNDEBUG", "native_direct.cpp", "-o", "native_direct"],
            "runs": runs,
        }
        (HERE / "native_runs.json").write_text(json.dumps(report, indent=2)+"\n")
        for n in (17, 19):
            costs = [r["metrics"]["process_wall"] for r in runs if r["n"] == n]
            print(n, costs)


if __name__ == "__main__":
    main()
