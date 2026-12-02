#!/usr/bin/env python3
"""Independent exact replay of the frozen ECC2K-130 dimension-two control.

This script does not rely on the handwritten orbit tables.  It enumerates
E(F_64), constructs the embedded F_8, checks the g-orbits and T-lifts, and
evaluates the archived inverse-orientation coefficient columns in every
affine and boundary chart used by the certificate.
"""

from __future__ import annotations

import ast
import hashlib
import re
from pathlib import Path


REPO = Path(__file__).resolve().parents[2]
RECEIPT = REPO / "docs/session-logs/2026-12-02-jacobian-f8-execution-receipt.md"
F64_MODULUS = 0b1000011  # X^6 + X + 1
O = None


def addf(a: int, b: int) -> int:
    return a ^ b


def mulf(a: int, b: int) -> int:
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & 0b1000000:
            a ^= F64_MODULUS
    return out


def powf(a: int, n: int) -> int:
    out = 1
    while n:
        if n & 1:
            out = mulf(out, a)
        a = mulf(a, a)
        n >>= 1
    return out


def invf(a: int) -> int:
    assert a
    return powf(a, 62)


def divf(a: int, b: int) -> int:
    return mulf(a, invf(b))


def frob(p, power=1):
    if p is O:
        return O
    x, y = p
    for _ in range(power):
        x, y = mulf(x, x), mulf(y, y)
    return x, y


def neg(p):
    if p is O:
        return O
    x, y = p
    return x, x ^ y


def addp(p, q):
    if p is O:
        return q
    if q is O:
        return p
    x1, y1 = p
    x2, y2 = q
    if x1 == x2:
        if y1 == y2:
            if x1 == 0:
                return O
            lam = x1 ^ divf(y1, x1)
            x3 = mulf(lam, lam) ^ lam
            y3 = mulf(x1, x1) ^ mulf(lam ^ 1, x3)
            return x3, y3
        assert q == neg(p)
        return O
    lam = divf(y1 ^ y2, x1 ^ x2)
    x3 = mulf(lam, lam) ^ lam ^ x1 ^ x2
    y3 = mulf(lam, x1 ^ x3) ^ x3 ^ y1
    return x3, y3


def subp(p, q):
    return addp(p, neg(q))


def mulp(n: int, p):
    out = O
    while n:
        if n & 1:
            out = addp(out, p)
        p = addp(p, p)
        n >>= 1
    return out


def on_curve(p) -> bool:
    if p is O:
        return True
    x, y = p
    return mulf(y, y) ^ mulf(x, y) == mulf(mulf(x, x), x) ^ 1


def matrix_eval(outer, column, inner):
    out = 0
    for i, a in enumerate(outer):
        for j, b in enumerate(inner):
            out ^= mulf(mulf(a, column[15 * i + j]), b)
    return out


def affine_bases(p):
    x, y = p
    assert x
    yp = divf(mulf(x, x) ^ y, x)
    z = divf(y ^ 1, x)
    zp = divf(mulf(x, yp) ^ y ^ 1, mulf(x, x))
    powers = [powf(x, i) for i in range(8)]
    power_derivs = [powers[i - 1] if i & 1 else 0 for i in range(8)]
    outer = [1, x, z]
    outer_d = [0, 1, zp]
    inner = powers + [mulf(powers[i], y) for i in range(6)] + [z]
    inner_d = power_derivs + [
        mulf(power_derivs[i], y) ^ mulf(powers[i], yp) for i in range(6)
    ] + [zp]
    return outer, outer_d, inner, inner_d


def jet(column, left, right):
    lo, lod, _, _ = left
    _, _, ri, rid = right
    return (
        matrix_eval(lo, column, ri),
        matrix_eval(lod, column, ri),
        matrix_eval(lo, column, rid),
    )


def boundary_bases():
    # Local trivializations from the finite-orbit certificate.
    outer_o = ([0, 1, 0], [0, 1, 1], [], [])
    inner_o = ([], [], [0] * 7 + [1] + [0] * 7,
               [0] * 7 + [1] + [0] * 5 + [1, 0])
    outer_p = ([0, 0, 1], [1, 0, 1], [], [])
    inner_p = ([], [], [0] * 14 + [1],
               [1] + [0] * 7 + [1] + [0] * 5 + [1])
    q = affine_bases((1, 0))
    nq = affine_bases((1, 1))
    return outer_o, inner_o, outer_p, inner_p, q, nq


def parse_inverse_columns():
    text = RECEIPT.read_text()
    matches = re.findall(r"ambient_column_([01])=(\[[^\n]+\])", text)
    assert len(matches) == 4
    # The second orientation is the inverse orientation used by #317/#319.
    columns = [ast.literal_eval(payload) for _, payload in matches[2:]]
    assert all(len(c) == 45 for c in columns)
    return columns


def main():
    # Validate the field and choose the unique displayed F8 encoding root.
    assert powf(2, 63) == 1
    assert all(powf(a, 64) == a for a in range(64))
    assert all(mulf(a, powf(a, 62)) == 1 for a in range(1, 64))
    roots = [a for a in range(64) if powf(a, 3) ^ powf(a, 2) ^ 1 == 0]
    assert len(roots) == 3
    t = min(roots)
    embed = lambda code: ((code & 1) * 1) ^ (((code >> 1) & 1) * t) ^ (((code >> 2) & 1) * mulf(t, t))
    decode = {embed(i): i for i in range(8)}
    assert len(decode) == 8
    assert [decode[powf(t, i)] for i in range(7)] == [1, 2, 4, 5, 7, 3, 6]

    points = [O] + [(x, y) for x in range(64) for y in range(64) if on_curve((x, y))]
    assert len(points) == 56
    assert all(on_curve(addp(p, q)) for p in points for q in points)
    e8 = [p for p in points if frob(p, 3) == p]
    assert len(e8) == 4
    assert set(e8) == {O, (1, 0), (0, 1), (1, 1)}

    order7 = [p for p in points if mulp(7, p) is O]
    assert len(order7) == 7
    assert {decode[p[0]] for p in order7 if p is not O} == {2, 4, 7}
    assert all(frob(p, 2) == mulp(2, p) for p in order7)
    anti = [p for p in points if addp(frob(p, 3), p) is O]
    assert len(anti) == 14

    def s(pair):
        a, b = pair
        return neg(b), subp(a, b)

    def sinv(pair):
        a, b = pair
        return subp(b, a), neg(a)

    def gp(pair, inverse=False):
        z = frob(pair[0]), frob(pair[1])
        return sinv(z) if inverse else s(z)

    def iterate(fun, z, n):
        for _ in range(n):
            z = fun(z)
        return z

    pairs = [(a, b) for a in points for b in points]
    fixed2 = {z for z in pairs if iterate(gp, z, 2) == z}
    fixed2_negative = {z for z in pairs if iterate(lambda w: gp(w, True), z, 2) == z}
    assert len(fixed2) == len(fixed2_negative) == 7
    assert fixed2 & fixed2_negative == {(O, O)}
    assert all(b == mulp(5, a) for a, b in fixed2)
    assert all(b == mulp(3, a) for a, b in fixed2_negative)

    # T(X,Y)=(X-(sigma-1)Y,[3]Y), including all seven fixed points.
    for a, b in fixed2:
        x, y = mulp(2, a), mulp(4, a)
        cy = subp(frob(y), y)
        assert (subp(x, cy), mulp(3, y)) == (a, b)

    e8_pairs = [(a, b) for a in e8 for b in e8]
    nonzero_orbits = []
    remaining = set(e8_pairs) - {(O, O)}
    while remaining:
        z = min(remaining, key=repr)
        orbit = {iterate(gp, z, i) for i in range(3)}
        assert len(orbit) == 3
        nonzero_orbits.append(orbit)
        remaining -= orbit
    assert len(nonzero_orbits) == 5

    columns = [[embed(v) for v in column] for column in parse_inverse_columns()]
    columns.append([a ^ b for a, b in zip(columns[0], columns[1])])
    expected_affine = {
        2: [(0, 0, 0), (5, 2, 4), (5, 2, 4)],
        4: [(6, 4, 7), (6, 4, 7), (0, 0, 0)],
        7: [(3, 7, 2), (0, 0, 0), (3, 7, 2)],
    }
    affine_results = {}
    for code in (2, 4, 7):
        xs = [p for p in order7 if p is not O and p[0] == embed(code)]
        assert len(xs) == 2 and xs[1] == neg(xs[0])
        sign_results = []
        for xpoint in xs:
            ypoint = addp(xpoint, xpoint)
            row = []
            for column in columns:
                raw = jet(column, affine_bases(xpoint), affine_bases(ypoint))
                assert all(v in decode for v in raw)
                row.append(tuple(decode[v] for v in raw))
            sign_results.append(row)
        assert sign_results[0] == sign_results[1] == expected_affine[code]
        affine_results[code] = sign_results[0]

    outer_o, inner_o, outer_p, inner_p, q, nq = boundary_bases()
    boundary_inputs = [
        ("Q,O", q, inner_o),
        ("-Q,O", nq, inner_o),
        ("P,O", outer_p, inner_o),
        ("Q,P", q, inner_p),
        ("P,-Q", outer_p, nq),
    ]
    expected_boundary = {
        "Q,O": [(6, 0, 5), (5, 0, 3), (3, 0, 6)],
        "-Q,O": [(6, 0, 5), (5, 0, 3), (3, 0, 6)],
        "P,O": [(0, 6, 0), (0, 5, 0), (0, 3, 0)],
        "Q,P": [(5, 0, 5), (3, 0, 3), (6, 0, 6)],
        "P,-Q": [(6, 6, 6), (5, 5, 5), (3, 3, 3)],
    }
    boundary_results = {}
    for name, left, right in boundary_inputs:
        row = []
        for column in columns:
            raw = jet(column, left, right)
            assert all(v in decode for v in raw)
            row.append(tuple(decode[v] for v in raw))
        assert row == expected_boundary[name]
        boundary_results[name] = row

    # A deliberate affine-chart-only screen loses every degree-three input.
    assert all(p is O or p[0] in (0, 1) for orbit in nonzero_orbits for pair in orbit for p in pair)

    digest = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(f"field_root={t} E64={len(points)} E8={len(e8)} order7={len(order7)} anti={len(anti)}")
    print(f"fixed_g2={len(fixed2)} fixed_wrong_g2={len(fixed2_negative)} intersection={len(fixed2 & fixed2_negative)}")
    print(f"degree3_orbits={len(nonzero_orbits)}")
    print(f"affine_jets={affine_results}")
    print(f"boundary_jets={boundary_results}")
    print(f"source_sha256={digest}")
    print("PASS: independent finite-orbit and first-jet replay (dimension-two control only)")


if __name__ == "__main__":
    main()
