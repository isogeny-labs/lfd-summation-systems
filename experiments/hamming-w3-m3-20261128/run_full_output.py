#!/usr/bin/env python3
"""Time the complete-output native collector on the frozen target stream."""

import hashlib
import json
from pathlib import Path
import platform
import subprocess
import tempfile
import time

HERE = Path(__file__).resolve().parent


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def main():
    source = HERE / "native_full_output.cpp"
    inherited_source = HERE / "native_direct.cpp"
    inp = HERE / "native_input.txt"
    frozen = HERE / "results.json"
    with tempfile.TemporaryDirectory(prefix="hamming-full-") as temporary:
        binary = Path(temporary) / "full_output"
        subprocess.run(["c++", "-std=c++20", "-O3", "-DNDEBUG",
                        str(source), "-o", str(binary)], check=True)
        runs = []
        canonical = {}
        for repetition, order in enumerate(((17, 19), (19, 17), (17, 19))):
            for n in order:
                path = Path(temporary) / f"rows-n{n}-rep{repetition}.txt"
                start = time.perf_counter()
                process = subprocess.run([str(binary), str(inp), str(n), str(path)],
                                         capture_output=True, text=True)
                outer_wall = time.perf_counter() - start
                entry = {"repetition": repetition, "n": n,
                         "exit_code": process.returncode,
                         "stdout": process.stdout, "stderr": process.stderr,
                         "outer_wall_seconds": outer_wall}
                if process.returncode:
                    runs.append(entry)
                    raise RuntimeError(f"full-output run failed: {entry}")
                metrics = json.loads(process.stdout)
                assert metrics["n"] == n and metrics["targets_checked"] == 12
                raw = path.read_bytes()
                assert len(raw.splitlines()) == metrics["rows_emitted"]
                entry["metrics"] = metrics
                entry["rows_sha256"] = sha(raw)
                entry["rows_bytes"] = len(raw)
                if n not in canonical:
                    canonical[n] = raw
                else:
                    assert raw == canonical[n], f"row set changed at n={n}"
                runs.append(entry)
        for n, raw in canonical.items():
            (HERE / f"full_rows_n{n}.txt").write_bytes(raw)
        report = {
            "schema": "hamming-w3-full-output.v1",
            "source_sha256": sha(source.read_bytes()),
            "inherited_source_sha256": sha(inherited_source.read_bytes()),
            "input_sha256": sha(inp.read_bytes()),
            "frozen_json_sha256": sha(frozen.read_bytes()),
            "binary_sha256": sha(binary.read_bytes()),
            "compiler": subprocess.check_output(["c++", "--version"], text=True).splitlines()[0],
            "platform": platform.platform(),
            "build_command": ["c++", "-std=c++20", "-O3", "-DNDEBUG",
                              "native_full_output.cpp", "-o", "full_output"],
            "runs": runs,
        }
        (HERE / "full_output_runs.json").write_text(json.dumps(report, indent=2)+"\n")
        for n in (17, 19):
            print(n, canonical[n].count(b"\n"), sha(canonical[n]))


if __name__ == "__main__":
    main()
