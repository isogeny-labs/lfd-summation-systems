# Universal padded interchange: instance gate and fidelity

Parent: PR #365. Source baseline: `66b8ea87280ea85918d274f0f051b0460dbd2f0e`.
Proof owner: `/root/interchange_proof`; independent review is separate.
Pinned Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

## Exact source statement

For every commutative ring R, natural d, coefficient functions F,L : Nat -> R,
and Q : Nat -> Nat -> R, prove the canonical fixed-size identity

    paddedResultant (2*d) 2 (interchangeLeftInner d F Q).coeff L
      = paddedResultant d 4 F
          (paddedResultant 2 2 (interchangeQz Q) (fun j => C (L j))).coeff.

`Q` is truncated at bidegree (2,2) by the existing coefficient definitions.
No hypotheses on splits, leading coefficients, actual degrees, characteristic,
nontriviality or zero divisors are present in this final statement. The two
inner and outer determinant dimensions remain prescribed under every map.
This is the universal descent left open by the written source in
`experiments/higher-summand-growth-20261201/interchange-qualification/CHECKPOINT.md`,
section 7, and the already checked `interchange_canonical_split` in N10.
It does not by itself identify the native left recursion with the right
recursion or prove the full higher-summand growth theorem.

## Six-field instance gate

1. **Structure above:** `CommRing`, `RingHom`, `Polynomial`, `MvPolynomial`,
   `Field`, `IsAlgClosed`, and `IsFractionRing`. Fixed-size resultants use the
   existing `HigherSummandPaddedProbe` determinant API; no replacement syntax
   or alternative resultant convention is introduced.
2. **Theorems used as stated:** N10 `interchange_canonical_split`; N8
   `map_paddedResultant`; Mathlib `Polynomial.eq_prod_roots_of_splits_id`,
   `Polynomial.splits_iff_card_roots`, `IsAlgClosed.splits`,
   `IsFractionRing.injective`, `RingHom.injective`, `MvPolynomial.eval₂Hom`,
   and the standard finite-product reindexing laws. Exact signatures are
   inspected at the pinned source and checked in the assembly build.
3. **Object as instance:** the universal coefficient ring
   `MvPolynomial (Nat ⊕ (Nat ⊕ (Nat × Nat))) Int`, with its existing ring/domain
   instances; three tagged independent-variable families for F,L,Q; its
   injective map into `AlgebraicClosure (FractionRing U)`; and the ordinary
   `eval₂Hom` specializing every variable to the requested coefficient.
4. **Assembly probe:** checked in the new module after the missing map laws
   are supplied: apply canonical split interchange in the algebraically
   closed field, reflect its equality through the injective coefficient map,
   then map that universal equality to arbitrary R. The final assembly now
   compiles at the pinned runtime; `compile.log` and `summary.json` retain
   the source-bound receipt and all 13 allowed axiom lists.
5. **Missing components only:** naturality of padded polynomials and the
   exact canonical nested expressions; an indexed Newton-prefix adapter for
   Mathlib's root-multiset factorization; exact prescribed degree from a
   nonzero top coefficient; universal-variable nonzero/injective-map binding;
   final coefficient specialization. No determinant, root-product, row-swap,
   or split-interchange proof is repeated.
6. **Inheritance:** see the operation table below. All new generic laws are
   reusable upstream candidates for the owner of the padded-resultant API;
   they are stated at Mathlib-style ring generality in its existing module
   namespace, with study specialization only at the endpoint.

## Dependency order and proof chain

1. Polynomial coefficient mapping is inherited from `Polynomial.map`.
   Apply it to the one finite-sum definition `paddedPolynomial`.
2. Map each inner resultant with the already proved `map_paddedResultant`
   over polynomial rings. Map its coefficient function via `coeff_map`.
3. Map each outer resultant by the same existing determinant law. State the
   canonical RHS with Qz first and C(L) second, matching the actual source.
4. Express a split field polynomial as its leading scalar times its root
   multiset product using Mathlib. Reindex that product by `Fin d`, then
   express it as the existing `newtonPrefix` using its defining recurrence.
5. In the universal coefficient domain, the top coefficients are nonzero
   variables. Their images remain nonzero under the fraction-field/closure
   injection. The existing upper bounds plus nonzero top coefficients give
   exact degrees d and 2.
6. Apply the checked split interchange in that algebraically closed field.
   Naturality rewrites it to the image of the universal equality; injectivity
   reflects the equality to U. No arbitrary target ring is embedded in a field.
7. Apply the universal coefficient assignment into arbitrary R. Naturality
   gives the exact canonical identity; all generic nonzero assumptions stay
   internal to U and impose no restriction on R.

The field-embedding step is implemented as the reusable intermediate theorem
`interchange_canonical_of_top_ne_zero` for an arbitrary integral domain with
nonzero prescribed top coefficients. The final `interchange_canonical` applies
that theorem only to U and then specializes. This separates the domain
instance obligation from the final arbitrary-ring statement without carrying
its assumptions into the endpoint.

## Operation inheritance and planned declarations

| Operation | Inherited law or binding | Kind / owner |
| --- | --- | --- |
| Finite coefficient polynomial | `Polynomial.map_sum`, map C/X/powers | generic map adapter |
| Padded determinant base change | existing `map_paddedResultant` | reused law |
| Nested coefficient transport | `Polynomial.coeff_map` | generic canonical-side adapter |
| Root factorization | `Polynomial.eq_prod_roots_of_splits_id` | reused law |
| Root multiplicity and number | `Polynomial.splits_iff_card_roots` | reused law |
| Finite indexing of root multiset | `Finset.equivFinOfCardEq`, product reindexing | generic index adapter |
| Newton-prefix product | recurrence plus `Finset.prod_range_succ` | existing-object adapter |
| Exact degree | existing degree upper bound and nonzero top coefficient | generic coefficient adapter |
| Universal field injection | `IsFractionRing.injective`, field hom injectivity | instance obligation |
| Universal coefficient specialization | `MvPolynomial.eval₂Hom`, eval₂_X | instance obligation |
| Final arbitrary-ring interchange | split theorem, naturality and injectivity | endpoint |

Opening `paddedPolynomial` is confined to its single generic map adapter:
no existing lemma maps this repository-defined finite-sum object. Opening
`newtonPrefix` is confined to its generic finite-product adapter. The nested
expressions are opened only in their named map lemmas, because their
constituent ring-hom laws are the precise missing interface. None of those
openings substitutes an alternative model.

## Statement fidelity and edge cases

| Source claim | Lean endpoint / obligation | Fidelity requirement | Status |
| --- | --- | --- | --- |
| Canonical generic interchange | `interchange_canonical` | arbitrary CommRing, all d/F/L/Q, no split assumptions | kernel checked |
| Coefficient base change | map laws for exact existing definitions | frozen dimensions; no actual-degree stripping | kernel checked |
| Generic splitting step | indexed factorization in algebraic closure | roots counted with multiplicity, including d=0 | kernel checked |
| Universal descent | U injection then specialization | never embed a ring with zero divisors in a field | kernel checked |
| Source recursion grouping | separate future adapter | not implied merely by this identity | open |
| Full growth and prime-field target existence | separate future obligations | no scientific promotion | open |

Sanity obligations: d=0 gives F(0)^4; target leading coefficients may vanish;
constant-constant degree-(2,2) padding is not actual-degree zero; the zero ring
is included; repeated roots remain counted; characteristic two and rings
with nilpotents are allowed. The existing odd-block sign negative regression
is retained. No equality is inferred merely from finitely many evaluations.
No new limits, project axioms, placeholders or native_decide may remain in
published sources. Every reported declaration receives a printed axiom list.
