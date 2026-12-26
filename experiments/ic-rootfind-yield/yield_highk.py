#!/usr/bin/env python3
"""Extend the yield sweep into the high-k tail the baseline grid stops short of.

yield_baseline.py sweeps k up to n//3 + 2. The ceiling analysis of
experiments/quadratic-root-lift-screen-20261125/ asks what a solver that
made candidate processing free would buy, and such a solver would push k
toward the monomial saturation point 2k - 1 = n, well past that grid. This
runs the remaining cells so the candidate-free curve is measured there
rather than extrapolated.
"""
import argparse
import json
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.abspath(os.path.join(_HERE, "..", ".."))
sys.path.insert(0, _ROOT)       # for `csd`
sys.path.insert(0, _HERE)       # for `yield_baseline`
os.chdir(_ROOT)                 # yield_baseline inserts "." for csd too
from yield_baseline import run  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--targets", type=int, default=120)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--out", default="")
    ap.add_argument("--ns", default="11,13,17,19,23")
    a = ap.parse_args()
    plan = []
    for n in (int(v) for v in a.ns.split(",")):
        for k in range(n // 3 + 3, (n + 1) // 2 + 1):
            if 2 * k - 1 <= n:
                plan.append((n, k, 3))
    rows = []
    for (n, k, m) in plan:
        r = run(n, k, m, a.targets, a.seed)
        rows.append(r)
        print(json.dumps(r), flush=True)
    if a.out:
        with open(a.out, "w") as f:
            for r in rows:
                f.write(json.dumps(r) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
