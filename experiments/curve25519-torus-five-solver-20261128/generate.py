#!/usr/bin/env python3
"""Generate exact five-summand prime-field inputs; do not run the solver."""
from __future__ import annotations

import hashlib
import importlib.util
import itertools
import json
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
SOURCE_DIR = HERE.parent / "curve25519-torus-yield-20261128"
SOURCE = SOURCE_DIR / "yield.json"
SOURCE_CODE = SOURCE_DIR / "check.py"
SOURCE_CODE_SHA256 = "fba9f4ef6c403fecdabf3569d79da34caf1a2cdf242e3544f66bc15ad7559d85"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


assert sha(SOURCE_CODE) == SOURCE_CODE_SHA256
spec = importlib.util.spec_from_file_location("torus_yield_arithmetic", SOURCE_CODE)
assert spec and spec.loader
ec = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ec)
P, A, R, S = ec.P, ec.A, ec.R, ec.S


def s3(x: sp.Expr, y: sp.Expr, z: sp.Expr) -> sp.Expr:
    shift = A*pow(3, -1, P) % P
    a = (1-A*A*pow(3, -1, P)) % P
    b = (2*A**3*pow(27, -1, P)-A*pow(3, -1, P)) % P
    x, y, z = x+shift, y+shift, z+shift
    return ((x-y)**2*z**2-2*((x+y)*(x*y+a)+2*b)*z
            +(x*y-a)**2-4*b*(x+y))


def poly_text(expr: sp.Expr, variables: list[sp.Symbol]) -> tuple[str, int, int]:
    poly = sp.Poly(expr, *variables, modulus=P)
    terms = []
    for exponents, coeff in poly.terms():
        monomial = "*".join(f"{v}^{e}" if e > 1 else str(v)
                            for v, e in zip(variables, exponents) if e)
        c = int(coeff) % P
        if not monomial:
            terms.append(str(c))
        elif c == 1:
            terms.append(monomial)
        else:
            terms.append(f"{c}*{monomial}")
    return "+".join(terms) or "0", poly.total_degree(), len(terms)


def add_circuit(x: sp.Symbol, leaf: int, variables: list[sp.Symbol],
                equations: list[sp.Expr]) -> dict[sp.Symbol, int]:
    # S=15 has bits 1111; the code also works for another odd S.
    bits = bin(S)[2:]
    assert bits[0] == "1" and len(bits) > 1
    values: dict[sp.Symbol, int] = {}
    a, b = x, sp.Symbol(f"d{leaf}_0")
    variables.append(b)
    equations.append(b-(x*x-2))
    for stage, bit in enumerate(bits[1:], start=1):
        last = stage == len(bits)-1
        middle = a*b-x
        if bit == "0":
            next_a, next_b = a*a-2, middle
        else:
            next_a, next_b = middle, b*b-2
        new_a = sp.Symbol(f"d{leaf}_{stage}a")
        variables.append(new_a)
        equations.append(new_a-next_a)
        a = new_a
        if not last:
            new_b = sp.Symbol(f"d{leaf}_{stage}b")
            variables.append(new_b)
            equations.append(new_b-next_b)
            b = new_b
    return {"final": a, "bits": len(bits)}


def system(kind: str, target_x: int, torus_constant: int,
           random_xs: list[int]) -> tuple[list[sp.Symbol], list[sp.Expr]]:
    xs = sp.symbols("x0:5")
    ys = sp.symbols("y0:5")
    ts = sp.symbols("t0:3")
    variables = list(xs + ys + ts)
    equations: list[sp.Expr] = []
    for x, y in zip(xs, ys):
        equations.append(y*y-x*(x*x+A*x+1))
    chain = [(xs[0], xs[1], ts[0]), (ts[0], xs[2], ts[1]),
             (ts[1], xs[3], ts[2]), (ts[2], xs[4], sp.Integer(target_x))]
    equations.extend(s3(*triple) for triple in chain)
    if kind == "torus_direct":
        for x in xs:
            d0, d1 = sp.Integer(2), x
            for _ in range(2, S+1):
                d0, d1 = d1, x*d1-d0
            equations.append(d1-torus_constant)
    elif kind == "torus_circuit":
        for leaf, x in enumerate(xs):
            result = add_circuit(x, leaf, variables, equations)
            equations.append(result["final"]-torus_constant)
    elif kind == "random_direct":
        assert len(random_xs) == 8 and len(set(random_xs)) == 8
        for x in xs:
            equations.append(sp.prod(x-u for u in random_xs))
    else:
        raise ValueError(kind)
    return variables, equations


def witness_points(coeffs: list[int], base_points: list[tuple[int, int]]) -> list[tuple[int, int]]:
    points = []
    for coeff, point in zip(coeffs, base_points):
        points.extend([point if coeff > 0 else ec.add(None, (point[0], -point[1] % P))]
                      * abs(coeff))
    assert len(points) == 5
    return points


def eval_circuit_values(leaf: int, x: int) -> dict[sp.Symbol, int]:
    bits = bin(S)[2:]
    a, b = x, (x*x-2) % P
    out = {sp.Symbol(f"d{leaf}_0"): b}
    for stage, bit in enumerate(bits[1:], start=1):
        last = stage == len(bits)-1
        middle = (a*b-x) % P
        if bit == "0":
            a, next_b = (a*a-2) % P, middle
        else:
            a, next_b = middle, (b*b-2) % P
        out[sp.Symbol(f"d{leaf}_{stage}a")] = a
        if not last:
            b = next_b
            out[sp.Symbol(f"d{leaf}_{stage}b")] = b
    return out


def check_finite_order(logs: list[int]) -> dict[str, int]:
    signed = logs + [(-x) % R for x in logs]
    zero_totals = 0
    nonzero_totals = 0
    for ids in itertools.combinations_with_replacement(range(len(signed)), 5):
        remaining = [signed[i] for i in ids]
        total = sum(remaining) % R
        if total == 0:
            zero_totals += 1
            continue
        nonzero_totals += 1
        removed = []
        for length in (5, 4, 3):
            assert len(remaining) == length
            current = sum(remaining) % R
            assert current != 0
            # If all entries equalled current, (length-1)*current=0.
            # This is impossible because 0<length-1<R and R is prime.
            index = next(i for i, x in enumerate(remaining) if x != current)
            removed.append(remaining.pop(index))
        ordered = remaining + list(reversed(removed))
        assert sum(ordered) % R == total
        assert all(sum(ordered[:k]) % R != 0 for k in (2, 3, 4))
    return {"nonzero_total_multisets": nonzero_totals,
            "zero_total_multisets": zero_totals,
            "finite_reorder_failures": 0}


def check_pair_roots(points: list[tuple[int, int]]) -> int:
    z = sp.Symbol("pair_root")
    count = 0
    for v in points:
        for w in points:
            poly = sp.Poly(s3(v[0], w[0], z), z, modulus=P)
            finite = [ec.add(v, w), ec.add(v, (w[0], -w[1] % P))]
            roots = [q[0] for q in finite if q is not None]
            if v[0] != w[0]:
                assert len(roots) == 2
                expected = sp.Poly((v[0]-w[0])**2*(z-roots[0])*(z-roots[1]),
                                   z, modulus=P)
                assert poly == expected
            elif roots:
                assert len(roots) == 1 and poly.degree() == 1
                assert poly.eval(roots[0]) % P == 0
            else:
                assert poly.degree() == 0 and poly.eval(0) % P != 0
            count += 1
    return count


def main() -> None:
    source = json.loads(SOURCE.read_text())
    assert (source["p"], source["prime_subgroup_order"], source["torus_order"]) == (P, R, S)
    generator = tuple(source["generator"])
    query = source["queries"][0]
    target = ec.add(ec.scale(generator, query["a"]),
                    ec.scale(tuple(source["same_target"]), query["b"]))
    assert target == ec.scale(generator, query["target_log"])
    inverse4 = pow(4, -1, R)
    target_prime_preimage = ec.scale(target, inverse4)
    square_roots = {y*y % P: y for y in range(P)}
    torsion = [None]
    for x in range(P):
        if x*(x*x+A*x+1) % P == 0:
            torsion.append((x, 0))
    assert len(torsion) == 4 and len(set(torsion)) == 4
    assert all(ec.scale(v, 4) is None for v in torsion)
    target_branches = [ec.add(target_prime_preimage, v) for v in torsion]
    assert all(v is not None and ec.scale(v, 4) == target for v in target_branches)

    torus_columns = source["torus_columns"]
    assert len(torus_columns) == 8
    torus_points = []
    for row in torus_columns:
        u = row["trace"]
        point = (u, square_roots[u*(u*u+A*u+1) % P])
        assert ec.scale(point, 4) == tuple(row["projected_point"])
        torus_points.append(point)
    h = tuple(source["torus_h"])
    torus_constant = 2*ec.power(h, S)[0] % P
    assert len(set(source["torus_traces"])) == S
    for trace in source["torus_traces"]:
        d0, d1 = 2, trace
        for _ in range(2, S+1):
            d0, d1 = d1, (trace*d1-d0) % P
        assert d1 == torus_constant
    control_logs = source["arms"]["8"]["random_controls"][0]["base_logs"]
    random_points = [ec.scale(generator, inverse4*k % R) for k in control_logs]
    assert all(v is not None for v in random_points)
    assert all(ec.scale(v, 4) == ec.scale(generator, k) for v, k in zip(random_points, control_logs))
    random_xs = [v[0] for v in random_points]
    finite_order_checks = {
        "torus": check_finite_order([row["projected_log"] for row in torus_columns]),
        "random": check_finite_order(control_logs),
    }

    # Independent arithmetic checks of the S3 formula.
    for i in range(1, 100):
        v, w = ec.scale(generator, i), ec.scale(generator, 2*i+1)
        joined = ec.add(v, w)
        if joined is not None:
            assert int(s3(v[0], w[0], joined[0])) % P == 0
    pair_root_checks = {"torus": check_pair_roots(torus_points),
                        "random": check_pair_roots(random_points)}

    inputs = HERE / "inputs"
    inputs.mkdir(exist_ok=True)
    systems = []
    for kind in ("torus_direct", "torus_circuit", "random_direct"):
        for branch, target_point in enumerate(target_branches):
            variables, equations = system(kind, target_point[0], torus_constant, random_xs)
            encoded = [poly_text(eq, variables) for eq in equations]
            path = inputs / f"{kind}_branch{branch}.ms"
            path.write_text(",".join(map(str, variables)) + "\n" + str(P) + "\n"
                            + ",\n".join(item[0] for item in encoded) + "\n")
            systems.append({"kind": kind, "branch": branch,
                            "target_preimage": list(target_point),
                            "file": str(path.relative_to(HERE)), "sha256": sha(path),
                            "variables": len(variables), "equations": len(equations),
                            "max_input_degree": max(item[1] for item in encoded),
                            "terms": sum(item[2] for item in encoded)})

    # Witness selection happens only after the input equations are written.
    positive_witnesses = []
    for kind, points, rows in [
        ("torus", torus_points, source["arms"]["8"]["torus"]["relation_rows"]),
        ("random", random_points, source["arms"]["8"]["random_controls"][0]["relation_rows"]),
    ]:
        relation = next(row for row in rows if row[-2:] == [-query["b"], query["a"]]
                        and sum(abs(c) for c in row[:8]) == 5)
        leaves = witness_points(relation[:8], points)
        partial = []
        joined = None
        for v in leaves:
            joined = ec.add(joined, v)
            partial.append(joined)
        assert joined is not None and ec.scale(joined, 4) == target
        branch = next(i for i, v in enumerate(target_branches) if v[0] == joined[0])
        assert all(v is not None for v in partial)
        assigned = {}
        for i, v in enumerate(leaves):
            assigned[sp.Symbol(f"x{i}")] = v[0]
            assigned[sp.Symbol(f"y{i}")] = v[1]
        for i in range(3):
            assigned[sp.Symbol(f"t{i}")] = partial[i+1][0]
        for form in (["torus_direct", "torus_circuit"] if kind == "torus" else ["random_direct"]):
            variables, equations = system(form, target_branches[branch][0],
                                          torus_constant, random_xs)
            if form == "torus_circuit":
                for i, v in enumerate(leaves):
                    assigned.update(eval_circuit_values(i, v[0]))
            assert set(variables) == set(assigned)
            residuals = [int(eq.subs(assigned)) % P for eq in equations]
            assert not any(residuals), (form, branch, residuals)
            input_path = inputs / f"{form}_branch{branch}.ms"
            lines = input_path.read_text().splitlines()
            assert lines[0].split(",") == [str(v) for v in variables]
            assert int(lines[1]) == P
            encoded_equations = "\n".join(lines[2:]).split(",\n")
            assert len(encoded_equations) == len(equations)
            parsed = [sp.sympify(text.replace("^", "**"),
                                 locals={str(v): v for v in variables})
                      for text in encoded_equations]
            assert all(int(eq.subs(assigned)) % P == 0 for eq in parsed)
            positive_witnesses.append({"kind": form, "branch": branch,
                                       "relation_row": relation,
                                       "leaf_points": [list(v) for v in leaves],
                                       "all_equations_zero": True,
                                       "serialized_input_zero": True})

    out = {
        "schema": "curve25519-small-prime-five-summand-input/v1",
        "protocol_sha256": sha(HERE / "PROTOCOL.md"),
        "generator_sha256": sha(Path(__file__)),
        "source_sha256": sha(SOURCE), "source_code_sha256": sha(SOURCE_CODE),
        "p": P, "a": A, "subgroup_order": R, "cofactor": 4,
        "target_query": query, "target_point": list(target),
        "torsion_points": [None if v is None else list(v) for v in torsion],
        "torus_constant": torus_constant, "random_preimage_xs": random_xs,
        "finite_order_checks": finite_order_checks,
        "pair_root_checks": pair_root_checks,
        "systems": systems, "positive_witnesses": positive_witnesses,
        "qualification": "Nonzero-target finite-intermediate input gate; solver not run",
    }
    (HERE / "manifest.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"inputs": len(systems), "witness_checks": len(positive_witnesses),
                      "sizes": [(v["kind"], v["variables"], v["equations"],
                                 v["max_input_degree"], v["terms"]) for v in systems[::4]]}))


if __name__ == "__main__":
    main()
