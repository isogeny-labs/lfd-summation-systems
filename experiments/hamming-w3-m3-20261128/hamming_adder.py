#!/usr/bin/env python3
"""Quadratic binary adder tree for the exact Boolean predicate wt(x) <= 3."""


def xor(*polynomials):
    result = set()
    for polynomial in polynomials:
        result.symmetric_difference_update(polynomial)
    return result


def multiply(a, b):
    result = set()
    for x in a:
        for y in b:
            monomial = x | y
            if monomial in result:
                result.remove(monomial)
            else:
                result.add(monomial)
    return result


def variable(index):
    return {1 << index} if index is not None else set()


def evaluate(polynomial, assignment):
    return sum((assignment & monomial) == monomial for monomial in polynomial) & 1


def build(n, offset=0, auxiliary_start=None):
    """Return equations and a unique-extension evaluator for n input bits."""
    assert n >= 1
    next_var = [offset+n if auxiliary_start is None else auxiliary_start]
    equations = []
    operations = []

    def fresh():
        out = next_var[0]
        next_var[0] += 1
        return out

    def count_tree(indices):
        if len(indices) == 1:
            return [indices[0]]
        middle = len(indices)//2
        left = count_tree(indices[:middle])
        right = count_tree(indices[middle:])
        width = len(indices).bit_length()
        output = []
        carry = None
        for k in range(width):
            a = left[k] if k < len(left) else None
            b = right[k] if k < len(right) else None
            z = fresh()
            equations.append(xor(variable(z), variable(a), variable(b), variable(carry)))
            next_carry = None
            if k+1 < width:
                next_carry = fresh()
                equations.append(xor(variable(next_carry),
                                     multiply(variable(a), variable(b)),
                                     multiply(variable(a), variable(carry)),
                                     multiply(variable(b), variable(carry))))
            operations.append((a, b, carry, z, next_carry))
            output.append(z)
            carry = next_carry
        return output

    root = count_tree(list(range(offset, offset+n)))
    equations.extend(variable(index) for index in root[2:])

    def extend(input_assignment):
        assignment = input_assignment
        for a, b, carry, z, next_carry in operations:
            av = 0 if a is None else (assignment >> a) & 1
            bv = 0 if b is None else (assignment >> b) & 1
            cv = 0 if carry is None else (assignment >> carry) & 1
            if av ^ bv ^ cv:
                assignment |= 1 << z
            if next_carry is not None and (av*bv) ^ (av*cv) ^ (bv*cv):
                assignment |= 1 << next_carry
        return assignment

    return {"input_variables": n, "next_variable": next_var[0],
            "root_bits": root, "equations": equations,
            "operations": operations, "extend": extend}


def verify(n):
    circuit = build(n)
    equations = circuit["equations"]
    extend = circuit["extend"]
    root = circuit["root_bits"]
    internal_count = len(equations) - max(len(root)-2, 0)
    valid = 0
    for assignment in range(1 << n):
        lifted = extend(assignment)
        for equation in equations[:internal_count]:
            assert evaluate(equation, lifted) == 0
        accepts = all(((lifted >> index) & 1) == 0 for index in root[2:])
        assert accepts == (assignment.bit_count() <= 3)
        valid += accepts
    from math import comb
    assert valid == sum(comb(n, k) for k in range(4))
    return {"n": n, "assignments": 1 << n, "accepted": valid,
            "variables": circuit["next_variable"],
            "equations": len(equations),
            "terms": sum(map(len, equations)),
            "max_input_degree": max((monomial.bit_count() for equation in equations
                                     for monomial in equation), default=0)}


if __name__ == "__main__":
    import hashlib
    import json
    from pathlib import Path
    here = Path(__file__).resolve().parent
    output = {"schema": "hamming-adder-exhaustive.v1",
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "cells": [verify(n) for n in (17, 19)]}
    (here / "hamming_adder_results.json").write_text(json.dumps(output, indent=2)+"\n")
    print(json.dumps(output["cells"], indent=2))
