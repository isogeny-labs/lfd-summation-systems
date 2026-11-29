#!/usr/bin/env python3
"""Exact Curve25519 norm-one torus and twist subgroup-size checks."""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
P = 2**255 - 19
L = 2**252 + 0x14DEF9DEA2F79CD65812631A5CF5D3ED
LIMIT = 100000


def primes_through(limit: int) -> list[int]:
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            sieve[i*i::i] = b"\x00" * (((limit - i*i) // i) + 1)
    return [i for i in range(2, limit + 1) if sieve[i]]


def small_factor_part(n: int, primes: list[int]) -> tuple[dict[int, int], int]:
    factors = {}
    for q in primes:
        while n % q == 0:
            factors[q] = factors.get(q, 0) + 1
            n //= q
    return factors, n


def root_floor(n: int, k: int) -> int:
    lo, hi = 0, 1 << ((n.bit_length() + k - 1) // k)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**k <= n:
            lo = mid
        else:
            hi = mid
    assert lo**k <= n < (lo + 1)**k
    return lo


def gp_isprime(n: int) -> bool:
    run = subprocess.run(["gp", "-q", "-f"], input=f"print(isprime({n}));\n",
                         text=True, capture_output=True, check=True)
    assert run.stderr == "", run.stderr
    assert run.stdout.strip() in ("0", "1"), run.stdout
    return run.stdout.strip() == "1"


def main() -> None:
    t = P + 1 - 8*L
    torus_order = P + 1
    twist_order = P + 1 + t
    primes = primes_through(LIMIT)
    torus_factors, torus_cofactor = small_factor_part(torus_order, primes)
    twist_factors, twist_cofactor = small_factor_part(twist_order, primes)
    torus_smooth = math.prod(q**v for q, v in torus_factors.items())
    twist_smooth = math.prod(q**v for q, v in twist_factors.items())
    assert torus_smooth * torus_cofactor == torus_order
    assert twist_smooth * twist_cofactor == twist_order
    assert torus_factors == {2: 1, 5: 2, 79: 1}
    assert torus_smooth == 3950
    assert twist_factors == {2: 2} and twist_smooth == 4
    assert gp_isprime(twist_cofactor)
    lower_scale = root_floor(P**3, 20)
    upper_scale = root_floor(P, 5)
    assert torus_smooth < lower_scale < upper_scale
    support = math.comb(2*torus_smooth + 4, 5)
    assert support < L
    out = {
        "schema": "curve25519-torus-twist-screen/v1",
        "protocol_sha256": hashlib.sha256((HERE / "PROTOCOL.md").read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "p": str(P), "l": str(L), "trace": str(t),
        "small_prime_limit": LIMIT,
        "torus_order": str(torus_order),
        "torus_factors_below_limit": {str(q): v for q, v in torus_factors.items()},
        "torus_remaining_cofactor": str(torus_cofactor),
        "torus_largest_limit_smooth_divisor": torus_smooth,
        "twist_order": str(twist_order),
        "twist_factors_below_limit": {str(q): v for q, v in twist_factors.items()},
        "twist_remaining_prime": str(twist_cofactor),
        "twist_largest_limit_smooth_divisor": twist_smooth,
        "floor_p_to_three_twentieths": lower_scale,
        "floor_p_to_one_fifth": upper_scale,
        "torus_five_sum_signed_support_upper_bound": str(support),
        "torus_uniform_hit_upper_bound": f"{support}/{L}",
        "torus_log2_hit_upper_bound": math.log2(support) - math.log2(L),
        "qualification": "Subgroup-size screen, not a relation solver or cost proof",
    }
    (HERE / "torus-twist.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": "passed", "torus_smooth": torus_smooth,
                      "twist_smooth": twist_smooth,
                      "lower_scale": lower_scale,
                      "torus_log2_hit_bound": out["torus_log2_hit_upper_bound"]}))


if __name__ == "__main__":
    main()
