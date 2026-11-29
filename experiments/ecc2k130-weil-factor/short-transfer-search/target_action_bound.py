#!/usr/bin/env python3
"""Exact integer checks for Blichfeldt bounds on two transfer lattices."""

import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
full = json.loads((HERE / "FULL_CONTROLS.json").read_text())
unit = json.loads((HERE / "UNIT_CONTROLS.json").read_text())
original = json.loads((HERE / "CONTROLS.json").read_text())
assert full["status"] == "full_lattice_verified"
assert full["hom_lattice_index_over_O_K"] == 263

n = 260
p2 = 146505763881528721
r = 680564733841876926932320129493409985129
assert unit["target_order"] == original["target_order"] == r
assert (unit["alpha_mod_target"] * unit["zeta_mod_target"] - 1) % r == 0
assert original["controls"]["frobenius_minus_one_target_residue"] == 0
assert math.gcd(r, 263) == 1
det = 7**130 * p2**2
assert int(full["full_gram_determinant"]) == det
assert int(full["expected_determinant"]) == det

# Blichfeldt: gamma_260 <= (2/pi) * (131!)^(1/130).
# Degree = squared lattice length / 2, so the two upper bounds are
# sqrt(7)/pi * (131! * p2)^(1/130), with an extra r^(1/130)
# when passing to the index-r target-action kernel.
# pi > 314159/100000. Raising both sides to 130 leaves integer tests.
pi_num, pi_den = 314159, 100000
base = 7**65 * math.factorial(131) * p2 * pi_den**130
assert base < 59**130 * pi_num**130
assert base * r < 116**130 * pi_num**130

print(json.dumps({
    "dimension": n,
    "full_gram_determinant": str(det),
    "target_action_image_order": str(r),
    "full_degree_at_most": 58,
    "target_kernel_degree_at_most": 115,
    "pi_lower_bound": "314159/100000",
}, indent=2))
