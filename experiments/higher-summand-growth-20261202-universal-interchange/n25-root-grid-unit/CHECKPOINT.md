# N25 actual normalized source unit: kernel checkpoint

Parent PR #365. Source `formal/ICFallDegrees/HigherSummandUnit.lean` is
qualified by Lean 4.19.0, exit 0 in 8.456 seconds. All six printed
declarations exactly match the source and use only propext,
Classical.choice and Quot.sound. The final source, direct project imports,
Mathlib revision, compiler, manifest and log are bound by `summary.json`.

Source SHA256:
`1518b1a8ff5e5e2b97b8da67dd2e247f05c242031c51c24266b82d85621b1e51`.
Git blob: `3482d48626fa2504409040b5b26028122ed75500`.

## Qualified endpoint

For every stage j, positive chain depth k and natural lower bound L,
`exists_prime_root_grid_unit` supplies a prime p such that

    L < p,
    2*2^k < p,
    2^k divides p−1,
    p % 3 = 2,
    (2*2^k)^(j+2) + 5 < p.

For that field it supplies t,y with

    y²=t³−1, y≠0, t≠0, t≠1, t≠−2,

and every actual stage-j polynomial is nonzero at t over the full root
grid of arity j+2. The final conclusion is

    1 ∈ Ideal.span (HigherSummandRaw.inputs j k hk 0 (-1) t).

These inputs are exactly the source chain equations together with the
actual normal form of the depth-zero embedding of
`HigherSummandRaw.raw j 0 (-1) t`. The raw polynomial is N12's canonical
recursion over multivariate coefficients, evaluated at its pinned final
target. No arbitrary replacement polynomial, assumed grid nonvanishing,
or assumed unit membership remains in this endpoint.

## Assembly and fidelity

`rootGrid` is `Fintype.piFinset` of the entire finite set of N-th roots of
one, where N=2^k. Membership is exactly the coordinatewise root condition.
N|(p−1) supplies a primitive root through the existing UnitInstance law;
the named primitive-root and finite-product cardinality theorems give
`rootGrid.card=N^(j+2)`. The natural power identity

    2*(N^(j+2)*2^(j+1))=(2*N)^(j+2)

instantiates N22's strict +5 threshold without slack. N22 proves the
point and all scalar nonvanishing. N23 `eval_raw` identifies those values
with evaluation of the exact raw source. N15
`unit_of_raw_grid_nonzero` proves the exact normalized input ideal
contains one. N24 supplies primes above the maximum of L, 2N and the
target-existence bound. The witness's primality proof is installed as
`Fact p.Prime` explicitly in the dependent endpoint.

The target-only theorem includes k=0. Unit membership uses k>0 because
the raw embedding is defined at depth zero within a nonempty chain. No
source degree bound or no-wrap premise is needed for this unit theorem.
It uses the complete root grid, with no sampled-grid or distinct-prefix
assumption.

## Verification and remaining scope

`attempt-1.log` and `attempt-1.json` preserve the initial source and log
hashes. Its only error was the positivity tactic seeing an unresolved
natural exponent while instantiating the nth-root membership rewrite.
The repair states `0<(2:Nat)^k` before rewriting; no statement changed.
Independent semantic review passed the complete candidate. The reviewer
owns the separate final source/log review and receipt.

N23's even/odd growth adapters still require their explicit prime ideal,
coordinate exclusion and FEI premises. N25 discharges their source-unit
obligation and supplies the target/characteristic guards; it does not
claim those function-field or FEI obligations. Native interpolation or
DFT producer correctness, runtime estimates and standard-curve claims
are also outside this theorem.
