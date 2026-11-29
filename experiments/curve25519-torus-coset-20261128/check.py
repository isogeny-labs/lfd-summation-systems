#!/usr/bin/env python3
"""Exact large norm-one coset; sampled target-curve lift diagnostic."""
from __future__ import annotations

import hashlib
import json
import random
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = 2**255 - 19
A = 486662
FACTORS = (60824497, 213156431)
S = FACTORS[0] * FACTORS[1]


class Fp2:
    def __init__(self, a: int, b: int = 0):
        self.a, self.b = a % P, b % P

    def __mul__(self, other: "Fp2") -> "Fp2":
        return Fp2(self.a*other.a + 2*self.b*other.b,
                   self.a*other.b + self.b*other.a)

    def __pow__(self, n: int) -> "Fp2":
        assert n >= 0
        out = Fp2(1)
        base = self
        while n:
            if n & 1:
                out = out * base
            base = base * base
            n >>= 1
        return out

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Fp2) and (self.a, self.b) == (other.a, other.b)


def gp_isprime(n: int) -> bool:
    run = subprocess.run(["gp", "-q", "-f"], input=f"print(isprime({n}));\n",
                         text=True, capture_output=True, check=True)
    assert run.stderr == "", run.stderr
    assert run.stdout.strip() in ("0", "1"), run.stdout
    return run.stdout.strip() == "1"


def dickson(n: int, x: int) -> int:
    """Return D_n(x)=z^n+z^-n when x=z+z^-1."""
    a, b = 2, x
    for bit in bin(n)[2:]:
        middle = (a*b-x) % P
        if bit == "0":
            a, b = (a*a-2) % P, middle
        else:
            a, b = middle, (b*b-2) % P
    return a


def main() -> None:
    assert P % 8 == 5 and pow(2, (P-1)//2, P) == P-1
    assert all(gp_isprime(q) for q in FACTORS)
    assert (P+1) % S == 0
    one = Fp2(1)
    h = Fp2(-3, 2)
    assert (h.a*h.a-2*h.b*h.b) % P == 1
    assert h**(P+1) == one
    z = h**((P+1)//S)
    assert z**S == one
    assert all(z**(S//q) != one for q in FACTORS)
    assert h**(2*S) != one
    c = 2*(h**S).a % P

    rng = random.Random(20261128)
    records = []
    seen = set()
    lifts = 0
    for _ in range(1024):
        k = rng.randrange(S)
        g = h * (z**k)
        assert (g.a*g.a-2*g.b*g.b) % P == 1
        u = 2*g.a % P
        assert dickson(S, u) == c
        rhs = u*(u*u+A*u+1) % P
        character = 0 if rhs == 0 else (1 if pow(rhs, (P-1)//2, P) == 1 else -1)
        lifts += character >= 0
        records.append({"exponent": k, "u": str(u), "character": character})
        seen.add(u)
    assert dickson(0, 123) == 2 and dickson(1, 123) == 123
    assert dickson(2, 123) == (123*123-2) % P
    out = {
        "schema": "curve25519-large-torus-coset/v1",
        "protocol_sha256": hashlib.sha256((HERE / "PROTOCOL.md").read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "p": str(P), "montgomery_a": A, "subgroup_order": S,
        "subgroup_order_prime_factors": FACTORS,
        "h": [str(h.a), str(h.b)], "z": [str(z.a), str(z.b)],
        "h_squared_outside_subgroup": True,
        "exact_coset_trace_cardinality": S,
        "dickson_index": S, "dickson_target": str(c),
        "dickson_binary_length": S.bit_length(),
        "sample_seed": 20261128, "sample_size": len(records),
        "sample_unique_traces": len(seen), "sample_lifts": lifts,
        "sample_records": records,
        "qualification": "Sample lift rate; full target-curve base cardinality unproved",
    }
    (HERE / "torus-coset.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": "passed", "S": S, "S_bits": S.bit_length(),
                      "sample_lifts": lifts, "sample_size": len(records),
                      "unique_traces": len(seen)}))


if __name__ == "__main__":
    main()
