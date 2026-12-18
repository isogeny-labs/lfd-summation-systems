import ICFallDegrees.FallCharacterization
import ICFallDegrees.FiniteQuotient

/-!
# Reading the last fall degree off a Gröbner basis

Caminata and Gorla, *Solving degree, last fall degree, and related
invariants*, J. Symbolic Comput. 114 (2023) 322-335, Theorem 2.9: for a
Gröbner basis `{g_1,…,g_s}` of the ideal with respect to a degree-compatible
term order,
`d_F = max {d_{g_i} : deg (g_i) < d_{g_i}}`,
and in particular `d_F = 0` when every `g_i` is derivable within its own
degree. The content is that the whole ideal need not be examined: the
invariant is determined by the basis.

`hasLFDBound_iff_groebner_falls` is that reduction, stated without a maximum
so that no finiteness of the basis is required: the bound holds at `δ`
exactly when each basis element is derivable from `F` within
`max δ (deg g)`. Taking the least such `δ` recovers the displayed formula,
and `hasLFDBound_zero_of_groebner_no_falls` is the final clause.

Unlike `FallCharacterization`, this file inherits the ambient setting of
`FiniteQuotient`: a field, finitely many variables and the graded-lex order,
which is where Mathlib's division with a degree-compatible order lives.
-/

namespace ICFallDegrees.FiniteQuotient

open MvPolynomial

variable {r : ℕ} {K : Type*} [Field K]

/-- For a Gröbner basis the reduced remainder of an ideal element vanishes,
so the element is derivable from the basis within its own degree. -/
theorem closure_self_of_groebner {G : Set (P r K)} (groebner : IsGroebner G)
    {p : P r K} (hp : p ∈ Ideal.span G) : InClosure G p.totalDegree p := by
  obtain ⟨z, hz, hr⟩ := exists_reduced_remainder G groebner.1 p
  have hzspan : z ∈ Ideal.span G := by
    have hsub : p - (p - z) = z := by ring
    exact hsub ▸ (Ideal.span G).sub_mem hp hr.sound
  have hzero : z = 0 :=
    reduced_unique G groebner hz (reducedSpace G).zero_mem (by simpa using hzspan)
  simpa [hzero] using hr

/-- A Gröbner basis has no degree falls of its own: it is its own witness at
every degree. -/
theorem hasLFDBound_self_of_groebner {G : Set (P r K)} (groebner : IsGroebner G) :
    HasLFDBound G 0 := by
  intro p hp
  simpa using closure_self_of_groebner groebner hp

/-- Caminata-Gorla, Theorem 2.9. The bound at `δ` need only be checked on a
Gröbner basis of the ideal, not on the whole ideal. -/
theorem hasLFDBound_iff_groebner_falls {F G : Set (P r K)}
    (groebner : IsGroebner G) (hspan : Ideal.span G = Ideal.span F) {δ : ℕ} :
    HasLFDBound F δ ↔ ∀ g ∈ G, InClosure F (max δ g.totalDegree) g := by
  constructor
  · intro h g hg
    have hgF : g ∈ Ideal.span G := Ideal.subset_span hg
    rw [hspan] at hgF
    exact h g hgF
  · intro hδ f hf
    have hfG : f ∈ Ideal.span G := by rw [hspan]; exact hf
    refine InClosure.transport (le_max_right δ f.totalDegree) ?_
      (closure_self_of_groebner groebner hfG)
    intro g hg hgdeg
    exact (hδ g hg).mono (max_le_max le_rfl hgdeg)

/-- Caminata-Gorla, Theorem 2.9, final clause: if every basis element is
derivable within its own degree then the last fall degree is zero. -/
theorem hasLFDBound_zero_of_groebner_no_falls {F G : Set (P r K)}
    (groebner : IsGroebner G) (hspan : Ideal.span G = Ideal.span F)
    (hno : ∀ g ∈ G, InClosure F g.totalDegree g) : HasLFDBound F 0 :=
  (hasLFDBound_iff_groebner_falls groebner hspan).mpr
    (fun g hg => by simpa using hno g hg)

/-- The least last fall degree is determined by the Gröbner basis alone. -/
theorem isLastFallDegree_iff_groebner_falls {F G : Set (P r K)}
    (groebner : IsGroebner G) (hspan : Ideal.span G = Ideal.span F) {d : ℕ} :
    IsLastFallDegree F d ↔
      (∀ g ∈ G, InClosure F (max d g.totalDegree) g) ∧
      ∀ e < d, ¬ ∀ g ∈ G, InClosure F (max e g.totalDegree) g := by
  simp only [IsLastFallDegree, hasLFDBound_iff_groebner_falls groebner hspan]

end ICFallDegrees.FiniteQuotient

#print axioms ICFallDegrees.FiniteQuotient.closure_self_of_groebner
#print axioms ICFallDegrees.FiniteQuotient.hasLFDBound_self_of_groebner
#print axioms ICFallDegrees.FiniteQuotient.hasLFDBound_iff_groebner_falls
#print axioms ICFallDegrees.FiniteQuotient.hasLFDBound_zero_of_groebner_no_falls
#print axioms ICFallDegrees.FiniteQuotient.isLastFallDegree_iff_groebner_falls
