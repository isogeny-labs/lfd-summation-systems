# LFD-ECC2K130-JACOBIAN — independent finite-orbit first-jet replay

2026-12-02 UTC. Exact executable replay of the frozen dimension-two control.
This is not a genus-130 Jacobian verdict.

## Inputs and custody

The verifier reads the inverse-orientation coefficient columns from
`2026-12-02-jacobian-f8-execution-receipt.md` on the checked-out tree. The
receipt SHA-256 is
`e04569a54dddd61bf18ea81f3d4365e27660319590d04a2ea84193e6b60052c6`.
The verifier is
`2026-12-02-jacobian-orbit-jet-independent-replay.py`, SHA-256
`79f825ed6e2c80b196508ba463620d8e68e8c6436a26dd05723a52032c818786`.
It uses Python exact integer and bit-polynomial arithmetic only. There are no
random seeds, external packages, timing claims, or paid computation.

## Executed checks

Run from the repository root:

```text
python3 docs/session-logs/2026-12-02-jacobian-orbit-jet-independent-replay.py
```

The verifier independently selects an explicit F64 representation and an
embedded root of `t^3+t^2+1`. It then checks:

- the field inverse law for all 63 nonzero elements;
- all 56 points of `E(F64)` and closure of the implemented group law;
- `#E(F8)=4`, the seven-point 7-torsion subgroup, its Frobenius action, and
  the 14-point `ker(Frob^3+1)` subgroup;
- seven correct and seven wrong-orientation `g^2`-fixed target pairs, with
  intersection only at the origin;
- all seven explicit `T(X,Y)=(X-(Frob-1)Y,[3]Y)` lift identities;
- the five nonzero degree-three orbits;
- all nine affine first jets for both signs of every order-seven point;
- all fifteen boundary-chart first jets;
- a pole-chart control showing that an affine-only screen loses every
  degree-three representative.

The output SHA-256, including its trailing newline, is
`e367cf214a80912cc6830c3b5de765a4a05d43deb108ab7d2513fc9d752abfe0`.
The terminal output was:

```text
field_root=15 E64=56 E8=4 order7=7 anti=14
fixed_g2=7 fixed_wrong_g2=7 intersection=1
degree3_orbits=5
affine_jets={2: [(0, 0, 0), (5, 2, 4), (5, 2, 4)], 4: [(6, 4, 7), (6, 4, 7), (0, 0, 0)], 7: [(3, 7, 2), (0, 0, 0), (3, 7, 2)]}
boundary_jets={'Q,O': [(6, 0, 5), (5, 0, 3), (3, 0, 6)], '-Q,O': [(6, 0, 5), (5, 0, 3), (3, 0, 6)], 'P,O': [(0, 6, 0), (0, 5, 0), (0, 3, 0)], 'Q,P': [(5, 0, 5), (3, 0, 3), (6, 0, 6)], 'P,-Q': [(6, 6, 6), (5, 5, 5), (3, 3, 3)]}
source_sha256=79f825ed6e2c80b196508ba463620d8e68e8c6436a26dd05723a52032c818786
PASS: independent finite-orbit and first-jet replay (dimension-two control only)
```

## Result and limits

The arithmetic tables in PRs #317 and #319 replay exactly. For each of the
three preferred divisors, exactly one degree-two orbit has zero full first
jet. The other six affine divisor/orbit combinations and all fifteen
degree-three combinations have a nonzero first jet. Under the previously
archived global-section, descent, geometric-integrality, and delta premises,
this supports the conditional normalization-genus-three conclusion.

This executable does not independently prove those global geometric premises.
It verifies a dimension-two nonprincipal-polarization control and does not
bear directly on whether the 130-dimensional principally polarized member of
the ECC2K-130 Weil-factor isogeny class is in the Torelli locus. It does not
construct a genus-130 curve, an isogeny to its Jacobian, an evaluatable
transfer, or an ECDLP improvement.

The genus-130 gate remains open. The natural Weil factor is not principally
polarizable. Candidate principally polarized members have no order-131
automorphism, known Galois-cover routes are closed, and the general
non-Galois or no-map-to-E cases have no known decision procedure. An
affirmative result would still require an explicit curve and evaluatable map.

## Run report

Repository main was `04a7eafc19b9162a97d2a4b48cc174f0a8385d89` at task
start. Root `AGENTS.md` was read before mutation. PR #322 had merged only its
tracking-line update and supplied no replay source. This task used a dedicated
branch and tracking-only PR #325, which repository automation merged before
the evidence commit. The substantive replay is in successor draft PR #326.
Available checks included two exact executions of
the verifier, source/input/output hashing, an in-memory Python syntax compile,
and `git diff --check`. The workspace-style `tools/results.py validate` command
is not present in this repository. No merge is requested. Independent review
of both this implementation and the inherited geometric premises remains
open.
