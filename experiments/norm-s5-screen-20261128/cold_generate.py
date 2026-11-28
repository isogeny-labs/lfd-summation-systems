#!/usr/bin/env python3
"""Construct the matched O-aware tree and one-witness inputs without relation enumeration."""

import argparse
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASELINE = HERE.parent / "crossed-s3-solver-20261128"
spec = importlib.util.spec_from_file_location("generator", BASELINE / "generate.py")
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)
CASES = ((3, 0, 1, 0), (4, 0, 1, 0), (4, 0, 1, 8), (5, 0, 1, 0))


def add(*values):
    return g.field_xor(*values)


def multiply(left, right, modulus):
    return g.field_mul(left, right, modulus)


def square(value, modulus):
    return multiply(value, value, modulus)


def inner_equations(x, y, partial, target, b, modulus, candidate):
    n = len(partial)
    xy = multiply(x, y, modulus)
    g2 = square(add(x, y), modulus)
    g1 = xy
    g0 = add(square(xy, modulus), g.const_field(b, n))
    if candidate == "reciprocal":
        assert target == 0 and b == 1
        return add(multiply(g0, square(partial, modulus), modulus),
                   multiply(g1, partial, modulus), g2)
    t = g.const_field(target, n)
    ut = multiply(partial, t, modulus)
    h2 = square(add(partial, t), modulus)
    h1 = ut
    h0 = add(square(ut, modulus), g.const_field(b, n))
    a = add(multiply(g2, h0, modulus), multiply(g0, h2, modulus))
    c = add(multiply(g2, h1, modulus), multiply(g1, h2, modulus))
    d = add(multiply(g1, h0, modulus), multiply(g0, h1, modulus))
    return add(square(a, modulus), multiply(c, d, modulus))


def build(n, k, modulus, b, base, target, candidate):
    if candidate == "tree":
        return g.build_system(n, k, modulus, b, base, target, set(), "tree")[0]
    flag_index = 4*k+n
    names = [f"v{j}" for j in range(flag_index+1)]
    flag = g.vpoly(flag_index)
    finite = g.xor(g.ONE, flag)
    leaves = [[g.vpoly(leaf*k+bit) if bit < k else set()
               for bit in range(n)] for leaf in range(4)]
    partial = [g.vpoly(4*k+bit) for bit in range(n)]
    equations = []
    membership = g.anf_of_truth([int(x not in base) for x in range(1 << k)], k)
    for leaf in range(4):
        shifted = {mask << (leaf*k) for mask in membership}
        if shifted:
            equations.append(shifted)
    for poly in g.s3_poly(leaves[0], leaves[1], partial, b, modulus):
        equations.append(g.product(finite, poly))
    for bit in range(n):
        equations.append(g.product(flag, g.xor(leaves[0][bit],
                                               leaves[1][bit])))
        equations.append(g.product(flag, partial[bit]))
    for poly in inner_equations(leaves[2], leaves[3], partial,
                                target, b, modulus, candidate):
        equations.append(g.product(finite, poly))
    for poly in g.s3_poly(leaves[2], leaves[3],
                          g.const_field(target, n), b, modulus):
        equations.append(g.product(flag, poly))
    formatted = [g.format_poly(poly, names) for poly in equations if poly]
    formatted.extend(f"{name}^2+{name}" for name in names)
    return ",".join(names) + "\n2\n" + ",\n".join(formatted) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidate", choices=("tree", "onewitness",
                                                "reciprocal"), required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--case", nargs=4, type=int,
                        metavar=("N", "A", "B", "TARGET"))
    args = parser.parse_args()
    if args.case is not None:
        assert tuple(args.case) in CASES
        assert args.candidate != "reciprocal" or args.case[3] == 0
    rows = {(r["n"], r["a"], r["b"], r["target"]): r
            for r in json.loads((BASELINE / "manifest.json").read_text())
            if r["arm"] == "tree"}
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for key in CASES:
        if args.case is not None and key != tuple(args.case):
            continue
        n, a, b, target = key
        if args.candidate == "reciprocal" and target != 0:
            continue
        row = rows[key]
        content = build(n, row["k"], row["modulus"], b,
                        row["base"], target, args.candidate)
        path = (args.output_dir /
                f"n{n}_a{a}_b{b}_t{target}_{args.candidate}.ms")
        path.write_text(content)


if __name__ == "__main__":
    main()
