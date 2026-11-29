#!/usr/bin/env python3
"""Exact Curve25519 p-1 factor-base size gate; requires PARI/GP."""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
P = 2**255 - 19
L = 2**252 + 0x14DEF9DEA2F79CD65812631A5CF5D3ED
SMALL_ODD = 65147
LARGE_ODD = 74058212732561358302231226437062788676166966415465897661863160754340907
SMOOTH = 4 * 3 * SMALL_ODD


def gp_prime(n: int) -> bool:
    run = subprocess.run(["gp", "-q", "-f"],
                         input=f"print(isprime({n}));\n",
                         text=True, capture_output=True, check=True)
    assert run.stderr == "", run.stderr
    assert run.stdout.strip() in ("0", "1"), run.stdout
    return run.stdout.strip() == "1"


def fifth_root_floor(n: int) -> int:
    lo, hi = 0, 1 << ((n.bit_length() + 4) // 5)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**5 <= n:
            lo = mid
        else:
            hi = mid
    assert lo**5 <= n < (lo + 1)**5
    return lo


def main() -> None:
    assert P - 1 == SMOOTH * LARGE_ODD
    assert gp_prime(SMALL_ODD) and gp_prime(LARGE_ODD)
    assert SMOOTH == 781764 and LARGE_ODD > 100000
    threshold = fifth_root_floor(P)
    support = math.comb(2 * SMOOTH + 4, 5)
    assert support < L
    out = {
        "schema": "curve25519-field-subgroup-screen/v1",
        "protocol_sha256": hashlib.sha256((HERE / "PROTOCOL.md").read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "primality_checker": "PARI/GP isprime",
        "p": str(P), "l": str(L),
        "p_minus_1_factorization": {"2": 2, "3": 1, str(SMALL_ODD): 1,
                                      str(LARGE_ODD): 1},
        "largest_100000_smooth_divisor": SMOOTH,
        "floor_p_to_one_fifth": threshold,
        "five_sum_signed_support_upper_bound": str(support),
        "uniform_target_hit_probability_upper_bound": f"{support}/{L}",
        "log2_hit_probability_upper_bound": math.log2(support) - math.log2(L),
        "note": "All roots treated as valid curve columns; actual base cannot be larger.",
    }
    (HERE / "field-subgroup.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": "passed", "smooth_divisor": SMOOTH,
                      "fifth_root_floor": threshold,
                      "log2_hit_upper_bound": out["log2_hit_probability_upper_bound"]}))


if __name__ == "__main__":
    main()
