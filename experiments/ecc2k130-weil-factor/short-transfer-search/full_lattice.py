#!/usr/bin/env python3
"""Construct and reduce the full E-to-B homomorphism lattice exactly.

The full lattice adds one order-263 class to O_K. A cyclotomic unit from
unit_precondition.py supplies a small integral Gram basis for PARI LLL.
"""

import argparse
import json
import math
from pathlib import Path
import subprocess
import sys
import time

import flint
from cypari2 import Pari

from search import DIM, N, gram_hash, target_value
from unit_precondition import prepare

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
P263 = 263
P2 = 146505763881528721
D = P263 * P2


def full_basis(change, gram_unit):
    record = json.loads((ROOT / "explicit_ppav.json").read_text())
    assert record["lattice"]["degree"] == D
    v = [int(t) for t in record["lattice"]["generator_numerator"]]
    assert len(v) == DIM and v[0] == 1

    # T=O_K+Z*v/D. An O_F-linear map O_F->T is determined by b in T
    # with alpha*b in T. Since v[0]=1, alpha*(t*v/D) lies in T exactly
    # when t*(alpha*v-k*v)=0 mod D, k=(alpha*v)[0].
    av = [-2*v[N+i] for i in range(N)] + [v[i]-v[N+i] for i in range(N)]
    k = av[0]
    g = D
    for a, b in zip(av, v):
        g = math.gcd(g, a-k*b)
    assert g == P263 and D//g == P2 and k % P263 == 139

    # Therefore Hom(E,T)=O_K+Z*(v/263), index 263 over O_K.
    source_v = flint.fmpz_mat(DIM, 1, v)
    y = change.inv() * source_v
    assert all(int(t.denominator) == 1 for t in y.entries())
    w = [int(y[i, 0]) % P263 for i in range(DIM)]
    pivot = next(i for i, a in enumerate(w) if a % P263)
    inverse = pow(w[pivot], -1, P263)
    u = [((a*inverse + P263//2) % P263) - P263//2 for a in w]
    assert u[pivot] == 1
    scaled = flint.fmpz_mat(DIM, DIM)
    for i in range(DIM):
        scaled[i, i] = P263
        scaled[i, pivot] = u[i]
    numerator = scaled.transpose() * gram_unit * scaled
    assert all(int(t) % (P263*P263) == 0 for t in numerator.entries())
    full_gram = flint.fmpz_mat(DIM, DIM,
                              [int(t)//(P263*P263) for t in numerator.entries()])
    expected_det = 7**N * P2**2
    assert abs(int(full_gram.det())) == expected_det
    basis_num = change * scaled  # columns divided by 263
    return full_gram, basis_num, pivot, g


def prepare_full():
    start = time.monotonic()
    c, gram, target, change, unit_gram, d, residue, seconds = prepare()
    full_gram, basis_num, pivot, g = full_basis(change, unit_gram)
    return gram, target, full_gram, basis_num, pivot, g, time.monotonic()-start


def base_record(full_gram, pivot, g, seconds):
    return {
        "schema": "ecc2k130.full-transfer-lattice.v1",
        "scope": "Full Hom(E_(F_2^131),B_(F_2^131)); conditional on B being a Jacobian",
        "hom_lattice_index_over_O_K": g,
        "minimal_stabilizing_multiplier_for_v_over_D": P2,
        "basis_pivot": pivot,
        "full_gram_sha256": gram_hash(full_gram),
        "full_gram_determinant": str(abs(int(full_gram.det()))),
        "expected_determinant": str(7**N * P2**2),
        "max_full_gram_entry_bits": max(abs(int(x)).bit_length()
                                         for x in full_gram.entries()),
        "preparation_wall_seconds": seconds,
    }


def worker(output, flag, controls_only):
    gram, target, full_gram, basis_num, pivot, g, seconds = prepare_full()
    report = base_record(full_gram, pivot, g, seconds)
    if controls_only:
        report["status"] = "full_lattice_verified"
        Path(output).write_text(json.dumps(report, indent=2) + "\n")
        return
    pari = Pari(1 << 30)
    matrix = pari.matrix(DIM, DIM,
                         [int(full_gram[i, j]) for i in range(DIM)
                          for j in range(DIM)])
    start = time.monotonic()
    transform = pari.qflllgram(matrix, flag)
    records = []
    for j in range(DIM):
        t = flint.fmpz_mat(DIM, 1,
                           [int(transform[i, j]) for i in range(DIM)])
        q2 = int((t.transpose() * full_gram * t)[0, 0])
        assert q2 % 2 == 0 and q2 > 0
        numerator = basis_num * t
        coeffs = [int(numerator[i, 0]) for i in range(DIM)]
        original_q2 = int((numerator.transpose() * gram * numerator)[0, 0])
        assert original_q2 == q2 * P263 * P263
        residue = (target_value(coeffs, *target) *
                   pow(P263, -1, target[0])) % target[0]
        records.append((q2//2, residue, coeffs))
    records.sort(key=lambda x: x[0])
    good = [x for x in records if x[1]]
    assert good
    report.update({
        "status": "reduction_completed",
        "pari_qflllgram_flag": flag,
        "reduction_wall_seconds": time.monotonic() - start,
        "basis_vectors_checked": DIM,
        "best_any_degree": records[0][0],
        "best_good_degree": good[0][0],
        "best_good_target_residue": good[0][1],
        "best_good_numerator_over_263_1_alpha_over_zeta":
            [str(t) for t in good[0][2]],
        "leading_degrees": [x[0] for x in records[:12]],
    })
    Path(output).write_text(json.dumps(report, indent=2) + "\n")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--seconds", type=int, default=120)
    p.add_argument("--output", type=Path, default=HERE / "FULL_RESULT.json")
    p.add_argument("--flag", type=int, choices=(0, 1), default=0)
    p.add_argument("--controls-only", action="store_true")
    p.add_argument("--worker", action="store_true")
    args = p.parse_args()
    if args.worker:
        worker(args.output, args.flag, args.controls_only)
        return
    cmd = [sys.executable, str(Path(__file__).resolve()), "--worker",
           "--output", str(args.output), "--flag", str(args.flag)]
    if args.controls_only:
        cmd.append("--controls-only")
    start = time.monotonic()
    try:
        subprocess.run(cmd, check=True, timeout=args.seconds)
    except subprocess.TimeoutExpired:
        args.output.write_text(json.dumps({
            "schema": "ecc2k130.full-transfer-lattice.v1",
            "status": "censored_timeout",
            "cap_seconds": args.seconds,
            "pari_qflllgram_flag": args.flag,
            "wall_seconds": time.monotonic() - start,
        }, indent=2) + "\n")
    else:
        x = json.loads(args.output.read_text())
        print(json.dumps({k: x[k] for k in (
            "status", "full_gram_sha256", "best_any_degree",
            "best_good_degree", "best_good_target_residue") if k in x},
            indent=2))


if __name__ == "__main__":
    main()
