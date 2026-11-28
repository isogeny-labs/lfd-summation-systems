#!/usr/bin/env sage -python
"""Screen the finite-partial-sum double resultant on the frozen S3 grid."""

import importlib.util
import itertools
import json
import sys
from pathlib import Path

from sage.all import GF, PolynomialRing

ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
SOURCE = ROOT / "binary-crossed-s3-witness-20261128" / "run.py"
MANIFEST = ROOT / "crossed-s3-solver-20261128" / "manifest.json"
spec = importlib.util.spec_from_file_location("ec", SOURCE)
ec = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ec)
GENERATOR = ROOT / "crossed-s3-solver-20261128" / "generate.py"
gspec = importlib.util.spec_from_file_location("generator", GENERATOR)
generator = importlib.util.module_from_spec(gspec)
gspec.loader.exec_module(generator)

R = PolynomialRing(GF(2), names=("x1", "x2", "x3", "x4", "t", "u", "v"))
x1, x2, x3, x4, t, u, v = R.gens()


def s3(x, y, z):
    return (x*y + x*z + y*z)**2 + x*y*z + 1


f = s3(x1, x2, u)
g = s3(x3, x4, v)
h = s3(u, v, t)
q = g.resultant(h, v)
r = f.resultant(q, u)

# This identity gives an explicit, division-free inner norm circuit.
G2, G1, G0 = (x3+x4)**2, x3*x4, (x3*x4)**2+1
H2, H1, H0 = (u+t)**2, u*t, (u*t)**2+1
q_formula = (G2*H0+G0*H2)**2 + (G2*H1+G1*H2)*(G1*H0+G0*H1)
assert q == q_formula
RECIPROCAL = G0*u**2 + G1*u + G2
assert q.subs({t: 0}) == RECIPROCAL**2

# The specialized resultants retain the O branches. For a repeated pair x,
# the finite partial sum has numerator x^4+1 and denominator x^2; the other
# projective root is O. These polynomial identities avoid division at x=0.
inner_finite = (H2*(x3**4+1)**2 + H1*x3**2*(x3**4+1) + H0*x3**4)
assert q.subs({x4: x3}) == (u+t)**2 * inner_finite
assert q.subs({x4: x3}).subs({x3: 0}) == (u+t)**4
outer_coefficients = [R(0) for _ in range(5)]
for exponents, coefficient in q.dict().items():
    power_u = exponents[5]
    without_u = list(exponents)
    without_u[5] = 0
    outer_coefficients[power_u] += R.monomial(*without_u) * coefficient
outer_finite = sum(outer_coefficients[i] * (x1**4+1)**i * x1**(8-2*i)
                   for i in range(5))
assert r.subs({x2: x1}) == s3(x3, x4, t)**2 * outer_finite
assert r.subs({x2: x1}).subs({x1: 0}) == s3(x3, x4, t)**4
assert r == r.subs({x1: x3, x3: x1, x2: x4, x4: x2})
assert r == r.subs({x2: x3, x3: x2})
assert r == r.subs({x1: t, t: x1})

# The inner one-witness construction is valid for arbitrary b != 0, not
# only the b=1 measurement grid. The zero-fiber identity has a nonzero b^2
# scalar, so its zero set still represents the O branch.
RB = PolynomialRing(GF(2), names=("X", "Y", "T", "U", "V", "B"))
X, Y, T, U, V, B = RB.gens()
SB = lambda p, q, z: (p*q+p*z+q*z)**2+p*q*z+B
QB = SB(X, Y, V).resultant(SB(U, V, T), V)
GB2, GB1, GB0 = (X+Y)**2, X*Y, (X*Y)**2+B
HB2, HB1, HB0 = (U+T)**2, U*T, (U*T)**2+B
assert QB == (GB2*HB0+GB0*HB2)**2 + \
    (GB2*HB1+GB1*HB2)*(GB1*HB0+GB0*HB1)
assert QB.subs({Y: X}) == (U+T)**2 * (
    HB2*(X**4+B)**2 + HB1*X**2*(X**4+B) + HB0*X**4)
assert QB.subs({Y: X}).subs({X: 0}) == B**2*(U+T)**4


def specialize(poly, values, modulus):
    cache = [{0: 1} for _ in range(5)]
    out = 0
    for powers, coefficient in poly.dict().items():
        assert int(coefficient) == 1 and tuple(powers[5:]) == (0, 0)
        term = 1
        for j, exponent in enumerate(powers[:5]):
            if exponent not in cache[j]:
                cache[j][exponent] = ec.power(values[j], exponent, modulus)
            term = ec.mul(term, cache[j][exponent], modulus)
        out ^= term
    return out


def evaluate_inner(x, y, target, partial, modulus):
    mul = lambda a, b: ec.mul(a, b, modulus)
    square = lambda z: mul(z, z)
    g2, g1 = square(x ^ y), mul(x, y)
    g0 = square(g1) ^ 1
    h2, h1 = square(partial ^ target), mul(partial, target)
    h0 = square(h1) ^ 1
    return square(mul(g2, h0) ^ mul(g0, h2)) ^ mul(
        mul(g2, h1) ^ mul(g1, h2),
        mul(g1, h0) ^ mul(g0, h1))


def evaluate_reciprocal(x, y, partial, modulus):
    mul = lambda a, b: ec.mul(a, b, modulus)
    square = lambda z: mul(z, z)
    g1 = mul(x, y)
    g0 = square(g1) ^ 1
    g2 = square(x ^ y)
    return mul(g0, square(partial)) ^ mul(g1, partial) ^ g2


records = json.loads(MANIFEST.read_text())
queries = {(row["n"], row["a"], row["target"]): row for row in records
           if row["arm"] == "tree"}
results = []
anf_records = []
inner_anf_records = []
reciprocal_anf_records = []
for (n, a, target), row in sorted(queries.items()):
    modulus, b, base = row["modulus"], row["b"], row["base"]
    field = range(1 << n)
    lifts = {x: [(x, y) for y in field if ec.on_curve((x, y), a, b, modulus)]
             for x in base}
    pairs = {(x, y): {ec.add(p, z, a, modulus)
                      for p, z in itertools.product(lifts[x], lifts[y])}
             for x, y in itertools.product(base, repeat=2)}
    labels = {(x, y): {ec.label(z) for z in pairs[x, y]}
              for x, y in pairs}
    counts = dict(total=0, generic=0, generic_positive=0, exceptional=0,
                  exceptional_positive=0, exceptional_naive_false_positive=0,
                  exceptional_naive_false_negative=0, checked_specializations=0)
    examples = []
    for quad in itertools.product(base, repeat=4):
        left, right = labels[quad[:2]], labels[quad[2:]]
        direct = any(ec.label(ec.add(p, z, a, modulus)) == target
                     for p, z in itertools.product(pairs[quad[:2]], pairs[quad[2:]]))
        aware = any(ec.root_match(l, rr, target, b, modulus)
                    for l, rr in itertools.product(left, right))
        assert aware == direct, (n, a, target, quad, "O-aware")
        one_witness = (any(evaluate_inner(quad[2], quad[3], target,
                                          partial, modulus) == 0
                           for partial in left if partial is not None) or
                       (None in left and
                        ec.s3(quad[2], quad[3], target, b, modulus) == 0))
        assert one_witness == direct, (n, a, target, quad, "one witness")
        generic = quad[0] != quad[1] and quad[2] != quad[3]
        counts["total"] += 1
        if generic:
            counts["generic"] += 1
            counts["generic_positive"] += direct
            assert None not in left and None not in right
            finite = any(ec.s3(l, rr, target, b, modulus) == 0
                         for l, rr in itertools.product(left, right))
            assert finite == direct, (n, a, target, quad, "finite norm")
        else:
            counts["exceptional"] += 1
            counts["exceptional_positive"] += direct
        # Evaluate the expanded resultant on every tuple, independently of
        # the root search and point-addition oracle used above.
        raw = specialize(r, (*quad, target), modulus) == 0
        counts["checked_specializations"] += 1
        if generic:
            assert raw == direct, (n, a, target, quad, "expanded resultant")
        elif raw != direct:
            key = ("exceptional_naive_false_positive" if raw else
                   "exceptional_naive_false_negative")
            counts[key] += 1
            if len(examples) < 3:
                examples.append({"quad": quad, "direct": direct, "raw_zero": raw})
    assert counts["total"] == len(base)**4
    assert counts["generic_positive"] + counts["exceptional_positive"] == row["relations"]
    results.append({"n": n, "a": a, "target": target, "base": base,
                    "counts": counts, "naive_exception_examples": examples})

    # Exponential truth-table synthesis is a diagnostic of the fully
    # expanded Boolean equations, not a proposed cold input generator.
    if (n, a, target) in ((3, 0, 0), (4, 0, 0), (4, 0, 8), (5, 0, 0)):
        k = row["k"]
        truth = [[] for _ in range(n)]
        for bits in range(1 << (4*k)):
            values = tuple((bits >> (j*k)) & ((1 << k)-1) for j in range(4))
            value = specialize(r, (*values, target), modulus)
            for j in range(n):
                truth[j].append((value >> j) & 1)
        anfs = [generator.anf_of_truth(column, 4*k) for column in truth]
        anf_records.append({"n": n, "a": a, "target": target,
                            "leaf_bits": 4*k, "field_equations": n,
                            "terms_per_equation": [len(poly) for poly in anfs],
                            "max_boolean_degree": max(
                                (mask.bit_count() for poly in anfs for mask in poly),
                                default=0)})
        inner_truth = [[] for _ in range(n)]
        for bits in range(1 << (2*k+n)):
            x = bits & ((1 << k)-1)
            y = (bits >> k) & ((1 << k)-1)
            partial = bits >> (2*k)
            value = evaluate_inner(x, y, target, partial, modulus)
            for j in range(n):
                inner_truth[j].append((value >> j) & 1)
        inner_anfs = [generator.anf_of_truth(column, 2*k+n)
                      for column in inner_truth]
        inner_anf_records.append({"n": n, "a": a, "target": target,
                                  "variables": 2*k+n,
                                  "terms_per_equation": [len(poly)
                                                         for poly in inner_anfs],
                                  "max_boolean_degree": max(
                                      (mask.bit_count() for poly in inner_anfs
                                       for mask in poly), default=0)})
        reciprocal_anfs = None
        if target == 0:
            reciprocal_truth = [[] for _ in range(n)]
            for bits in range(1 << (2*k+n)):
                x = bits & ((1 << k)-1)
                y = (bits >> k) & ((1 << k)-1)
                partial_x = bits >> (2*k)
                value = evaluate_reciprocal(x, y, partial_x, modulus)
                assert (value == 0) == (evaluate_inner(
                    x, y, target, partial_x, modulus) == 0)
                for j in range(n):
                    reciprocal_truth[j].append((value >> j) & 1)
            reciprocal_anfs = [generator.anf_of_truth(column, 2*k+n)
                               for column in reciprocal_truth]
            reciprocal_anf_records.append({
                "n": n, "a": a, "target": target,
                "variables": 2*k+n,
                "terms_per_equation": [len(poly) for poly in reciprocal_anfs],
                "max_boolean_degree": max(
                    (mask.bit_count() for poly in reciprocal_anfs
                     for mask in poly), default=0)})
        if "--generate" in sys.argv:
            names = [f"v{j}" for j in range(4*k)]
            membership = generator.anf_of_truth(
                [int(x not in base) for x in range(1 << k)], k)
            equations = []
            for leaf in range(4):
                shifted = {mask << (leaf*k) for mask in membership}
                if shifted:
                    equations.append(generator.format_poly(shifted, names))
            equations.extend(generator.format_poly(poly, names)
                             for poly in anfs if poly)
            equations.extend(f"{name}^2+{name}" for name in names)
            path = HERE / "inputs" / f"n{n}_a{a}_b{b}_t{target}_norm.ms"
            path.parent.mkdir(exist_ok=True)
            path.write_text(",".join(names) + "\n2\n" +
                            ",\n".join(equations) + "\n")
        if "--generate-one-witness" in sys.argv:
            flag_index = 4*k+n
            names = [f"v{j}" for j in range(flag_index+1)]
            flag = generator.vpoly(flag_index)
            finite = generator.xor(generator.ONE, flag)
            leaves = [[generator.vpoly(leaf*k+bit) if bit < k else set()
                       for bit in range(n)] for leaf in range(4)]
            partial = [generator.vpoly(4*k+bit) for bit in range(n)]
            equations = []
            membership = generator.anf_of_truth(
                [int(x not in base) for x in range(1 << k)], k)
            for leaf in range(4):
                shifted = {mask << (leaf*k) for mask in membership}
                if shifted:
                    equations.append(shifted)
            for poly in generator.s3_poly(leaves[0], leaves[1], partial,
                                          b, modulus):
                equations.append(generator.product(finite, poly))
            for bit in range(n):
                equations.append(generator.product(
                    flag, generator.xor(leaves[0][bit], leaves[1][bit])))
                equations.append(generator.product(flag, partial[bit]))

            def remap(mask):
                mapped = 0
                for bit in range(k):
                    if mask & (1 << bit):
                        mapped |= 1 << (2*k+bit)
                    if mask & (1 << (k+bit)):
                        mapped |= 1 << (3*k+bit)
                for bit in range(n):
                    if mask & (1 << (2*k+bit)):
                        mapped |= 1 << (4*k+bit)
                return mapped

            remapped_inner = [{remap(mask) for mask in poly}
                              for poly in inner_anfs]
            for bits in range(1 << (2*k+n)):
                x = bits & ((1 << k)-1)
                y = (bits >> k) & ((1 << k)-1)
                partial_x = bits >> (2*k)
                global_bits = (x << (2*k)) | (y << (3*k)) | \
                              (partial_x << (4*k))
                value = evaluate_inner(x, y, target, partial_x, modulus)
                assert all(generator.evaluate(remapped_inner[j], global_bits)
                           == ((value >> j) & 1) for j in range(n))
            inner_start = len(equations)
            for poly in remapped_inner:
                equations.append(generator.product(finite, poly))
            inner_end = len(equations)
            target_bits = generator.const_field(target, n)
            for poly in generator.s3_poly(leaves[2], leaves[3],
                                          target_bits, b, modulus):
                equations.append(generator.product(flag, poly))
            formatted = [generator.format_poly(poly, names)
                         for poly in equations if poly]
            formatted.extend(f"{name}^2+{name}" for name in names)
            path = HERE / "inputs" / f"n{n}_a{a}_b{b}_t{target}_onewitness.ms"
            path.parent.mkdir(exist_ok=True)
            path.write_text(",".join(names) + "\n2\n" +
                            ",\n".join(formatted) + "\n")
            if reciprocal_anfs is not None:
                remapped_reciprocal = [{remap(mask) for mask in poly}
                                       for poly in reciprocal_anfs]
                for bits in range(1 << (2*k+n)):
                    x = bits & ((1 << k)-1)
                    y = (bits >> k) & ((1 << k)-1)
                    partial_x = bits >> (2*k)
                    global_bits = (x << (2*k)) | (y << (3*k)) | \
                                  (partial_x << (4*k))
                    value = evaluate_reciprocal(x, y, partial_x, modulus)
                    assert all(generator.evaluate(
                        remapped_reciprocal[j], global_bits) ==
                        ((value >> j) & 1) for j in range(n))
                reciprocal_equations = (equations[:inner_start] +
                                        [generator.product(finite, poly)
                                         for poly in remapped_reciprocal] +
                                        equations[inner_end:])
                reciprocal_formatted = [generator.format_poly(poly, names)
                                        for poly in reciprocal_equations if poly]
                reciprocal_formatted.extend(f"{name}^2+{name}" for name in names)
                reciprocal_path = (HERE / "inputs" /
                    f"n{n}_a{a}_b{b}_t{target}_reciprocal.ms")
                reciprocal_path.write_text(",".join(names) + "\n2\n" +
                                           ",\n".join(reciprocal_formatted) + "\n")

print(json.dumps({"sage": "10.10.rc0", "inner_terms": len(q.monomials()),
                  "inner_degree": q.total_degree(), "outer_terms": len(r.monomials()),
                  "outer_degree": r.total_degree(),
                  "outer_variable_degrees": [r.degree(z) for z in (x1,x2,x3,x4,t)],
                  "queries": results, "expanded_boolean_diagnostics": anf_records,
                  "inner_boolean_diagnostics": inner_anf_records,
                  "reciprocal_boolean_diagnostics": reciprocal_anf_records},
                 indent=2, default=int))
