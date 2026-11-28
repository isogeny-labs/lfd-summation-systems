#!/usr/bin/env python3
"""Exact cyclotomic-unit preconditioner for ECC2K-130 cover maps.

The fixed unit was selected by a real-embedding heuristic. Its degree,
target action, change of basis, and every returned vector are checked exactly.
"""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

import flint
import sympy
from cypari2 import Pari

from search import (DIM, N, PHI, degree_gram, exact_degree, gram_hash,
                    target_residue, target_value, rotate)

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CONDUCTOR = 917
SUBGROUP = (1, 394, 263)
FLIPS = (3, 6, 12, 22, 23, 27, 32, 37, 41, 46, 48, 51, 57, 58, 59,
         60, 67, 81, 85, 89, 95, 110, 125, 127, 134, 152, 159, 169,
         190, 197, 201, 204, 211, 225, 250)


def unit_vector():
    """Return c=product of the chosen circular-unit factors at FLIPS^-1."""
    sys.path.insert(0, str(ROOT))
    from ppav_unit import build_unit

    chosen = set(build_unit()[1]["chosen_circular_units"])
    assert set(FLIPS) <= chosen
    x = sympy.Symbol("x")
    cyc = sympy.cyclotomic_poly(CONDUCTOR, x, polys=True)
    phi = flint.fmpz_poly(list(map(int, reversed(cyc.all_coeffs()))))
    product = flint.fmpz_poly([1])
    for a in FLIPS:
        for h in SUBGROUP:
            eta = [0] * CONDUCTOR
            for j in range(a):
                eta[((a - 1 - 2*j) * h) % CONDUCTOR] += 1
            product = (product * flint.fmpz_poly(eta)) % phi

    pari = Pari(1 << 30)
    modulus = pari.polcyclo(CONDUCTOR)
    p = pari.Polrev([int(product[i]) for i in range(product.degree() + 1)])
    inverse = (pari.Mod(p, modulus)**-1).lift()
    coeffs = [int(t) for t in inverse.Vecrev()]
    assert all(t.denominator() == 1 for t in inverse.Vecrev())

    # theta=zeta_7^3*zeta_131^75, alpha=zeta_7+zeta_7^2+zeta_7^4.
    converted = [[0] * N for _ in range(6)]
    for k, coefficient in enumerate(coeffs):
        if not coefficient:
            continue
        r, j = 3*k % 7, 75*k % 131
        rterms = [(i, -1) for i in range(6)] if r == 6 else [(r, 1)]
        jterms = [(i, -1) for i in range(N)] if j == N else [(j, 1)]
        for rr, rs in rterms:
            for jj, js in jterms:
                converted[rr][jj] += rs * js * coefficient
    assert converted[1] == converted[2] == converted[4]
    assert not any(converted[3]) and not any(converted[5])
    return converted[0] + converted[1]


def multiplication_matrix(c):
    """Columns are c*zeta^j and c*alpha*zeta^j in the O_K basis."""
    a = flint.fmpz_poly(c[:N])
    b = flint.fmpz_poly(c[N:])
    out = flint.fmpz_mat(DIM, DIM)
    for j in range(N):
        aa, bb = rotate(a, j), rotate(b, j)
        for i in range(N):
            out[i, j] = aa[i]
            out[N + i, j] = bb[i]
            out[i, N + j] = -2 * bb[i]
            out[N + i, N + j] = aa[i] - bb[i]
    return out


def prepare():
    start = time.monotonic()
    c = unit_vector()
    gram = degree_gram()
    target = target_residue()
    d = exact_degree(c, gram)
    residue = target_value(c, *target)
    assert d == 5091 and residue != 0
    change = multiplication_matrix(c)
    pre = change.transpose() * gram * change
    assert pre == pre.transpose()
    assert int(pre[0, 0]) == 2*d
    assert int(pre[N, N]) == 4*d
    # The cyclotomic-unit construction makes c invertible in O_K.
    assert abs(int(change.det())) == 1
    return c, gram, target, change, pre, d, residue, time.monotonic() - start


def record_base(c, gram, target, pre, d, residue, seconds):
    return {
        "schema": "ecc2k130.unit-precondition.v1",
        "scope": "O_K sublattice; conditional on B being a Jacobian",
        "flip_indices": list(FLIPS),
        "source_gram_sha256": gram_hash(gram),
        "preconditioned_gram_sha256": gram_hash(pre),
        "unit_degree": d,
        "unit_target_residue": residue,
        "target_order": target[0],
        "alpha_mod_target": target[1],
        "zeta_mod_target": target[2],
        "unit_coefficients_1_alpha_over_zeta": [str(t) for t in c],
        "max_preconditioned_gram_entry_bits": max(
            abs(int(pre[i, j])).bit_length() for i in range(DIM)
            for j in range(DIM)),
        "preparation_wall_seconds": seconds,
    }


def worker(output, flag, controls_only):
    c, gram, target, change, pre, d, residue, seconds = prepare()
    report = record_base(c, gram, target, pre, d, residue, seconds)
    if controls_only:
        report["status"] = "unit_and_preconditioner_verified"
        Path(output).write_text(json.dumps(report, indent=2) + "\n")
        return
    pari = Pari(1 << 30)
    pmat = pari.matrix(DIM, DIM,
                       [int(pre[i, j]) for i in range(DIM) for j in range(DIM)])
    start = time.monotonic()
    transform = pari.qflllgram(pmat, flag)
    records = []
    for j in range(DIM):
        u = flint.fmpz_mat(DIM, 1, [int(transform[i, j]) for i in range(DIM)])
        v = change * u
        coeffs = [int(v[i, 0]) for i in range(DIM)]
        q = exact_degree(coeffs, gram)
        assert q == int((u.transpose() * pre * u)[0, 0]) // 2
        tr = target_value(coeffs, *target)
        records.append((q, tr, coeffs))
    records.sort(key=lambda x: x[0])
    good = [v for v in records if v[1] != 0]
    assert good
    report.update({
        "status": "reduction_completed",
        "pari_qflllgram_flag": flag,
        "reduction_wall_seconds": time.monotonic() - start,
        "basis_vectors_checked": DIM,
        "best_any_degree": records[0][0],
        "best_good_degree": good[0][0],
        "best_good_target_residue": good[0][1],
        "best_good_coefficients_1_alpha_over_zeta":
            [str(t) for t in good[0][2]],
        "leading_degrees": [v[0] for v in records[:12]],
    })
    Path(output).write_text(json.dumps(report, indent=2) + "\n")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--seconds", type=int, default=180)
    p.add_argument("--output", type=Path,
                   default=HERE / "UNIT_RESULT.json")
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
            "schema": "ecc2k130.unit-precondition.v1",
            "status": "censored_timeout",
            "cap_seconds": args.seconds,
            "pari_qflllgram_flag": args.flag,
            "wall_seconds": time.monotonic() - start,
        }, indent=2) + "\n")
    else:
        print(args.output.read_text())


if __name__ == "__main__":
    main()
