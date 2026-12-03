# N26 target transport: kernel checkpoint

Parent PR #365. `formal/N26OrderTwoTargetTransport.lean` qualified unchanged
on its first focused pass. Final Lean 4.19.0 qualification exited 0 in
3.387 seconds, with all four exact audits using only propext,
Classical.choice and Quot.sound. `summary.json` binds the final source,
direct project import, pinned Mathlib, compiler, manifest and log.

Source SHA256:
`7cbb47d109f2b7d5e74431dc5c76bc96b34638450f4117956e1bd31df032b47e`.
Git blob: `ab47891faa2c78391812f6e8038de11b806a986d`.

## Exact algebraic transport

Over every field, from `y²=t³+a*t−1−a` and t≠1, define

    t'=(t+a+2)/(t−1),    y'=−(a+3)*y/(t−1)^2.

The proved identity is `y'²=t'³+a*t'−1−a`. It has no nonzero-ordinate or
nonsingularity premise and remains valid when a+3=0. The separate guard
theorem uses a+3≠0, y≠0 and t+a+2≠0 to obtain t'≠0, t'≠1 and y'≠0.

The abscissa is literally the pre-existing `rationalZ a t`; a one-line
commutative-addition identity reconciles its numerator t+2+a with N21's
t+a+2. Both abscissa guards reuse the named rationalZ theorems. Only the
ordinate curve identity and the nonzero ordinate product are new.

## E0 specialization

For prime p>5 and N25's target y²=t³−1, y≠0, t≠1, t≠−2, the theorem
`e0_target_transport_zmod` yields

    t'=(t+2)/(t−1),    y'=−3*y/(t−1)^2,
    y'²=t'³−1,        t'≠0, t'≠1, y'≠0.

The nonzero scalar three is derived directly from p>5 and ZMod's
natural-cast divisibility law. N25's strict size bound implies p>5, so no
new target exclusion is needed for this application. The original target
already has t≠0 and y≠0; both parity targets therefore meet the algebraic
coordinate guards of the existing non-two-torsion function-field modules.

## Verification boundary

The existing GrowthRationalMobius prerequisite was built successfully;
its focused build log is retained. `attempt-1.log` is successful, and the
final `compile.log` also produces the importable olean. No source repair,
placeholder, extra axiom, native evaluation or raised resource limit was
needed. The reviewer owns the separate exact-source independent review.

This is a direct field identity and guard theorem. It does not claim an
elliptic group-law identification, a CurveModel, global height bounds,
circuit spread, FEI or the final growth conclusion. Those remain separate
assemblies with their exact hypotheses.
