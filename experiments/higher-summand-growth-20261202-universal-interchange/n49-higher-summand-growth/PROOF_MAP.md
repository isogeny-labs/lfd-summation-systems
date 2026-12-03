# N49: actual higher-summand growth assembly

Status: six-field gate and exact interface plan, written before formal
edits. Parent continuous task and component tracking PR #370. Source
owner `/root/runtime_restore`; sole Lean/Lake executor
`/root/interchange_proof`; independent reviewer `/root`.
New source: `formal/ICFallDegrees/HigherSummandGrowth.lean`.
All predecessor modules remain frozen. N48 is the only prerequisite
still awaiting its final exact qualification when this gate is written.

## Final actual endpoint

Let j,k,D,L be natural numbers with

```text
j+2 <= k,    1 <= D,    14*D+10 <= k.
```

The number of summands is m=j+2, so the literal canonical raw polynomial
is N12/N23's S_(m+1)=S_(j+3), with its j+2 summand variables in their
original order and the target t pinned last. The actual input set is

```text
HigherSummandRaw.inputs j k hk 0 (-1) t
  = chainInputs (ZMod p) (j+2) k
      union {normalForm(chainInputs, rawEmbed(raw j 0 (-1) t))}.
```

Here hk:k>0 follows from j+2<=k. The final existence theorem will prove
there is a prime p with

```text
L < p,
2*2^k < p,
2^k divides p-1,
p % 3 = 2,
(2*2^k)^(j+2)+5 < p,
```

and actual t,Y in ZMod p with Y²=t³−1, Y≠0, t≠0, t≠1 and t≠−2, for
which the exact input ideal contains one and

```text
not HasLFDBound(inputs, D),
HasLFDBound(inputs, (j+2)*k+1).
```

The final theorem takes no FEI, spread, CurveModel, grid-nonvanishing,
unit-ideal, source-polynomial, or last-fall-degree-existence hypothesis.
All such obligations that occur in the intermediate lemmas are
discharged from the named qualified components. A final minimum/floor
window may be added after this main endpoint qualifies, using ordinary
natural well-ordering and the same two established bounds.

## Six-field gate

| Field | Exact assembly |
| --- | --- |
| **1. Structure above** | The literal N23 raw, normal form, and input set; actual N25 prime/target/unit witnesses; N26 target transport; N27 actual prime evaluation kernels; N48 actual elliptic FEI; existing HasLFDBound and chain reduced-space bound. |
| **2. Existing theorem used as stated** | `HigherSummandUnit.exists_prime_root_grid_unit`; `HigherSummandTargetTransport.e0_target_transport_zmod`; `HigherSummandFunctionField.e0_even_kernel_data`, `e0_odd_kernel_data`, `sourceKernel_isPrime`; `GrowthEllipticSpread.actual_fei_linear`; `HigherSummandRaw.inputs_even_lfd_gt`, `inputs_odd_lfd_gt`; `ChainQuotient.reduced_inputs_lfd_bound`; `ChainClosureBridge.normalForm_reduced`; `Nat.even_or_odd`; ZMod's natural-cast divisibility law. |
| **3. Object/predicate/morphism** | Exactly HigherSummandRaw.inputs on Fin((j+2)*k), with a=0,b=−1. The parity slice is N23's exact first-two-coordinate chain specialization. The source target remains t in both cases; only the lower-bound evaluation kernel uses the translated target in the odd case. |
| **4. Assembly probe** | First qualify the E0 scalar guards, the generic normalized-input upper bound, and the parity composition using N48 after it is importable. Then qualify the closed existence theorem on the same source, selected exact audits, and final source/import/manifest/log receipt. All compilation is queued through the sole executor. |
| **5. Missing components only** | The explicit E0 discriminant guard and composition of already-proved actual interfaces. No new recursion, support estimate, derivation, determinant, unit argument, or analytic model is introduced. |
| **6. Inheritance** | Actual unit witnesses come from N25's full grid and N22/N20 nonvanishing. Actual FEI comes from N48's proved standard-field spread, using N27's exact kernel. Parity membership and the no-wrap step are N23's proved source adapter. The upper bound follows from the actual generator being a normal form in the existing reduced chain space. |

## Guard discharges

The N25 witness is already valid for every positive k, every j and every
requested lower bound L. Its strict threshold `(2*2^k)^(j+2)+5<p`
implies p>5 without imposing a new prime-size bound. Its `2*2^k<p`
implies the exact N48 requirement `2*2^k+1<=p`. The input depth condition
j+2<=k implies k>0; the analytic depth condition and D>=1 imply k>=24,
though no extra k>=24 premise is needed in the main statement.

The only new scalar computation is the actual standard discriminant

```text
(shortCurve (0:K) (-1)).Delta = -(2^4 * 3^3).
```

This follows by unfolding the pinned Weierstrass b2,b4,b6,b8 and Delta
definitions. Over ZMod p, p>5 implies both 2 and 3 are nonzero by
`ZMod.natCast_zmod_eq_zero_iff_dvd` and the elementary divisor bound.
Thus Delta is nonzero. This excludes the singular characteristics
exactly where needed; it does not require p>432 or assume nonsingularity.

N48 actual_fei_linear has the exact argument order

```text
p, hp:2<p, a,b,t,Y, hDelta, hR, hY, ht,
k,D, hD:1<=D, hlarge:2*2^k+1<=p, hdepth:14*D+10<=k.
```

It returns FEI(sourceKernel(a,b,t,Y),k,D−1). Its prime-field Frobenius
coefficient field and standard function field are constructed inside
N48's proof; neither is an additional final assembly assumption.

## Exact parity composition

Write j=2r or j=2r+1 using the existing natural parity theorem.

For j=2r, use N27's sourceKernel(0,−1,t,Y). It is prime, excludes both
coordinate variables, and contains S3poly(0,−1,t). The original target
guards and the explicit E0 discriminant discharge N48 actual FEI. Apply
N23 inputs_even_lfd_gt with a=0 and the N25 unit witness.

For j=2r+1, retain the source input set at the original t. N26 provides

```text
t'=(t+2)/(t−1),    Y'=−3Y/(t−1)^2,
Y'^2=t'^3−1,      t'!=0, t'!=1, Y'!=0.
```

Its premises p>5,Y!=0,t!=1,t!=−2 are exactly supplied by N25. N27's
odd kernel data prove primality/exclusion/S3 membership for
sourceKernel(0,−1,t',Y'). Apply N48 FEI to that kernel and then N23
inputs_odd_lfd_gt, still with the N25 unit witness for the source at t.
The syntactic `−1−0` and `(t+0+2)/(t−1)` forms are reconciled only by
sub_zero/add_zero; no parameter or variable order is changed.

Both N23 parity adapters retain the exact scalar multipliers and powers
of S3. They require only ideal membership, so no extra nonzero-scalar
premise is needed here. They recover the surviving raw two-coordinate
slice only under their proved strict coordinate box, supplied by
j+2<=k. The target normal form remains present through specialization;
no outer normal form is silently removed. No source-wide degree bound
is introduced.

## Upper bound and scope

Use reduced_inputs_lfd_bound with m=j+2 and the singleton consisting of
the actual normalized source generator. Its reduced-space membership
is exactly normalForm_reduced. The upper theorem therefore proves
HasLFDBound(inputs,(j+2)*k+1) over every field with 2!=0; it does not
need grid nonvanishing, a unit ideal, the analytic depth threshold, or
any all-coordinate raw-degree estimate. The main existence theorem
instantiates it at the selected prime and target.

The final result is for every summand count m>=2 with j=m−2, and for
admissible depths over arbitrarily large chosen primes and chosen E0
targets. It is not a statement that a fixed finite prime admits all
depths, nor a correctness theorem for the native interpolation/DFT
producer. The source family here is the canonical Lean recursion and
its literal normalized chain presentation. No exact numerical LFD or
lower bound for other presentations follows without its own proved
transport.

## Qualification discipline

Pinned Lean 4.19.0 (6caaee842e94) and Mathlib
c44e0c8ee63ca166450922a373c7409c5d26b00b. Preserve failed exact source/log
attempts. Require exit zero, exact selected audit names with only
propext/Classical.choice/Quot.sound, no diagnostics, and exact final
source/direct-import/manifest/log binding. No source placeholder, new
axiom, native evaluation, dependency change, resource-limit override,
parallel compiler, paid compute, or scientific control rerun is part of
this assembly. Root will independently review the final qualified
source and all theorem scopes before publication.
