#!/usr/bin/env python3
"""Bounded, exact-checked LLL search in the O_K transfer sublattice.

Only the PARI reduction is heuristic/numerical internally. Every returned
vector is rechecked with integer arithmetic against the original Gram matrix.
"""

import argparse
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys
import time

import flint

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from ppav_unit import build_unit  # noqa: E402

N = 130
DIM = 2 * N
PHI = flint.fmpz_poly([1] * 131)
Z = flint.fmpz_poly([0, 1])
ZI = flint.fmpz_poly([-1] * N)
PINNED_Q1 = 47854273265022232102826345227120052967040748573575571774702750000912547679364278578102007838202674398816559551304288845


def mul(x, y):
    a, b = x
    c, d = y
    return ((a*c - 2*b*d) % PHI, (a*d + b*c - b*d) % PHI)


def rotate(poly, j):
    out = [0] * 131
    for k in range(N):
        out[(k + j) % 131] = int(poly[k])
    return [out[k] - out[130] for k in range(N)]


def degree_gram():
    """Return G with degree(c)=c^t G c/2 in the O_K power basis."""
    unit = tuple(flint.fmpz_poly(v) for v in build_unit()[0])
    series = flint.fmpz_poly([0] + list(range(1, 131))) % PHI
    even = flint.fmpz_poly([int(j % 2 == 0) for j in range(131)]) % PHI
    invnum = (Z * series * even) % PHI
    mnum = ((ZI * invnum) % PHI, ((Z + ZI) * invnum) % PHI)
    a, b = mul(unit, mnum)

    multiplication = flint.fmpz_mat(DIM, DIM)
    for j in range(N):
        aa, bb = rotate(a, j), rotate(b, j)
        for i in range(N):
            multiplication[i, j] = aa[i]
            multiplication[N + i, j] = bb[i]
            multiplication[i, N + j] = -2 * bb[i]
            multiplication[N + i, N + j] = aa[i] - bb[i]

    omega = flint.fmpz_mat(DIM, DIM)
    for i in range(N):
        for j in range(DIM):
            top = 2 * int(multiplication[N + i, j])
            bottom = -2 * int(multiplication[i, j])
            if i:
                top -= int(multiplication[N + i - 1, j])
                bottom += int(multiplication[i - 1, j])
            if i < N - 1:
                top -= int(multiplication[N + i + 1, j])
                bottom += int(multiplication[i + 1, j])
            assert top % 131 == bottom % 131 == 0
            omega[i, j] = top // 131
            omega[N + i, j] = bottom // 131
    assert omega + omega.transpose() == flint.fmpz_mat(DIM, DIM)

    alpha = flint.fmpz_mat(DIM, DIM)
    for i in range(N):
        alpha[i, N + i] = -2
        alpha[N + i, i] = 1
        alpha[N + i, N + i] = -1
    h = omega * alpha
    gram = h + h.transpose()
    assert gram == gram.transpose()
    assert int(gram[0, 0]) == 2 * PINNED_Q1
    return gram


def target_residue():
    import sympy

    pa = json.loads((ROOT / "P_A.json").read_text())
    r = pa["num_A_F2"]
    assert sympy.isprime(r)
    roots = sympy.sqrt_mod(-7, r, all_roots=True)
    matches = []
    for sq in roots:
        alpha = ((-1 + int(sq)) * pow(2, -1, r)) % r
        zeta = pow(alpha, -1, r)
        if sum(pow(zeta, i, r) for i in range(131)) % r == 0:
            matches.append((alpha, zeta))
    assert len(matches) == 1
    return r, *matches[0]


def target_value(v, r, alpha, zeta):
    aa = sum(int(v[i]) * pow(zeta, i, r) for i in range(N))
    bb = sum(int(v[N + i]) * pow(zeta, i, r) for i in range(N))
    return (aa + alpha * bb) % r


def exact_degree(v, gram):
    x = flint.fmpz_mat(DIM, 1, [int(t) for t in v])
    q2 = int((x.transpose() * gram * x)[0, 0])
    assert q2 % 2 == 0
    return q2 // 2


def gram_hash(gram):
    h = hashlib.sha256()
    for i in range(DIM):
        h.update((",".join(str(int(gram[i, j])) for j in range(DIM)) + "\n").encode())
    return h.hexdigest()


def controls(gram, target):
    r, alpha, zeta = target
    one = [0] * DIM
    one[0] = 1
    a = [0] * DIM
    a[N] = 1
    bad = [0] * DIM
    bad[0] = -1
    bad[N + 1] = 1  # alpha*zeta - 1 = F - 1 on the rational line
    assert exact_degree(one, gram) == PINNED_Q1
    assert exact_degree(a, gram) == 2 * PINNED_Q1
    assert target_value(one, r, alpha, zeta) == 1
    assert target_value(bad, r, alpha, zeta) == 0
    assert exact_degree(bad, gram) > 0
    return {"q_one": PINNED_Q1, "q_alpha": 2 * PINNED_Q1,
            "q_frobenius_minus_one": exact_degree(bad, gram),
            "frobenius_minus_one_target_residue": 0}


def worker(output, flag, controls_only):
    from cypari2 import Pari

    start = time.monotonic()
    gram = degree_gram()
    target = target_residue()
    ctrl = controls(gram, target)
    if controls_only:
        Path(output).write_text(json.dumps({
            "schema": "ecc2k130.short-transfer-search.v1",
            "status": "controls_verified",
            "scope": "O_K sublattice only; conditional on B being a Jacobian",
            "gram_sha256": gram_hash(gram),
            "target_order": target[0],
            "alpha_mod_target": target[1],
            "zeta_mod_target": target[2],
            "controls": ctrl,
            "wall_seconds": time.monotonic() - start,
        }, indent=2) + "\n")
        return
    pari = Pari(1 << 30)
    g = pari.matrix(DIM, DIM,
                    [int(gram[i, j]) for i in range(DIM) for j in range(DIM)])
    transform = pari.qflllgram(g, flag)
    # PARI returns columns of the unimodular basis transformation.
    records = []
    for j in range(DIM):
        v = [int(transform[i, j]) for i in range(DIM)]
        q = exact_degree(v, gram)
        assert q > 0
        residue = target_value(v, *target)
        records.append((q, j, residue, v))
    records.sort(key=lambda x: x[0])
    good = [x for x in records if x[2] != 0]
    assert good
    report = {
        "schema": "ecc2k130.short-transfer-search.v1",
        "status": "reduction_completed",
        "pari_qflllgram_flag": flag,
        "scope": "O_K sublattice only; conditional on B being a Jacobian",
        "gram_sha256": gram_hash(gram),
        "target_order": target[0],
        "alpha_mod_target": target[1],
        "zeta_mod_target": target[2],
        "controls": ctrl,
        "wall_seconds": time.monotonic() - start,
        "best_any_degree": records[0][0],
        "best_good_degree": good[0][0],
        "best_good_target_residue": good[0][2],
        "best_good_coefficients_1_alpha_over_zeta":
            [str(t) for t in good[0][3]],
        "leading_degrees": [x[0] for x in records[:12]],
        "basis_vectors_checked": DIM,
    }
    Path(output).write_text(json.dumps(report, indent=2) + "\n")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--seconds", type=int, default=180)
    p.add_argument("--output", type=Path, default=Path(__file__).with_name("RESULT.json"))
    p.add_argument("--worker", action="store_true")
    p.add_argument("--flag", type=int, choices=(0, 1), default=0)
    p.add_argument("--controls-only", action="store_true")
    args = p.parse_args()
    if args.worker:
        worker(args.output, args.flag, args.controls_only)
        return
    start = time.monotonic()
    cmd = [sys.executable, str(Path(__file__).resolve()), "--worker",
           "--output", str(args.output), "--flag", str(args.flag)]
    if args.controls_only:
        cmd.append("--controls-only")
    try:
        subprocess.run(cmd, check=True, timeout=args.seconds)
    except subprocess.TimeoutExpired:
        args.output.write_text(json.dumps({
            "schema": "ecc2k130.short-transfer-search.v1",
            "status": "censored_timeout",
            "scope": "O_K sublattice only; conditional on B being a Jacobian",
            "cap_seconds": args.seconds,
            "pari_qflllgram_flag": args.flag,
            "wall_seconds": time.monotonic() - start,
            "claim": "No short-vector conclusion from this capped run",
        }, indent=2) + "\n")
    else:
        print(args.output.read_text())


if __name__ == "__main__":
    main()
