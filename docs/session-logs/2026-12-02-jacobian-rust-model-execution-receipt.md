# LFD-ECC2K130-JACOBIAN: Rust replay and explicit genus-three control

2026-12-02. Evidence PR #337; tracking-only PR #333 merged before this evidence. Exact local execution with pinned Rust
1.85.1, one coordinator and three delegated agents. This bounded continuation
is complete. The general genus-130 realization remains open.

## Main result

Under the finite construction certificates reviewed in the
[global geometry proof](2026-12-02-jacobian-global-geometry-review.md), the
three preferred divisors on the dimension-two trace-kernel surface have
smooth normalizations in the same abstract F2-isomorphism class:

\[
C_*:\quad y^2+y=x+\frac{x}{x^3+x+1}+1.
\]

Taking the smooth projective model is part of this statement. With
`Y=(x^3+x+1)y`, an equivalent polynomial presentation of its function field is

\[
Y^2+(x^3+x+1)Y=x^7+x^6+x^4+x^3+1.
\]

The reasoning is constructive at the level of an abstract model:

1. The exact corrected line-bundle pullback has square 90 under an etale
   degree-nine map, giving divisor square 10 and arithmetic genus six.
2. The reviewed cusp and integrality arguments, followed by the complete
   orbit screen, give one rational cusp and one degree-two closed node,
   with normalization genus `6-1-2=3`.
3. Simultaneous inversion fixes the divisors and has four geometric fixed
   points on their normalizations. Wild Riemann-Hurwitz forces the quotient
   to be P1/F2, with four simple Artin-Schreier poles, of closed degrees
   one and three.
4. Every such normalization has a model
   `y^2+y=x+r(x)/(x^3+x+1)+c`, with nonzero binary numerator of degree
   below three and binary c. The written reduction works over F2 and is
   exhaustive; it is not an unproved model-search heuristic.
5. Exactly one of these fourteen models has the required counts `(1,5,4)`:
   `r=x,c=1`. Complete family membership plus uniqueness identifies the
   isomorphism class. A zeta match without the membership proof would not.

The [second mathematical review](2026-12-02-jacobian-orbit-jet-arithmetic-review.md)
checks the hyperellipticity deduction and completeness of the model family.
These are independent agent reviews, not human review or proof-assistant
certificates. Explicit rational functions realizing the normalization maps
to each archived divisor have not been constructed.

## Executed arithmetic

The standalone [Rust replay](2026-12-02-jacobian-orbit-jet-independent-replay.rs)
consumes the unchanged coefficient receipt and uses no external crates.
The frozen Python source remains unchanged and is used only for comparison.

| Check | Result |
|---|---|
| Field multiplication, two implementations | 4096/4096 products agree |
| Nonzero inverses | 63/63 pass |
| E(F64) enumeration and closure | 56 points; 3136/3136 closure pairs |
| E(F8), order-seven subgroup, anti-invariant subgroup | 4, 7, 14 points |
| Correct/wrong g-squared fixed sets | 7 each; intersection is origin only |
| Explicit common-cover lift identities | 7/7 pass |
| Degree-three target orbits | 5 disjoint orbits; all 15 points covered |
| Frozen affine first-jet triples | 9/9 match; both signs checked, 18 evaluations |
| Frozen boundary first-jet triples | 15/15 match |
| Full quadratic Hasse coefficients | 3 triples, checked at both lifted signs |
| Individual node branch lines fixed by correct g-squared action | 12/12 |
| Individual branch lines rejected by wrong orientation | 12/12 |
| Receipt parser tests | 6 pass: 1 acceptance and 5 mutation rejections |
| Artin-Schreier model census | 14/14 models; 1 survivor |
| Translated-cubic controls | 14/14 agree |

The full quadratic Hasse triples `(u^2,uv,v^2)` are `(5,3,5)`, `(6,5,6)`,
and `(3,6,3)` for the A, C, and B orbit representatives respectively, in
the frozen F8 encoding. Their mixed coefficients are nonzero. The two
branches of every geometric node are individually fixed by the residue
field's arithmetic action; this verifies splitness directly, independently
of the previous normalization point-count argument.

The boundary-control interpretation has been corrected without changing
frozen files or values. All five prescribed representatives need a boundary
chart, but four target orbits admit alternate regular affine source lifts.
Only the nonzero two-torsion orbit, represented by `(P,O)`, has none. The
Rust verifier checks both facts and the representative-to-orbit association.

## Exact upstream replay

All five existing sources compiled with warnings denied and overflow checks
under Rust 1.85.1. Each execution exited zero, emitted its original PASS
marker, and reproduced the exact stdout SHA-256 in its archived receipt.

| Frozen computation | Reproduced stdout SHA-256 |
|---|---|
| Split theta projector | `85b3827706ff8c95d68c61dcc6f8d3742558b531702842bea75480f1d0027ac5` |
| Projective twist frame | `7491e67458758728655b5f59d690c347c1c18841028711ded6bf6fd5d2a2b71f` |
| F8 coefficient descent | `a21a8069fbbb1a03f85fa621c43fb0004fca41371508ea822956832b07bd6471` |
| Origin jets | `3ab3ae82805e76183e299fefa0554b3534c197b9184164baee14fbae5ce0cfcc` |
| Cubic cusp | `734fc1da45b068e394cd5f036bf40089e78bd17ebf35fbdeba4fe049cbf10af5` |

The twist replay checks 149,050 scalar cross identities on the disjoint
pole-safe grid, with zero failures and 59,215 altered-matrix failures.
Together with the reviewed strict zero bounds, these are finite global
identity certificates, not a statistical sampling argument.

## Reproduction and saved evidence

From the repository root:

```bash
rustup toolchain install 1.85.1 --profile minimal --no-self-update
bash scripts/check_jacobian_orbit_jet_replay.sh /tmp/jacobian-orbit-jet
```

The harness checks the frozen receipt and Python source hashes; compiles
Rust with edition 2021, optimization level two, overflow checks and warnings
denied; runs the arithmetic verifier and parser tests; compares all core
results against the unchanged Python replay; and executes the model screen.
Each executable has a 120-second cap. No random inputs, timing comparisons,
or paid-compute claims are used.

The [evidence directory](../../experiments/jacobian-orbit-jet-20261202/)
contains the machine-readable qualification, exact replay and model stdout,
parser-test log, original Python stdout, compiler identity, input hashes,
and the five upstream replay records. In particular:

- [qualification.json](../../experiments/jacobian-orbit-jet-20261202/qualification.json)
  records all observed jet values, branch checks, fourteen model rows and
  source/output custody.
- [upstream-replays.json](../../experiments/jacobian-orbit-jet-20261202/upstream-replays.json)
  binds the five upstream executions to their unchanged sources and receipts.
- [genus3-model-screen.log](../../experiments/jacobian-orbit-jet-20261202/genus3-model-screen.log)
  preserves all fourteen candidates, including failures to match the target.

The model has point counts `#C*(F2)=1`, `#C*(F4)=5`, `#C*(F8)=4` and

\[
P_{C_*}(X)=X^6-2X^5+2X^4-3X^3+4X^2-8X+8
=(X^4-X^3-X^2-2X+4)(X^2-X+2).
\]

The extra elliptic factor is explicit in this polynomial. The surface
control is nonprincipally polarized; its genus-three normalization is not
a principally polarized genus-130 realization.

## Infrastructure failures retained and CI status

An initial Rust installation in the default home filesystem failed with
`No space left on device`. A later reviewer attempt failed for the same
reason before compilation. Installing the minimal pinned toolchain in this
task's workspace succeeded. No user files or unrelated toolchains were
deleted. The initial Rust author compile rejected an unused local basis
under `-D warnings`; that unused construction was removed before the
successful frozen runs. These are recorded infrastructure/development
failures, not negative mathematical outcomes.

The new independent CI job runs the same qualification harness and saves
its receipts even when another repository job fails. It is included in the
aggregate check alongside the unchanged Python and Lean requirements.
Local qualification passed. Full remote CI is reported separately in the
PR and must not be inferred from these local results.

## Next gate

Construct explicit rational functions on C* giving the normalization maps
to the archived divisors, then verify the maps on function fields and all
exceptional charts. The abstract model has been identified; those
evaluatable maps remain missing. The general ECC2K-130 Torelli question,
high-dimensional construction, and end-to-end ECDLP advantage remain open.
