# Source-order order-two specialization: local qualification

`formal/N21SummationPairSpecialization.lean` proves the repeated-pair
specialization in the actual source argument order x,y,ones,t. Its 12
declarations are locally kernel qualified. The generic formulas hold over
every commutative ring; only the optional rational target translate uses a
field and the explicit condition t≠1.

## Qualified formulas and indexing

At base stage j, set c=(a+3)^(2^(j+1)). Appending r final pairs of 1 gives

    V_(j+2r) = pairIterate c V_j r = c^(r*4^r) * V_j^(4^r).

The induction uses the exact N14 scalar and the identity
2^(j+2r+1)=2^(j+1)*4^r. The closed form is inherited from the existing
`pairIterate_closed`; it is not re-proved as a separate scalar recurrence.

The source sequence at stage n is x,y,n copies of 1,t, with t at index n+2.
N16 symmetry swaps the final target position j+2r+2 with the base position
j+2. Function-update transport and locality prove the exact sequence
agreement. At r=0 this swap exchanges an index with itself; the endpoint
still holds without a separate nonempty-pair assumption.

For even m=2r+2 input variables, stage 2r represents S_(m+1), and

    S_(2r+3)(x,y,1^(2r),t)
      = ((a+3)^2)^(r*4^r) * S3(x,y,t)^(4^r).

For odd m=2r+3, the arbitrary-ring base form is

    S_(2r+4)(x,y,1^(2r+1),t)
      = ((a+3)^4)^(r*4^r) * S4(x,y,1,t)^(4^r).

Over a field with t≠1, put tau=(t+a+2)/(t-1). The literal coefficient
polynomial satisfies

    S3(1,t,Z) = (t-1)^2 * (Z-tau)^2.

N13's padded quadratic evaluation therefore gives

    S4(x,y,1,t) = (t-1)^4 * S3(x,y,tau)^2,

and the full odd source formula is

    S_(2r+4)(x,y,1^(2r+1),t)
      = ((a+3)^4)^(r*4^r) * (t-1)^(4^(r+1))
          * S3(x,y,tau)^(2*4^r).

All S3/S4 expressions above use curve parameter b=-1-a. The coefficient
((a+3)^4)^(r*4^r) also equals ((a+3)^2)^(2*r*4^r), matching the alternative
historical c=(a+3)^2 notation. No factor is discarded or cancelled.

## Exact receipt

- Source SHA256: `24354c7cedfaafe8e3b6f8a52ece42dac073b3835ee9e3de28d1ffd677a6fcf7`.
- Git blob: `47c27c0881f89d88b421e94deea621c2ae7cb5ea`.
- Lean 4.19.0; Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
- Command: `lake env lean -o .lake/build/lib/lean/N21SummationPairSpecialization.olean N21SummationPairSpecialization.lean`.
- Exit 0 in 11.083 seconds. All 12 expected audits are present once and
  contain only permitted axioms. Both staged exploratory compiles passed.
- `compile.log` and `summary.json` bind the exact source, imported N16,
  dependency manifest, compiler, log hash, and declaration axiom sets.
- No warnings, placeholders, project axioms, native-decide calls, or limit
  overrides. No independent source statement was weakened for compilation.

Independent review is separately recorded. This component does not assert
that its scalar factors or polynomial values are nonzero. The full raw
multivariate/normalized-source transport, coordinate support/no-wrap,
grid nonvanishing, source unit ideal, and analytic growth hypotheses retain
their separate proof obligations.
