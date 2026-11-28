#!/usr/bin/env python3
"""Exact counting gate for two-summand normal-basis Hamming balls at n=131."""
from __future__ import annotations

import json
import math
from pathlib import Path

N = 131
R = 680564733841876926932320129493409985129
TORSION_CHOICES = 4
ORBIT_CREDIT = N


def row(weight: int) -> dict:
    abscissas = sum(math.comb(N, j) for j in range(weight + 1))
    point_cap = 2 * abscissas  # binary Weierstrass x has at most two y values
    pair_cap = point_cap * point_cap
    numerator = TORSION_CHOICES * ORBIT_CREDIT * pair_cap
    # For uniform R in the order-R subgroup, linearity of expectation and
    # Markov/union bounds give P(any hit among 131 conjugates) <= numerator/R.
    return {"weight": weight, "abscissas": abscissas,
            "point_cap": point_cap, "ordered_pair_cap": pair_cap,
            "probability_upper_numerator": min(numerator, R),
            "probability_upper_denominator": R,
            "log2_inverse_probability_lower": max(0.0, math.log2(R) - math.log2(numerator))}


def main() -> None:
    rows = [row(w) for w in range(2, 7)]
    out = {"schema": "hamming-w2-n131-gate/v1", "field_degree": N,
           "prime_subgroup_order": R, "torsion_choices_granted": TORSION_CHOICES,
           "frobenius_targets_granted": ORBIT_CREDIT,
           "rho_sqrt_order_log2": math.log2(R) / 2,
           "rows": rows}
    assert rows[0]["abscissas"] == 8647
    assert rows[0]["log2_inverse_probability_lower"] > 90
    target = Path(__file__).with_name("results.json")
    target.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    for item in rows:
        print(item["weight"], item["abscissas"],
              f"2^{item['log2_inverse_probability_lower']:.3f}")


if __name__ == "__main__":
    main()
