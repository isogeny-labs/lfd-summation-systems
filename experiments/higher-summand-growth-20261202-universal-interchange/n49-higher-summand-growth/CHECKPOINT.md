# N49 qualified checkpoint: actual higher-summand last-fall-degree growth

## Closed existence endpoint

For every natural stage j, depth k, positive requested lower bound D and
prime threshold L satisfying

```text
j+2 <= k,    1 <= D,    14*D+10 <= k,
```

`ICFallDegrees.HigherSummandGrowth.exists_prime_growth` proves the
existence of a prime p and an actual E0 point (t,Y) over ZMod p with

```text
L < p,
2*2^k < p,
2^k divides p-1,
p % 3 = 2,
(2*2^k)^(j+2)+5 < p,
Y^2 = t^3-1,    Y != 0,    t != 0,    t != 1,    t != -2.
```

The exact input set is

```text
F = HigherSummandRaw.inputs j k hk 0 (-1) t
  = chainInputs (ZMod p) (j+2) k
      union {normalForm(chainInputs, rawEmbed(raw j 0 (-1) t))}.
```

The theorem proves all three conclusions for this same F:

```text
1 belongs to Ideal.span F,
not HasLFDBound F D,
HasLFDBound F ((j+2)*k+1).
```

The final theorem assumes no unit ideal, FEI, grid nonvanishing, source
polynomial identity, abstract curve model, analytic height estimate, or
existence of a finite last-fall-degree. It constructs the actual prime,
point and unit witnesses and composes the proved actual interfaces.

The stage j has m=j+2 summand variables in their original order; its raw
source is the canonical recursive S_(m+1)=S_(j+3) with the final target t
pinned last. No polynomial is substituted for that raw source and no
different normalized presentation is used in either bound.

## Actual least-degree window

`ICFallDegrees.HigherSummandGrowth.exists_prime_lfd_window` takes only

```text
j k L : Nat,    max 24 (j+2) <= k
```

and retains every prime, target and actual-unit conclusion above. It
also returns a natural d satisfying

```text
IsLastFallDegree F d,
(k-10)/14 < d,
d <= (j+2)*k+1.
```

Equivalently, for every m>=2 and k>=max(24,m), there are qualifying
primes above every requested threshold and literal normalized sources
with genuine least last-fall-degree in the interval

```text
floor((k-10)/14)+1 <= d <= m*k+1.
```

The proof specializes the closed core at D=(k-10)/14. Natural arithmetic
discharges D>=1 and 14*D+10<=k from k>=24. The generic helper
`exists_lastFallDegree_of_bounds` uses the established finite upper
bound as the witness supplied to Nat.find. Nat.find_spec and
Nat.find_min give the existing IsLastFallDegree predicate; Nat.find_min'
gives the upper estimate. If the minimum were at most D, the defining
closure rows would promote to the forbidden HasLFDBound F D by
InClosure.mono and max_le_max. This helper needs only a commutative
coefficient ring and no unit premise. Closure itself is unchanged.

## Exact guard and parity composition

The literal E0 discriminant is proved as

```text
(shortCurve (0:K) (-1)).Delta = -(2^4 * 3^3).
```

The N25 strict size bound implies p>5. ZMod's exact natural-cast
divisibility law then proves that 2 and 3 are nonzero, so the displayed
discriminant is nonzero. No new p>432 requirement or assumed
nonsingularity is introduced. The supplied strict inequality
2*2^k<p implies precisely N48's 2*2^k+1<=p.

For even j=2r, N27 supplies the actual prime evaluation kernel for the
standard short-curve coordinates at (t,Y), both coordinate variables
are outside that kernel, and its literal S3 polynomial belongs to the
kernel. N48 actual_fei_linear proves FEI at degree D-1 from the actual
elliptic spread theorem. N23's exact even slice and the N25 unit witness
then exclude HasLFDBound F D.

For odd j=2r+1, N26 supplies the actual transformed E0 point

```text
t'=(t+2)/(t-1),    Y'=-3*Y/(t-1)^2,
Y'^2=t'^3-1,      t'!=0, t'!=1, Y'!=0.
```

Its guards are exactly p>5, Y!=0, t!=1 and t!=-2 from N25. N27 supplies
the kernel data at (t',Y'), and N48 supplies FEI for that actual kernel.
N23's odd adapter applies to the input set at the original t. Only the
evaluation kernel is translated: the final source target and unit
witness remain at the same original t throughout.

The N23 adapters retain their exact scalar factors, powers and outer
normal form. The only no-wrap condition used here is j+2<=k, which
discharges their proved surviving two-coordinate box. No degree bound
for every raw coordinate is assumed or needed in this assembly.

The upper theorem `inputs_lfd_bound` is separate and more general. Over
every field with 2!=0, the actual additional generator is reduced by
normalForm_reduced. Applying ChainQuotient.reduced_inputs_lfd_bound to
that singleton gives ((j+2)*k+1) directly. This upper result needs no
unit, nonsingularity, analytic depth or raw-degree premise.

## Exact local qualification

Source: `formal/ICFallDegrees/HigherSummandGrowth.lean`.
Source SHA256:
`e90cd4246c787127b419f4ba7420a1de7f2ab7843908743a0410d2a2cda0a840`.
Git blob: `4c38d2b36a88ff17a7e123e425b2906cd55d9201`.

The sole executor `/root/interchange_proof` ran in `formal/`:

```text
lake env lean -o .lake/build/lib/lean/ICFallDegrees/HigherSummandGrowth.olean ICFallDegrees/HigherSummandGrowth.lean
```

The final command exited zero in 15.248 seconds, produced the importable
artifact and printed the exact seven selected audit declarations:

1. `e0_discriminant`
2. `e0_good_characteristic`
3. `inputs_lfd_bound`
4. `e0_inputs_lfd_gt`
5. `exists_prime_growth`
6. `exists_lastFallDegree_of_bounds`
7. `exists_prime_lfd_window`

All are in namespace ICFallDegrees.HigherSummandGrowth. Each audit lists
only propext, Classical.choice and Quot.sound. The final log contains no
warnings or errors, and the source has no placeholder, new axiom,
native evaluation or resource-limit override.

Pinned Lean is 4.19.0 at commit 6caaee842e94 and Mathlib is
c44e0c8ee63ca166450922a373c7409c5d26b00b. The unchanged manifest SHA256
is 98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547.
The compile-log SHA256 is
`ca2fc2b1e42b2a88bc246237bba598848a7d2e0e010a4cb296fa168af10554ce`;
the summary SHA256 is
`6778f6bc96215a289f605cca3d30b6fea99cf80c66c7083bf036563d32d7efc9`.
The summary binds all three direct project imports to their exact
qualified source hashes.

## Attempt history and custody

The six-field PROOF_MAP and gate receipt were written before creating
the source. Its five-declaration core passed unchanged on attempt 1 in
16.111 seconds. Before the minimum extension, MINIMUM_WINDOW_GATE was
written; the previous core is byte-identical in the extended source.
The full seven-declaration attempt 2 passed unchanged in 14.606 seconds.
The final importable run used that same source. Both attempted source
snapshots, command receipts and complete logs are preserved; there were
no failed N49 attempts to omit or repair.

The author independently checked the final source and git blob,
ordered audit names and axioms, compiler log, manifest, all direct
imports, the gate-bound predecessor hashes, both attempt receipts, and
presence of the importable artifact. The resulting hashes and checks
are in checkpoint-receipt.json. The author ran no Lean/Lake process and
made no changes to predecessor modules, dependencies or configuration.
Root owns the independent semantic review and publication/hosted replay.

## Scope boundary

This endpoint is the actual E0 prime family at each admissible depth,
with chosen primes above every threshold and chosen target points. It
does not state that a single finite prime admits every depth, that the
same target works at every depth, or that every smooth curve supplies
the same prime/target witnesses. The generic upper bound retains its
broader explicit field scope, but the closed existence theorem does
not enlarge beyond E0.

The proved source is the canonical Lean recursive polynomial and its
literal chain normalization. Native interpolation/DFT producer
correctness and its field-size contract remain separate. No new
scientific computation, native control rerun, paid resource or claim
about a different source presentation is part of this qualification.
