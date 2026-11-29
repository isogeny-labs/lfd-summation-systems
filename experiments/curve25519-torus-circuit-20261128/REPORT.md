# Curve25519 torus-coset Dickson circuit size

The [large torus coset](../curve25519-torus-coset-20261128/REPORT.md)
has a degree-`S` trace-membership polynomial, where
`S=12965132697890207` has 54 bits. The particular binary Dickson
ladder specified in the [protocol](PROTOCOL.md) expresses this
membership condition using **107 variables, including the trace
input, and 106 quadratic multiplication gates**. Five separate
memberships therefore use **535 variables and 530 gates**, before
the five-point sum constraint, curve lift conditions, or any solver
slack variables. These counts are exact for this circuit, not a lower
bound over alternative circuits.

The [checker](check.py) verified the ladder output against the
published Dickson target on 16 coset traces. None of 16 deterministic
uniform field controls satisfied the equation. The [raw result](circuit.json)
records the input hash, every control, and the circuit counts.

The low **equation degree** of this representation does not imply a
low Gröbner solving degree or an `O(p^(1/5))` five-summand target test.
Any claimed `O(p^(2/5))` IC algorithm still needs a complete solver
and cost proof, including independent relation yield and sparse linear
algebra. This exact circuit-size gate makes the missing solver step
concrete; no timed F4 benchmark is inferred from it.

Replay from the repository root:
`PYTHONDONTWRITEBYTECODE=1 python3 experiments/curve25519-torus-circuit-20261128/check.py`.

SHA-256: `PROTOCOL.md` `18c8bd02f1aa248df5a19fe60624c5b54a8e58cbe115527fbc2a3155cfdc7e2e`;
`check.py` `58417300e540f90a3129efecd91161e394d0d96f62b71fd5ca0db9b0ae8f2d1b`;
`circuit.json` `224f48dc5de1d3bd79d8b5947d2de75c5fbfcf855bc61c209a33db4db60d5bae`.
