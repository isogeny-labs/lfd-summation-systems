#!/usr/bin/env python3
"""Exact Frobenius-discriminant and CM norm lower bound."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
P = 2**255 - 19
L = 2**252 + 0x14DEF9DEA2F79CD65812631A5CF5D3ED
FACTORS = (16451, 8312956054562778877481,
           83326725728999296701078628838522133333655224556987)


def gp_isprime(value: int) -> bool:
    run = subprocess.run(["gp", "-q", "-f"],
                         input=f"print(isprime({value}));\n",
                         capture_output=True, text=True, check=True)
    assert run.stderr == "", run.stderr
    assert run.stdout.strip() in ("0", "1"), run.stdout
    return run.stdout.strip() == "1"


def main() -> None:
    t = P + 1 - 8 * L
    delta = t*t - 4*P
    assert delta < 0 and delta % 16 == 0
    assert t % P != 0  # ordinary curve
    n = -delta // 16
    assert n % 4 == 1
    assert n == FACTORS[0] * FACTORS[1] * FACTORS[2]
    assert all(gp_isprime(f) for f in FACTORS)
    # n squarefree and -n = 3 (mod 4), so O_K = Z[sqrt(-n)].
    fundamental_discriminant = -4*n
    assert delta == 4 * fundamental_discriminant
    assert t % 2 == 0
    # Frobenius = t/2 + 2*sqrt(-n), so Z[pi] has index two in O_K.
    out = {
        "schema": "curve25519-endomorphism-degree/v1",
        "protocol_sha256": hashlib.sha256((HERE / "PROTOCOL.md").read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "primality_checker": "PARI/GP isprime",
        "p": str(P), "l": str(L), "trace": str(t),
        "frobenius_discriminant": str(delta),
        "squarefree_n": str(n), "n_prime_factors": [str(f) for f in FACTORS],
        "fundamental_discriminant": str(fundamental_discriminant),
        "maximal_order": "Z[sqrt(-n)]",
        "z_pi_index_in_maximal_order": 2,
        "non_integer_norm_lower_bound": str(n),
        "non_integer_norm_lower_bound_bits": n.bit_length(),
        "qualification": "Algebraic degree lower bound, not evaluation-time lower bound",
    }
    (HERE / "endomorphism-bound.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": "passed", "n_bits": n.bit_length(),
                      "z_pi_index": 2}))


if __name__ == "__main__":
    main()
