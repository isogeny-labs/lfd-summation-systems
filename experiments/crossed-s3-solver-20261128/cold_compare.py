#!/usr/bin/env python3
"""Cold, answer-blind tree/crossed input or complete direct query."""

import argparse
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIRECT = HERE.parent / "norm-s5-screen-20261128" / "direct_mitm.py"


def load(name, source):
    spec = importlib.util.spec_from_file_location(name, source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


generator = load("crossed_generator", HERE / "generate.py")
direct = load("direct_mitm", DIRECT)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--arm", choices=("tree", "crossed", "direct"),
                        required=True)
    parser.add_argument("--case", nargs=4, type=int, required=True,
                        metavar=("N", "A", "B", "TARGET"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    case = tuple(args.case)
    rows = json.loads((HERE / "manifest.json").read_text())
    matches = [r for r in rows if r["arm"] == "tree" and
               (r["n"], r["a"], r["b"], r["target"]) == case]
    assert len(matches) == 1
    row = matches[0]
    n, a, b, target = case
    if args.arm == "direct":
        data = direct.find(n, a, b, target, row["modulus"], row["base"])
        args.output.write_text(json.dumps(data, sort_keys=True,
                                          separators=(",", ":")) + "\n")
    else:
        content, _, _ = generator.build_system(
            n, row["k"], row["modulus"], b, row["base"], target,
            set(), args.arm)
        args.output.write_text(content)


if __name__ == "__main__":
    main()
