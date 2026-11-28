#!/usr/bin/env python3
"""Frozen N19 O-aware tree/one-witness and direct pair-table replay."""
from __future__ import annotations

from collections import defaultdict
import argparse
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import re
import resource
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from csd.ic_dreg import BinaryCurve, binary_field, binary_modulus  # noqa: E402

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
RECORDS = HERE / "runs.jsonl"
N, K, R = 19, 4, 130873
BASE = (1, 3, 5, 6, 7, 8, 11, 13)
TARGETS = {"positive": (238313, 23725), "negative": (165165, 232688)}
EXPECTED_HASHES = {
    "experiments/norm-s5-screen-20261128/cold_generate.py": "bac002f44c842042f0ba1176f03e0c90e9da18fb7e46402fd473332973d2e9c5",
    "experiments/crossed-s3-solver-20261128/generate.py": "9d09a06f32207fa6ccf4d4ce9db972eb616ffac9db4683b58fe8ead44c4019f6",
    "csd/ic_dreg.py": "0e5a650d3717ac029e3cbbc10c8e7f1525c11f46461d651187ce40d89c25afe1",
}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def cpu_self() -> float:
    u = resource.getrusage(resource.RUSAGE_SELF)
    return u.ru_utime + u.ru_stime


def cpu_children() -> float:
    u = resource.getrusage(resource.RUSAGE_CHILDREN)
    return u.ru_utime + u.ru_stime


def setup():
    for path, expected in EXPECTED_HASHES.items():
        if sha((ROOT / path).read_bytes()) != expected:
            raise AssertionError(f"frozen source changed: {path}")
    C = BinaryCurve(binary_field(N), 0, 1)
    assert binary_modulus(N) == 524327
    assert tuple(x for x in range(1, 1 << K) if C.lift_x(x) is not None) == BASE
    for name, point in TARGETS.items():
        if not C.on_curve(point) or C.mul(R, point) is not None:
            raise AssertionError(f"invalid subgroup target: {name}")
    p = ROOT / "experiments/norm-s5-screen-20261128/cold_generate.py"
    spec = importlib.util.spec_from_file_location("cold_generate", p)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return C, module


def direct_query(C, target):
    point_lifts = [(x, C.lift_x(x)) for x in BASE]
    signed = [P for _, P in point_lifts for P in (P, C.neg(P))]
    table = defaultdict(list)
    additions = 0
    for P, Q in itertools.product(signed, repeat=2):
        table[C.add(P, Q)].append((P, Q))
        additions += 1
    relations = {}
    for Rt in (target, C.neg(target)):
        for S, pairs in table.items():
            T = C.add(Rt, C.neg(S))
            additions += 1
            for left, right in itertools.product(pairs, table.get(T, ())):
                points = (*left, *right)
                xs = tuple(P[0] for P in points)
                if xs in relations:
                    continue
                total = None
                for P in points:
                    total = C.add(total, P)
                    additions += 1
                if total != Rt:
                    raise AssertionError("invalid point relation")
                relations[xs] = [list(P) for P in points]
    rows = [{"x": list(xs), "points": relations[xs]}
            for xs in sorted(relations)]
    return {"rows": rows, "row_count": len(rows),
            "pair_table_keys": len(table), "group_additions": additions,
            "row_sha256": sha(json.dumps([r["x"] for r in rows],
                                          separators=(",", ":")).encode())}


def direct_run(C, name, rep):
    t0, c0 = time.perf_counter(), cpu_self()
    result = direct_query(C, TARGETS[name])
    return {"target": name, "arm": "direct", "rep": rep,
            "wall_s": time.perf_counter() - t0, "cpu_s": cpu_self() - c0,
            **result}


def solver_run(gen, name, arm, rep):
    target = TARGETS[name][0]
    t0, c0 = time.perf_counter(), cpu_self()
    content = gen.build(N, K, binary_modulus(N), 1, list(BASE), target, arm)
    build_wall, build_cpu = time.perf_counter()-t0, cpu_self()-c0
    data = content.encode()
    stem = f"{name}_{arm}_{rep}"
    input_path = RAW / f"{stem}.ms"
    out_path = RAW / f"{stem}.out"
    input_path.write_bytes(data)
    command = ["msolve", "-f", str(input_path), "-o", str(out_path),
               "-v", "2", "-g", "2", "-c", "0", "-t", "1",
               "--random-seed", "12345"]
    t0, c0 = time.perf_counter(), cpu_children()
    try:
        completed = subprocess.run(command, capture_output=True, timeout=30)
        stdout, stderr = completed.stdout, completed.stderr
        state = "completed" if completed.returncode == 0 else "error"
        code = completed.returncode
    except subprocess.TimeoutExpired as err:
        stdout, stderr = err.stdout or b"", err.stderr or b""
        state, code = "timeout", None
    solve_wall, solve_cpu = time.perf_counter()-t0, cpu_children()-c0
    (RAW / f"{stem}.stdout").write_bytes(stdout)
    (RAW / f"{stem}.stderr").write_bytes(stderr)
    out = out_path.read_bytes() if out_path.exists() else b""
    # Inputs are deterministically regenerated; preserve their hash and size.
    input_path.unlink()
    degrees = [int(v) for v in re.findall(rb"(?:degree|dreg)\s*[:=]\s*(\d+)", stdout, re.I)]
    return {"target": name, "arm": arm, "rep": rep,
            "build_wall_s": build_wall, "build_cpu_s": build_cpu,
            "solve_wall_s": solve_wall, "solve_cpu_s": solve_cpu,
            "state": state, "exit_code": code,
            "input_bytes": len(data), "input_sha256": sha(data),
            "stdout_sha256": sha(stdout), "stderr_sha256": sha(stderr),
            "output_sha256": sha(out), "max_logged_degree": max(degrees, default=None),
            "output_is_unit": b"[1]:" in out or b"[-1]:" in out}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--direct-once", choices=tuple(TARGETS))
    args = parser.parse_args()
    if args.direct_once:
        C, _ = setup()
        print(json.dumps(direct_run(C, args.direct_once, 0), sort_keys=True))
        return
    RAW.mkdir(exist_ok=True)
    C, gen = setup()
    done = set()
    if RECORDS.exists():
        for line in RECORDS.read_text().splitlines():
            r = json.loads(line)
            done.add((r["target"], r["arm"], r["rep"]))
    for name in TARGETS:
        for rep in range(3):
            arms = ("direct", "tree", "onewitness") if rep % 2 == 0 else (
                "direct", "onewitness", "tree")
            for arm in arms:
                if (name, arm, rep) in done:
                    continue
                result = direct_run(C, name, rep) if arm == "direct" else solver_run(gen, name, arm, rep)
                with RECORDS.open("a") as f:
                    f.write(json.dumps(result, sort_keys=True) + "\n")
                print(name, arm, rep, result.get("state", "checked"),
                      round(result.get("wall_s", result.get("solve_wall_s", 0)), 3),
                      flush=True)


if __name__ == "__main__":
    main()
