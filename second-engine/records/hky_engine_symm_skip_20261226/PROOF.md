# The lead-cover criterion in the `S_m` isotypic engine

Date 2026-12-26. Engine `second-engine/engine/src/cryptanalysis/hky_fp_tower_symm.rs`,
options `SymmOptions::skip` (`--skip on`; default **off**), `skip_order` (κ),
`skip_witness`, `skip_fault` (negative controls 6, 7, 8).

This file adapts `records/hky_engine_skip_20261118/PROOF.md` ("the original")
from the involution engine `hky_fp_tower_fast2.rs` to the isotypic engine. It
is a proof, not a measurement; the numbers are in `README.md` next to it.
The adaptation was proposed as a sketch in
`records/hky_engine_sym4_20261220/README.md` §7.2, which is recorded there as
`[pcc:unverified]` — a code audit with no implementation behind it. What
follows is the check of that sketch against the code and against the original
proof, with the places where it needed more than the sketch says marked.

Nothing here is a new mathematical idea: the criterion, the order κ and the
cover certificates (W) are the original's. What changes is the index set of
the covers and the group the symmetry argument runs over.

## 1. What the isotypic engine maintains

Notation of the module header and of `records/hky_engine_sym3_20261219/SYMMETRY.md`.
`M_{≤c}` is spanned by the square-free monomials of degree ≤ c in the `m·t`
tower variables; `G = S_m` permutes the `m` blocks by degree-preserving
`F_p`-algebra automorphisms, so `T_{g v} = g T_v g^{-1}`, and the generator is
`G`-invariant, so the closure `V = V_{F,c}` is an `F_p[G]`-submodule.

The engine stores one echelon `W_λ` per irrep λ, in the multiplicity
coordinates of `U_λ = e_{T1(λ),T1(λ)} M_{≤c}`, and the `M`-space it stands for is

> `Ŵ = ⊕_λ ⊕_T e_{T,T1(λ)} W_λ`,  `Û = Ŵ ∩ M_{<c}`.

`Ŵ` is an `F_p[G]`-submodule (`g e_{T,T1} = Σ_{T'} c_{T'} e_{T',T1}`), so
`g Ŵ = Ŵ` for every `g ∈ S_m` and `e Ŵ ⊆ Ŵ` for every `e ∈ F_p[S_m]`; and
`e_{T1(λ),T'} Ŵ ⊆ W_λ`. This is strictly stronger than the original's
`σ W = W` and `π_ε W ⊆ W`, which is why §2 of the sketch goes through.

Only the `t` variables of block 0 have their products formed
(`for v in 0..sp.t`), by fact (A) of `SYMMETRY.md`: they are the original's
*representatives*, and κ is an injective order on them
(`skip_order` 0 increasing in the variable index, else decreasing).

## 2. The criterion, as implemented

**Cover.** For an irrep λ and a block column ℓ of λ of degree `d` with
`1 ≤ d ≤ c − 1`, "ℓ is covered with κ₀ in λ" means the engine can exhibit

> `u = Σ_i μ_i · e_{T1(λ),T'_i} T_{a_i} x_i`, `x_i ∈ Û` of degree `d − 1`,
> `κ(a_i) ≤ κ₀`, `lead(u) = ℓ`.  (W)

`cover[λ][ℓ]` holds the least κ₀ seen (`u16`, `NO_COVER = u16::MAX`, one entry
per block column). Two sources, both one-term instances of (W), both recorded
from the **raw** projection before it is reduced (reduction mixes in rows of
`W` that (W) does not describe), and both only when the projection's leading
column has degree exactly `deg(source row) + 1` and `deg(source row) + 2 ≤ c`:

1. *Formed products.* Serving an item `(s, a)` lifts `s` to its `d_λ` copies
   `e_{T,T1} s` and projects `T_a e_{T,T1} s` with `e_{T1(λ'),T'}` for every
   target `(λ', T')`. Each such projection is a (W) vector with `x = e_{T,T1} s`.
2. *Witnesses at insertion* (`skip_witness = 1`). When a row `s` of degree
   `d − 1 ≤ c − 2` is inserted, the same products are formed **for every**
   block-0 variable `a` from `top_{d−1}(s)` alone, and their leading columns
   recorded with `κ(a)`. Sound by the same one-term (W), and legitimate with
   `top_{d−1}(s)` in place of `s` because `T_a` raises degree by at most one
   and the `e`'s preserve it, so `top_d(e_{T1,T'} T_a e_{T,T1} s)` depends only
   on `top_{d−1}(s)`; and the block columns of each λ are ordered
   degree-descending, so a vector's lead is the lead of its top-degree part.
   The pass never reduces and never inserts.

**Skip.** When a row `r` of block λ with leading column ℓ and degree `< c` is
served, the item `(r, b)` is dropped — for **all `d_λ` copies at once**, the
decision being taken before the lift — iff ℓ is covered in λ with some
κ₀ < κ(b). Generators are not items; rows of degree `c` have no items.
Faults 6 (κ₀ = κ(b) also skips), 7 (covers from leads of any degree) and 8
(skip whenever covered) are negative controls outside the rule.

## 3. Theorem and proof

**Theorem.** With the skip on, if the run ends with an empty queue and 1 is
not a pivot, `Ŵ = V`; if 1 becomes a pivot, `V = M_{≤c}`. Either way the
profile `dims`, the per-block ranks and `contains_one` are those of the run
without the skip.

*Proof.* Steps (C), (G), (i) and the dimension count are the original's,
re-indexed; the two substitutions are in (E′) and in case 3.

**(i) `Ŵ ⊆ V`.** Unchanged: every inserted multiplicity row is a projection
`e_{T1,T'} y` of some `y ∈ V` (`V` is an `F_p[S_m]`-submodule closed under the
`T_v` below degree `c`), and the lift of a row of `W_λ` is again in `V`.
Skipping only removes insertions.

**(E′) The graded basis.** The block columns of each λ are generated orbit by
orbit in the order of `monos`, which `Space::build` sorts degree-descending;
an orbit is homogeneous, so `col_deg[λ]` is non-increasing along the columns of
λ. Hence a row's lead (its smallest column) carries its top degree — which is
what `insert_row` stores as the row's `deg` — and a row of degree ≤ d is
supported on columns of degree ≤ d. The rows of λ of degree ≤ d are therefore
a basis of `W_{λ,≤d} = W_λ ∩ M_{≤d}`, and

> `Û_{≤d} = ⊕_λ ⊕_T e_{T,T1} W_{λ,≤d}`,  `dim Û_{≤d} = Σ_λ d_λ · #{rows of λ of degree ≤ d}`,

which is the identity the engine already reports as `dims` (and which
`matches_fast2_small` checks against the definitional engine). This is the
sketch's substitution 1; the degree-descending column order is the part of it
that had to be checked in the code, and it holds.

**(ii) `V ⊆ Ŵ` when the queue empties.** `Ŵ` contains the generators, so by
minimality it suffices that `T_v Û ⊆ Ŵ` for every variable `v`. By fact (A)
and `g Ŵ = Ŵ`, `g Û = Û`, it suffices for the `t` block-0 variables:
`T_{g b} x = g T_b (g^{-1} x)`. This replaces the original's final step
`T_{σb} U = σ T_b σ U ⊆ σ W = W` and is the sketch's substitution 2(a).

Induct on κ. *Hypothesis* `H(κ₁)`: `T_a Û ⊆ Ŵ` for every block-0 `a` with
`κ(a) < κ₁`. Fix `b` with `κ(b) = κ₁`, let `K = { x ∈ Û : T_b x ∈ Ŵ }`, and
show `Û_{≤d} ⊆ K` by induction on `d = −1, 0, …, c − 1`.

Assume `Û_{≤d−1} ⊆ K`. Fix λ. For every final row `r` of λ of degree ≤ d we
name `u_r ∈ W_{λ,≤d}` with `lead(u_r) = lead(r)` and `T_b e_{T,T1} u_r ∈ Ŵ`
for **every** tableau `T` of shape λ:

1. **`deg r < d`.** `u_r = r`: each `e_{T,T1} r ∈ Û_{≤d−1} ⊆ K`.
2. **`deg r = d`, the item `(r, b)` was formed.** The engine formed
   `T_b e_{T,T1} r` for every `T` and inserted all projections
   `e_{T1(λ'),T'} T_b e_{T,T1} r` over the targets of `htype(T)`. By the
   engine's own soundness argument (`SYMMETRY.md`, the identity
   `y = Σ_{htype(T') = htype(T)} e_{T',T1}(e_{T1,T'} y)` for `y` in the
   `H`-isotypic component `htype(T)`, which `T_b e_{T,T1} r` is by fact (B)),
   `T_b e_{T,T1} r ∈ Ŵ`. Take `u_r = r`. (The engine never rewrites a stored
   row — `Ech::insert` only appends, there is no interreduction — so the
   original's "versions" do not arise.)
3. **`deg r = d`, the item `(r, b)` was skipped.** Then `lead(r) = ℓ` is
   covered in λ with some κ₀ < κ(b), i.e. (W) gives
   `u = Σ_i μ_i e_{T1(λ),T'_i} T_{a_i} x_i`, `x_i ∈ Û` of degree `d − 1`,
   `κ(a_i) < κ(b)`, `lead(u) = ℓ`. Then
   - `u ∈ W_{λ,≤d}`: `T_{a_i} x_i ∈ Ŵ` by `H(κ₁)`, `e_{T1(λ),T'} Ŵ ⊆ W_λ`,
     and `deg ≤ d` by (G) and because the `e`'s preserve degree.
   - `T_b e_{T,T1} u ∈ Ŵ`: write `e_{T,T1(λ)} e_{T1(λ),T'_i} = e_{T,T'_i} = Σ_g c_g g`.
     Then, using `T_b g = g T_{g^{-1}b}` and commutativity (C),

     > `T_b e_{T,T'_i} T_{a_i} x_i = Σ_g c_g · g · T_{a_i} · T_{g^{-1}b} x_i`.

     `g x_i ∈ Û_{≤d−1}` (`Û` is a submodule and `g` preserves degree) `⊆ K`
     by the induction on `d`, so `T_b (g x_i) ∈ Ŵ` and
     `T_{g^{-1}b} x_i = g^{-1} T_b(g x_i) ∈ g^{-1} Ŵ = Ŵ`; it has degree ≤ d ≤ c−1
     by (G), so it lies in `Û`; `T_{a_i}` of it is in `Ŵ` by `H(κ₁)`; and
     `g Ŵ = Ŵ`. Take `u_r = u`.

   This is the sketch's substitution 2(b), and it is correct as written there.

The `u_r` have pairwise distinct leads, so they are independent; there are
`#{rows of λ of degree ≤ d}` of them in `W_{λ,≤d}`, which by (E′) is that
space's dimension. So every element of `W_{λ,≤d}`, hence every
`e_{T,T1} W_{λ,≤d}`, lies in `K`; summing over λ and `T`, `Û_{≤d} ⊆ K`. At
`d = c − 1`, `T_b Û ⊆ Ŵ`, so `H(κ₁ + 1)` holds. ∎

The original's remarks carry over unchanged: truncation at degree `c` is used
in exactly the same three places; no assumption is made about how a row arose
(degree falls included); the schedule is free, so minting a cover late only
means fewer skips, never an unsound one; and the strictness `κ₀ < κ(b)` is
what keeps case 3 from being circular (fault 6).

## 4. Steps checked, steps relied on, steps that did not transfer

**Checked against this code and this proof (this work):**

- (E′): `Space::build` sorts `monos` degree-descending, orbits are
  homogeneous, `col_deg[λ]` is non-increasing, `insert_row` stores the lead's
  degree. The audit asserted this; it holds.
- Case 2 needs *all* `d_λ` copies of a formed item. The implementation takes
  the skip decision once per (row, variable), before `row_copies`, so a
  variable is formed for every copy or for none. Deciding per copy would
  break case 2; this is the one place where the "drop before the lift" design
  the audit asks for is also what the proof requires.
- Case 3 with `e = Σ_g c_g g` and `g Ŵ = Ŵ`, `g Û_{≤d−1} = Û_{≤d−1}`.
- Covers are recorded from the raw projection, before reduction, and only
  when the lead's degree is `deg(source) + 1` with `deg(source) + 2 ≤ c`.
- The witness pass may use `top_{d−1}(s)`: `top_d` of the projection depends
  on nothing else, and the lead of a vector is the lead of its top-degree
  part because columns descend in degree.
- κ lives on the `t` block-0 variables, so the variable with `κ = 0` never
  skips and at most `(t−1)/t` of the items can go — as the audit says.

**Relied on unchanged, not re-proved here:** (C) commutativity and (G) the
degree bound of `mul_tower_var` (the original's §1, unit-tested upstream by
`variable_products_commute`); the engine's own soundness without the skip
(`SYMMETRY.md`, fact (A), fact (B), the target identity used in case 2 — the
skip does not touch it); and the Wedderburn/Gelfand–Tsetlin construction of
the idempotents and matrix units.

**Did not transfer:**

- Upstream's labelled semi-echelon witness structure (`skip_witness = 2`,
  original §2.3) is **not implemented**. Only sources 1 and 2 above, which are
  single products, are used. Nothing suggests it would be unsound here; it was
  not written and not measured. `[pcc:unverified]`
- The audit's claim that covers from formed products alone ("source 1 …
  start there") are enough is **false in practice for this engine**: measured,
  they skip 0 of 5,232 items at `m4 k3 D13`, 46 of 33,190 at `m3 k5 D7` and
  76 of 9,522 at `m3 k6 D7`.
  The reason is scheduling, not soundness — this engine serves one row at a
  time, so a cover minted while an item is served arrives after the rows that
  could have used it were served, whereas upstream serves whole batches and
  mints witnesses at insertion. The witness pass of source 2 is what makes the
  criterion bite here. The audit did not anticipate this.
- Neither the audit nor the original proof points out the degree floor the
  criterion has: a cover at a degree-`d` column comes from a row of degree
  `d − 1`, and `d ≤ c − 1`, so only rows of degree `≤ c − 2` can cover
  anything. A cell whose closure lives in the top two degrees — `m3 k6 D7`,
  whose profile is `0 0 0 0 0 3 2375 19958` at `c = 7` — has three such rows
  and the criterion is inert there (82 of 9,522 items, 0.26% of the
  multiply-adds). This is a property of the instance, not of the
  implementation, and it is why the measured saving ranges from 0.26% to
  12.2% over three cells.
- The audit's cost claim ("saves the whole fan-out … the copy factor 2.40
  times the 2–14 echelon reductions per copy") is about the saving of a
  dropped item and is borne out, but it does not count the witness pass that
  is needed to drop anything, which forms the same number of products again
  (on top-degree parts only, and without reducing them). The net is in
  `README.md`.
- Fault 6 is separated from the proved rule only on the smaller unit-test
  cells; at `m4 k3 D13` all three faults still return the right profile, so
  that cell is not a control. Faults are detected by
  `the_skip_keeps_the_space`, not by the reproduction cells.
