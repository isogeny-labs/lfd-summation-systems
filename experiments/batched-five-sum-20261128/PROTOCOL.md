# Batched five-summand relation baseline

Frozen before the checker output. This is a group-only baseline for the
Curve25519 five-summand cost ledger, not a Curve25519 runtime claim.

Use the published local prime-order fixture `p=127`, `E:y^2=x^3+x+26`,
`P=(0,36)`, `r=131`, `Q=[37]P`. Independently verify the curve order and
generator order. Fix four factor-base columns at scalar indices
`[2,7,17,43]`. Draw four target coefficient pairs `(a,b)` from
`random.Random(20261128)`, with `a,b` in `[0,r)` and nonzero `b`.

Enumerate all signed ordered two-sums once. Hash `R_j - two_sum` across
all four targets. Enumerate signed ordered three-sums once and join by
point equality. Verify every emitted five-summand identity on the curve,
deduplicate coefficient rows, compute modular rank, and solve for the
single target logarithm without using the planted scalar or factor-base
scalars in linear algebra. Record all rows and counted point-addition and
lookup operations. Compare the candidate-lookup count with scanning the
three-sum list separately for each target. The asymptotic analysis is
conditional on uniform random targets and sufficiently independent rows.
