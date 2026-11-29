#!/usr/bin/env python3
"""Count and check the specific binary Dickson circuit, without solving it."""
from __future__ import annotations

import hashlib
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "curve25519-torus-coset-20261128" / "torus-coset.json"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def evaluate(n: int, u: int, p: int) -> tuple[int, int, int]:
    bits = bin(n)[2:]
    assert bits[0] == "1" and len(bits) > 1
    a, b = u, (u*u - 2) % p
    multiplication_gates = 1
    new_variables = 1  # b, in addition to input u
    for index, bit in enumerate(bits[1:]):
        last = index == len(bits) - 2
        middle = (a*b - u) % p if (bit == "1" or not last) else None
        if bit == "0":
            a_new = (a*a - 2) % p
            b_new = middle
        else:
            a_new = middle
            b_new = (b*b - 2) % p if not last else None
        multiplication_gates += 1 if last else 2
        new_variables += 1 if last else 2
        a = a_new
        if not last:
            b = b_new
    return a, new_variables + 1, multiplication_gates


def main() -> None:
    src = json.loads(SOURCE.read_text())
    p, n = int(src["p"]), int(src["subgroup_order"])
    c = int(src["dickson_target"])
    positive = []
    for row in src["sample_records"][:16]:
        output, variables, gates = evaluate(n, int(row["u"]), p)
        assert output == c
        positive.append({"exponent": row["exponent"], "output_matches": True})
    rng = random.Random(20261128)
    negative = []
    for _ in range(16):
        u = rng.randrange(p)
        output, v, g = evaluate(n, u, p)
        assert (v, g) == (variables, gates)
        negative.append({"u": str(u), "is_root": output == c})
    assert variables == 2*len(bin(n)[2:])-1
    assert gates == variables - 1
    out = {
        "schema": "curve25519-torus-dickson-circuit/v1",
        "source_sha256": digest(SOURCE),
        "protocol_sha256": digest(HERE / "PROTOCOL.md"),
        "script_sha256": digest(Path(__file__)),
        "index": n, "index_bits": len(bin(n)[2:]),
        "input_variables_per_membership": 1,
        "total_variables_per_membership": variables,
        "auxiliary_variables_per_membership": variables - 1,
        "quadratic_multiplication_gates_per_membership": gates,
        "five_memberships_variables": 5*variables,
        "five_memberships_quadratic_gates": 5*gates,
        "five_memberships_excludes_sum_constraint": True,
        "positive_checks": positive,
        "uniform_field_controls": negative,
    }
    (HERE / "circuit.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"variables_per_membership": variables,
                      "gates_per_membership": gates,
                      "five_memberships_variables": 5*variables,
                      "uniform_controls_roots": sum(x["is_root"] for x in negative)}))


if __name__ == "__main__":
    main()
