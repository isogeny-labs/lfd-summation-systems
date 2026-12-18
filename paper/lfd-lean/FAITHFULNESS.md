# Faithfulness of the Lean definitions to the literature

Supporting material for §5 of [`OUTLINE.md`](OUTLINE.md). Compares
`formal/ICFallDegrees/Closure.lean` and `FirstFall.lean` against the
published definitions of the degree-bounded closure, the last fall degree
and degree falls.

**Date.** 2026-12-18. **Verdict.** Faithful, and more tightly than the
outline predicted: two of the three divergences that §5 of the outline
anticipated are not divergences at all. The real finding is elsewhere — see
§6.

---

## 1. Provenance of the reference text, and a limitation

| Source | Status |
|---|---|
| Caminata & Gorla, *Solving degree, last fall degree, and related invariants*, arXiv:2112.05579v2 (JSC 114 (2023) 322–335) | **read verbatim**, Definitions 1.1, 1.5, 2.5, 2.6, Lemma 2.7, Theorem 2.8, Proposition 2.1 |
| `paper/curve-lfd-bounds.tex` §`sec:lfd`, Definition `def:lfd` | read verbatim |
| Huang, Kosters & Yeo, CRYPTO 2015 (ePrint 2015/573) | **not read** — `eprint.iacr.org` serves a Cloudflare bot challenge to this container (HTTP 403, body `Just a moment...`); this is not a proxy policy denial |
| Huang, Kosters, Yang & Yeo, JSC 87 (2018) 207–226 | **not read** — paywalled |

**Limitation to carry into the paper.** The comparison below is against
Caminata–Gorla's restatement, not against the originating text. Caminata and
Gorla attribute the invariant to Huang–Kosters–Yeo, whereas `def:lfd` cites
Huang–Kosters–Yang–Yeo. Both attributions are defensible — HKY introduce the
notion, HKYY develop the ordinary iterated closure actually used here — but
**the attribution on `def:lfd` should be confirmed against both originals
before submission**, by an author with institutional access or a browser.
Nothing below depends on which of the two is the correct citation.

---

## 2. The three statements, side by side

**Caminata–Gorla, Definition 1.5** (verbatim; formulas as printed). For
`i ∈ ℕ`, `V_{F,i}` is *the smallest k-vector space such that*

- (a) `F ∩ R_{≤i} ⊆ V_{F,i}`;
- (b) if `f ∈ V_{F,i}` and `g ∈ R_{≤ i − deg(f)}`, then `fg ∈ V_{F,i}`.

with `V_{F,∞} = (F)` and `V_{F,−1} = ∅`, and

```
d_F = min { d ∈ ℕ ∪ {∞} | f ∈ V_{F, max{d, deg(f)}}  for all f ∈ (F) }.
```

**`curve-lfd-bounds`, `def:lfd`.** `V_{F,D}` is the least `K`-linear subspace
of `A` containing every input of total degree at most `D` and closed under
`h ↦ gh` whenever `deg g + deg h ≤ D`; "the multiplication rule applies to
newly derived rows"; and

```
lfd(F) = min { d : h ∈ ⟨F⟩ ⟹ h ∈ V_{F, max(d, deg h)} }.
```

**Lean**, `ICFallDegrees/Closure.lean`:

```lean
inductive InClosure (F : Set (MvPolynomial σ K)) (D : ℕ) : MvPolynomial σ K → Prop
  | input {f} (member : f ∈ F) (degree : f.totalDegree ≤ D) : InClosure F D f
  | zero : InClosure F D 0
  | add  {f g} : InClosure F D f → InClosure F D g → InClosure F D (f + g)
  | smul (c : K) {f} : InClosure F D f → InClosure F D (c • f)
  | mul  (a : MvPolynomial σ K) {f} : InClosure F D f →
      a.totalDegree + f.totalDegree ≤ D → InClosure F D (a * f)

def closureSpace (F : Set (MvPolynomial σ K)) (D : ℕ) : Submodule K (MvPolynomial σ K)

def HasLFDBound (F : Set (MvPolynomial σ K)) (d : ℕ) : Prop :=
  ∀ f ∈ Ideal.span F, InClosure F (max d f.totalDegree) f

def IsLastFallDegree (F : Set (MvPolynomial σ K)) (d : ℕ) : Prop :=
  HasLFDBound F d ∧ ∀ e < d, ¬ HasLFDBound F e
```

---

## 3. The closure: a *proved* correspondence, not a prose argument

Caminata–Gorla define `V_{F,i}` by a minimality property. Lean defines it
inductively. These agree, and **both halves of the agreement are already in
the development**:

| Caminata–Gorla clause | Lean |
|---|---|
| is a `k`-vector space | `closureSpace` is a `Submodule K`, from constructors `zero`, `add`, `smul` |
| (a) `F ∩ R_{≤i} ⊆ V_{F,i}` | constructor `input`: `f ∈ F` **and** `f.totalDegree ≤ D` |
| (b) closure under admissible multiplication | constructor `mul` |
| *smallest* such space | `closure_minimal`, whose two hypotheses are literally (a) and (b) |

`closure_minimal` reads

```lean
theorem closure_minimal (F : Set (MvPolynomial σ K)) (D : ℕ)
    (W : Submodule K (MvPolynomial σ K))
    (inputs   : ∀ f ∈ F, f.totalDegree ≤ D → f ∈ W)
    (products : ∀ a f, f ∈ W → a.totalDegree + f.totalDegree ≤ D → a * f ∈ W) :
    closureSpace F D ≤ W
```

so `closureSpace F D` satisfies (a) and (b) by its constructors, and is
contained in every submodule satisfying (a) and (b) by `closure_minimal`.
That is exactly Caminata–Gorla's defining property. **The faithfulness of the
closure is therefore a theorem of the development, not an argument in prose** —
which is the strongest form the paper could hope for, and §5 should be written
around it.

### 3.1 Two clauses worth a remark

**Multipliers apply to derived elements.** Caminata–Gorla (b) hypothesises
`f ∈ V_{F,i}`, not `f ∈ F`; Lean's `mul` takes `InClosure F D f`, likewise. The
header comment in `Closure.lean` ("multiplication applies to newly derived
rows, not merely original inputs") and `def:lfd`'s sentence to the same effect
are therefore **confirmations of faithfulness, not deviations**. The outline's
§5 listed this as a divergence to justify; that was wrong, and the outline has
been corrected. It still merits a numbered remark, because the other reading
gives a strictly smaller space and a different invariant, and a reader
formalizing this afresh could plausibly get it wrong.

**The degree budget is the same inequality, rearranged.** Caminata–Gorla
require `g ∈ R_{≤ i − deg f}`; Lean requires `a.totalDegree + f.totalDegree ≤ D`.
Membership `f ∈ V_{F,i}` entails `deg f ≤ i` — in Lean this is the lemma
`InClosure.degree_le` — and given that, `deg g ≤ i − deg f ⟺ deg g + deg f ≤ i`
over `ℕ`. The two side conditions coincide. The rearrangement also sidesteps
truncated subtraction: were `deg f > i`, Caminata–Gorla's `i − deg f` would
truncate to `0` and admit constant multipliers, while Lean's inequality admits
none. The case is vacuous on both sides, but Lean's form is the one that does
not depend on that observation. Worth one sentence in the paper.

---

## 4. The last fall degree: exact

```
CG     d_F  = min { d | ∀ f ∈ (F),        f ∈ V_{F, max{d, deg f}} }
paper  lfd  = min { d | ∀ h ∈ ⟨F⟩,        h ∈ V_{F, max(d, deg h)} }
Lean   HasLFDBound F d  :=  ∀ f ∈ Ideal.span F, InClosure F (max d f.totalDegree) f
       IsLastFallDegree F d  :=  HasLFDBound F d ∧ ∀ e < d, ¬ HasLFDBound F e
```

`HasLFDBound F d` is precisely the predicate inside Caminata–Gorla's `min`, and
`IsLastFallDegree F d` is precisely "`d` is the least value satisfying it".
Given §3, the correspondence is exact.

**The `max` convention is not a Lean choice.** The outline flagged
`max d f.totalDegree` as "the subtlest point in the paper", to be justified
against a referee. It needs no justification: it is Caminata–Gorla's own
`max{d, deg(f)}`, reproduced symbol for symbol, and `def:lfd`'s too. §5 should
present it as an exact match and spend the saved space on §6 below. (It is
still worth *explaining* — the convention is what stops an ideal element of
large degree from being required to appear in a small closure — but explaining
is cheap and defending is not.)

---

## 5. Degree falls and the first fall degree: exact

Caminata–Gorla Definition 2.5 sets `d_f = min{ d : f ∈ V_{F,d} }`, and
Definition 2.6 says `f` *has a degree fall* when `d_f > deg(f)`. Lean:

```lean
def HasStrictFall (F : Set (MvPolynomial σ K)) (D : ℕ) : Prop :=
  ∃ f, InClosure F D f ∧ f.totalDegree < D ∧ ¬ InClosure F (D-1) f
```

The three conjuncts say `f ∈ V_{F,D}`, `deg f < D`, and `f ∉ V_{F,D-1}`; the
first and third say `d_f = D`, and with the second that is exactly "`f` has a
degree fall, of size `D`". `IsFirstStrictFall F D` then asks for the least such
`D`. Faithful.

`strictFall_le_lfd_bound : HasStrictFall F D → HasLFDBound F d → D ≤ d` is the
`≤` half of Caminata–Gorla Theorem 2.8. See §6.

---

## 6. The finding: the characterization theorems are not formalized

Caminata–Gorla prove four results that *pin the definition down* — they are how
a reader checks that `d_F` is the invariant it is supposed to be. **None is in
the Lean development.** Verified by grep over all 275 modules of
`formal/ICFallDegrees/`:

| Result | Statement | In Lean? |
|---|---|---|
| Prop. 2.1 | `d_F = min{ d \| V_{F,e} = (F)_{≤e} for all e ≥ d }` | **no** |
| Lemma 2.7 | `F` has no degree falls `⟺ d_F = 0` | **no** |
| Thm. 2.8 | `d_F = max{ d_f : f ∈ (F), d_f > deg f }` | **one direction only** (`strictFall_le_lfd_bound`) |
| Thm. 2.9 | `d_F` from a Gröbner basis, for a degree-compatible order | **no** |

This matters in three ways.

**It is the strongest faithfulness evidence available, and it is unclaimed.**
A prose table comparing symbols can only show that two definitions *look*
alike. Deriving Caminata–Gorla's characterizations from the Lean definition
would show that it *behaves* alike — a mis-stated definition would fail them.
Proposition 2.1 and Theorem 2.8 are the two that matter, and both look to be
within reach of the existing API (`closure_minimal`, `InClosure.degree_le`,
`InClosure.sound`, `closure_le_top_span`). **Recommendation: prove them before
drafting §5, and make them a contribution rather than a comparison table.**

**One of them is asserted in the main paper without proof.** `sec:lfd` states
"the definition says exactly that `lfd(F)` is the least `d` with
`V_{F,D} = ⟨F⟩ ∩ M_{≤D}` for every `D ≥ d`". That is Proposition 2.1. It is
true and it is in the literature, but as written it reads as the paper's own
observation and nothing in `formal/` establishes it. Either cite
Caminata–Gorla Prop. 2.1 at that sentence or formalize it.

**`IsLastFallDegree` is otherwise only ever used, never characterized.** It
appears in roughly twenty instance theorems (`BooleanSharp.exact_lfd`,
`PrimeM2Sharp`, `RawPresentation`, the growth families, …). Every one asserts a
value; none connects the definition to an independent description of the same
quantity.

---

## 7. Genuine divergences, all generalizations

| # | Caminata–Gorla | Lean | Assessment |
|---|---|---|---|
| D1 | coefficients in a field `k`; `V_{F,i}` a vector space | `[CommRing K]`; `closureSpace` a `Submodule K` | Generalization. Sound: nothing in (a), (b) or the `max` convention needs inverses. The Gröbner layer (`FiniteQuotient`, `QuotientLowerBound`) re-imposes `[Field K]`. State the split explicitly. |
| D2 | `R = k[x_1,…,x_n]`, finitely many variables | `MvPolynomial σ K`, arbitrary `σ` | Generalization. Harmless: `totalDegree` is well defined because each polynomial has finite support. |
| D3 | `d_F ∈ ℕ ∪ {∞}`; `V_{F,∞} = (F)`, `V_{F,−1} = ∅` | `D d : ℕ`; no `∞`, no `−1` | **Representational difference, must be stated.** `IsLastFallDegree` can only express a finite value; an unbounded last fall degree is `∀ d, ¬ HasLFDBound F d`. The bridge is `HigherSummandGrowth.exists_lastFallDegree_of_bounds`: from `¬HasLFDBound F D` and `HasLFDBound F U` it produces a genuine least `d` with `D < d ≤ U`, via `Nat.find`. Cite it here — it is the well-definedness lemma a referee will look for. (`V_{F,−1} = ∅` is in any case anomalous as printed: the empty set is not a vector space.) |
| D4 | `F` a polynomial *system*, taken finite | `F : Set _`, finiteness not required | Generalization; the certificate layer uses `List`. Note that `Ideal.span` of an infinite set is unproblematic. |
| D5 | — | constructors `zero` and `smul` | **Redundant, pending check.** `(C c).totalDegree = 0` and `c • f = C c * f`, so `smul c` should follow from `mul (C c)` together with `degree_le`; `zero` from `smul 0`. Adding derivable constructors cannot change the set defined, so faithfulness is unaffected, and they make `closureSpace`'s `Submodule` instance immediate. **This is an argument, not a machine check** — confirm it in Lean before putting it in print, or omit it. |

---

## 8. Two further faithfulness assets already in the development

**Non-invariance.** `PrimeCounterexample.lfd_is_not_ideal_invariant`, with
`normalized_lfd_three`, `raw_lfd_four` and `presentations_same_ideal`: one
ideal, two presentations, last fall degrees 3 and 4. A definition that proves
its own non-invariance is hard to have mis-stated in the direction that
matters, since the usual error — collapsing to a property of the ideal — is
exactly what this refutes. `def:lfd`'s Example `ex:lfd` is the informal twin
(`F = {x², xy−1}` has `lfd 3`; `F ∪ {x}` has `lfd 2`).

**Invariance where it should hold.** `PresentationTransport` proves
`IsLastFallDegree (e '' F) d ↔ IsLastFallDegree F d` for an affine change of
variables, and a same-budget transport variant. Stability under the symmetries
the invariant ought to respect is the complement of §8's first paragraph, and
the pair reads well together.

---

## 9. What to do

1. **Formalize Caminata–Gorla Prop. 2.1 and Thm. 2.8.** Highest value in this
   document. Converts §5 from a comparison table into a theorem, and closes the
   unproved assertion in `sec:lfd`.
2. **Confirm the `def:lfd` attribution** (HKY15 vs HKYY) against both originals.
   Needs a browser or institutional access; `eprint.iacr.org` is unreachable
   from this container.
3. **Check D5 in Lean** or drop the claim.
4. **Rewrite outline §5** around §3 of this document — done, see
   `OUTLINE.md`.
5. Cite Caminata–Gorla Prop. 2.1 at the `sec:lfd` sentence that currently
   asserts it, if it is not formalized in time.

---

## 10. Addendum, 2026-12-18: §6 and §9 item 1 are done

`formal/ICFallDegrees/FallCharacterization.lean` formalizes the
characterizations this document found missing. Seven declarations, all
building under the pinned Lean 4.19.0 and Mathlib `c44e0c8e`, each printing
only `propext`, `Classical.choice`, `Quot.sound`; no `sorry`, no project
axiom, no `native_decide`.

| Declaration | Literature |
|---|---|
| `exists_closure_of_mem_span` | (supporting) every ideal element is derivable within some finite budget |
| `Saturates`, `saturates_iff` | `V_{F,e} = ⟨F⟩ ∩ M_{≤e}`, the reverse inclusion being `sound` + `degree_le` |
| `hasLFDBound_iff_forall_saturates` | **Caminata–Gorla Prop. 2.1** |
| `exists_strictFall_of_not_hasLFDBound` | the converse missing from `strictFall_le_lfd_bound` |
| `hasLFDBound_zero_iff_no_strictFall`, `isLastFallDegree_zero_iff` | **Caminata–Gorla Lemma 2.7** |
| `isLastFallDegree_iff_greatest_strictFall` | **Caminata–Gorla Thm. 2.8** |

And in `formal/ICFallDegrees/GroebnerFall.lean`, five more:

| Declaration | Literature |
|---|---|
| `closure_self_of_groebner` | for a Gröbner basis the reduced remainder of an ideal element vanishes, so it is derivable within its own degree |
| `hasLFDBound_self_of_groebner` | a Gröbner basis has last fall degree `0` as its own input list |
| `hasLFDBound_iff_groebner_falls` | **Caminata–Gorla Thm. 2.9** |
| `hasLFDBound_zero_of_groebner_no_falls` | Thm. 2.9, final clause |
| `isLastFallDegree_iff_groebner_falls` | Thm. 2.9, least-degree form |

Theorem 2.9 is stated **without a maximum**, so no finiteness of the basis is
needed: `HasLFDBound F δ` holds exactly when every `g ∈ G` satisfies
`InClosure F (max δ g.totalDegree) g`. Taking the least such `δ` recovers the
printed formula `d_F = max {d_{g_i} : deg g_i < d_{g_i}}`. The reduction is
the whole content — the invariant is determined by the basis, not by the
ideal — and the proof is Caminata–Gorla's, with `InClosure.transport` playing
the role of their `h_i g_i ∈ V_{F,u_i}` step and `exists_reduced_remainder`
supplying the degree-controlled division. `GroebnerFall.lean` inherits
`FiniteQuotient`'s setting (a field, `Fin r` variables, graded-lex), which is
divergence D1 in action.

Not done: the literal `Finset.max` form, which would need finiteness of `G`
and adds nothing mathematically.

The definition therefore does not merely resemble the published invariant; it
satisfies the published characterizations of it. §5 of the outline can be
written as mathematics rather than as a comparison table.

**Deliberately not done: the module is not in the root import or in
`Audit.lean`.** Adding it to `ICFallDegrees.lean` changes that file's hash,
which `experiments/ic-lean/verification.json` pins, and
`check_publication_artifacts.py` then fails
`ic-lean:source_sha256:formal/ICFallDegrees.lean` (observed). Re-stamping the
receipt needs a full build and audit of the development, and the 689-count in
the paper and `paper/README.md` would have to move with it. New and
unreviewed work should not enter the audited surface of a manuscript under
submission on the strength of a local build. CI's all-module step
(`scripts/lean_check_all.py`) builds every module under
`formal/ICFallDegrees/` whether or not the root imports it, so the module is
covered there regardless. Promote it, and re-stamp, when the paper is ready to
move.

**Build provenance.** No Lean toolchain was present. Lean 4.19.0 was taken
from `releases.lean-lang.org`; `lake exe cache get` is unavailable here
because `leantar` is fetched from GitHub releases, which this container's
egress proxy refuses, and `leangz` is not on crates.io. The 1,150-module
dependency slice was therefore built from source, about 15 minutes on 4 cores.
Only `ICFallDegrees.Closure`, `ICFallDegrees.FirstFall` and the new module
were built; **the rest of the development was not rebuilt here**, and the
hosted CI run remains the authority for it.

**Not claimed.** That these are the sharpest statements available; that they
exhaust Caminata–Gorla's characterizations (their Thm. 2.9, on reading the
invariant off a Gröbner basis, is still open); or that the proofs have been
reviewed by anyone.
