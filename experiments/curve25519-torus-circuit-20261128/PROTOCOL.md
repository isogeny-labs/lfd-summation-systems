# Dickson circuit size gate

Freeze this protocol before running the checker. Use the exact Curve25519
torus-coset constants from `../curve25519-torus-coset-20261128/torus-coset.json`.
Construct the straight-line binary Dickson circuit for its 54-bit index
`S`, beginning with `a=D_1(u)=u`, `b=D_2(u)=u^2-2`. For each remaining
bit, use `D_(2n)=a^2-2`, `D_(2n+1)=ab-u`, and
`D_(2n+2)=b^2-2`. Omit the final unused `b` output. Count input,
intermediate, and final variables and quadratic multiplication gates.
Do not claim this circuit minimizes arithmetic-circuit size.

Evaluate the circuit on the first 16 published coset traces and compare
its output with the published Dickson target. Evaluate 16 deterministic
uniform field elements with seed 20261128 as negative controls, recording
any root instead of assuming all fail. Record hashes of the protocol,
checker, and input JSON. The count is a representation-size diagnostic,
not a solving-degree or runtime estimate.
