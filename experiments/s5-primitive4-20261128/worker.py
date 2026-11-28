#!/usr/bin/env python3
"""One cold direct or compact-gate query on the frozen primitive target."""
import hashlib
import importlib.util
import json
from pathlib import Path
import resource
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
GATE_DIR = ROOT / "experiments/s5-gate-circuit-20261128"
OLD_PATH = ROOT / "experiments/s5-n19-cold-gate-20261128/run.py"
GATE_PATH = GATE_DIR / "run.py"
sys.path.insert(0, str(GATE_DIR))
sys.path.insert(0, str(ROOT))
from circuit import build  # noqa: E402


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


assert hashlib.sha256(OLD_PATH.read_bytes()).hexdigest() == "3f5a2a8709f9a84fad145f0d9ce56e2c40be0dc0842d21ad698565144454306f"
assert hashlib.sha256((GATE_DIR / "circuit.py").read_bytes()).hexdigest() == "b85441ab0ad9dbc19ec9edd4cd6bbef4e5025154f483ec5a20a63200e455cdd7"
old = load(OLD_PATH, "_primitive_old_runner")
gate = load(GATE_PATH, "_primitive_gate_runner")
TARGET = (409929, 315566)


def cpu():
    a = resource.getrusage(resource.RUSAGE_SELF)
    b = resource.getrusage(resource.RUSAGE_CHILDREN)
    return a.ru_utime+a.ru_stime+b.ru_utime+b.ru_stime


def main():
    arm, rep = sys.argv[1], int(sys.argv[2])
    assert arm in ("direct", "gate") and rep in range(3)
    t0, c0 = time.perf_counter(), cpu()
    C, _ = old.setup()
    checks = json.loads((HERE / "checks.json").read_text())
    assert checks["target"] == list(TARGET) and C.mul(old.R, TARGET) is None
    if arm == "direct":
        result = old.direct_query(C, TARGET)
        assert result["row_sha256"] == checks["row_sha256"] and result["row_count"] == 24
        for row in result["rows"]:
            pts = [tuple(P) for P in row["points"]]
            total = None
            for P in pts:
                total = C.add(total, P)
            assert total in (TARGET, C.neg(TARGET))
        row = {"arm": arm, "rep": rep, "status": "complete", **result}
    else:
        gate.TARGETS["primitive"] = TARGET
        gate.RAW = HERE / "raw"
        gate.RAW.mkdir(exist_ok=True)
        expected = {tuple(x) for x in checks["rows"]}
        row = gate.circuit_run(C, "primitive", rep, expected)
        assert row["initial_sha256"] == checks["input_sha256"]
        assert row["initial_bytes"] == checks["input_bytes"]
        row["arm"] = arm
        row["rep"] = rep
    row["worker_wall_s"] = time.perf_counter()-t0
    row["worker_cpu_s"] = cpu()-c0
    row["target_point"] = TARGET
    print(json.dumps(row, sort_keys=True))


if __name__ == "__main__":
    main()
