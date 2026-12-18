import ICFallDegrees.Closure
import ICFallDegrees.FirstFall

/-!
# Characterizations of the last fall degree

The definitions in `Closure.lean` and `FirstFall.lean` are checked here against
the standard characterizations of the last fall degree, following Caminata and
Gorla, *Solving degree, last fall degree, and related invariants*,
J. Symbolic Comput. 114 (2023) 322-335:

* `hasLFDBound_iff_forall_saturates` and `saturates_iff` give their
  Proposition 2.1: the bound holds at `d` exactly when the degree-`e` closure
  is the degree-`e` part of the ideal for every `e >= d`.
* `hasLFDBound_zero_iff_no_strictFall` and `isLastFallDegree_zero_iff` give
  their Lemma 2.7: the last fall degree is `0` exactly when there is no
  degree fall.
* `isLastFallDegree_iff_greatest_strictFall` gives their Theorem 2.8: a
  positive last fall degree is the largest degree fall. Previously only the
  inequality `strictFall_le_lfd_bound` was available.

These are statements *about* the definitions rather than about any particular
system, so they are the evidence that `HasLFDBound` is the published
invariant and not merely a similar-looking one.
-/

namespace ICFallDegrees

open MvPolynomial

variable {σ K : Type*} [CommRing K]

/-- Every element of the generated ideal is derivable within some finite
budget. Needed because the budget is a natural number: the ambient `V_{F,∞}`
of the literature has no counterpart here. -/
theorem exists_closure_of_mem_span {F : Set (MvPolynomial σ K)} {f}
    (hf : f ∈ Ideal.span F) : ∃ E, InClosure F E f := by
  induction hf using Submodule.span_induction with
  | mem x hx => exact ⟨x.totalDegree, .input hx le_rfl⟩
  | zero => exact ⟨0, .zero⟩
  | add x y _ _ ihx ihy =>
      obtain ⟨Ex, hx⟩ := ihx
      obtain ⟨Ey, hy⟩ := ihy
      exact ⟨max Ex Ey, (hx.mono (le_max_left _ _)).add (hy.mono (le_max_right _ _))⟩
  | smul a x _ ih =>
      obtain ⟨E, hx⟩ := ih
      have hle : x.totalDegree ≤ E := hx.degree_le
      have hmul : InClosure F (a.totalDegree + E) (a * x) :=
        InClosure.mul a (hx.mono (Nat.le_add_left _ _)) (by omega)
      exact ⟨a.totalDegree + E, by simpa [smul_eq_mul] using hmul⟩

/-- The degree-`e` closure captures every ideal element of degree at most `e`.
With `InClosure.sound` and `InClosure.degree_le` this is the equality
`V_{F,e} = ⟨F⟩ ∩ M_{≤e}`; see `saturates_iff`. -/
def Saturates (F : Set (MvPolynomial σ K)) (e : ℕ) : Prop :=
  ∀ f ∈ Ideal.span F, f.totalDegree ≤ e → InClosure F e f

/-- `Saturates` is the stated equality of the closure with the bounded part of
the ideal; the reverse inclusion always holds. -/
theorem saturates_iff {F : Set (MvPolynomial σ K)} {e : ℕ} :
    Saturates F e ↔ ∀ f, (f ∈ Ideal.span F ∧ f.totalDegree ≤ e) ↔ InClosure F e f := by
  constructor
  · intro h f
    exact ⟨fun hfe => h f hfe.1 hfe.2, fun hc => ⟨hc.sound, hc.degree_le⟩⟩
  · intro h f hf hfe
    exact (h f).mp ⟨hf, hfe⟩

/-- Caminata-Gorla, Proposition 2.1. -/
theorem hasLFDBound_iff_forall_saturates {F : Set (MvPolynomial σ K)} {d : ℕ} :
    HasLFDBound F d ↔ ∀ e, d ≤ e → Saturates F e := by
  constructor
  · intro h e hde f hf hfe
    exact (h f hf).mono (max_le hde hfe)
  · intro h f hf
    exact h (max d f.totalDegree) (le_max_left _ _) f hf (le_max_right _ _)

/-- A failed bound at `d` is witnessed by a strict fall strictly above `d`.
This is the converse direction missing from `strictFall_le_lfd_bound`. -/
theorem exists_strictFall_of_not_hasLFDBound {F : Set (MvPolynomial σ K)} {d : ℕ}
    (h : ¬ HasLFDBound F d) : ∃ D, d < D ∧ HasStrictFall F D := by
  classical
  rw [HasLFDBound] at h
  push_neg at h
  obtain ⟨f, hf, hnot⟩ := h
  obtain ⟨E, hE⟩ := exists_closure_of_mem_span hf
  have hex : ∃ n : ℕ, InClosure F n f := ⟨E, hE⟩
  have hmem : InClosure F (Nat.find hex) f := Nat.find_spec hex
  have hgt : max d f.totalDegree < Nat.find hex := by
    by_contra hle
    push_neg at hle
    exact hnot (hmem.mono hle)
  have hdeg : f.totalDegree < Nat.find hex := lt_of_le_of_lt (le_max_right _ _) hgt
  have hd : d < Nat.find hex := lt_of_le_of_lt (le_max_left _ _) hgt
  have hprev : ¬ InClosure F (Nat.find hex - 1) f := Nat.find_min hex (by omega)
  exact ⟨Nat.find hex, hd, f, hmem, hdeg, hprev⟩

/-- Caminata-Gorla, Lemma 2.7. -/
theorem hasLFDBound_zero_iff_no_strictFall {F : Set (MvPolynomial σ K)} :
    HasLFDBound F 0 ↔ ∀ D, ¬ HasStrictFall F D := by
  constructor
  · intro h D hD
    have hle : D ≤ 0 := strictFall_le_lfd_bound hD h
    obtain ⟨_, _, hlt, _⟩ := hD
    omega
  · intro h
    by_contra hb
    obtain ⟨D, _, hD⟩ := exists_strictFall_of_not_hasLFDBound hb
    exact h D hD

/-- Caminata-Gorla, Lemma 2.7, in terms of the least last fall degree. -/
theorem isLastFallDegree_zero_iff {F : Set (MvPolynomial σ K)} :
    IsLastFallDegree F 0 ↔ ∀ D, ¬ HasStrictFall F D := by
  constructor
  · intro h
    exact hasLFDBound_zero_iff_no_strictFall.mp h.1
  · intro h
    exact ⟨hasLFDBound_zero_iff_no_strictFall.mpr h,
      fun e he => absurd he (Nat.not_lt_zero e)⟩

/-- Caminata-Gorla, Theorem 2.8: a positive last fall degree is exactly the
largest strict fall. -/
theorem isLastFallDegree_iff_greatest_strictFall {F : Set (MvPolynomial σ K)}
    {d : ℕ} (hd : 0 < d) :
    IsLastFallDegree F d ↔ HasStrictFall F d ∧ ∀ D, HasStrictFall F D → D ≤ d := by
  constructor
  · rintro ⟨hb, hmin⟩
    refine ⟨?_, fun D hD => strictFall_le_lfd_bound hD hb⟩
    have hnot : ¬ HasLFDBound F (d-1) := hmin (d-1) (by omega)
    obtain ⟨D, hDgt, hD⟩ := exists_strictFall_of_not_hasLFDBound hnot
    have hDle : D ≤ d := strictFall_le_lfd_bound hD hb
    have hDd : D = d := by omega
    exact hDd ▸ hD
  · rintro ⟨hfall, hgreatest⟩
    refine ⟨?_, ?_⟩
    · by_contra hb
      obtain ⟨D, hDgt, hD⟩ := exists_strictFall_of_not_hasLFDBound hb
      have := hgreatest D hD
      omega
    · intro e he hbe
      have hde : d ≤ e := strictFall_le_lfd_bound hfall hbe
      omega

end ICFallDegrees

#print axioms ICFallDegrees.exists_closure_of_mem_span
#print axioms ICFallDegrees.saturates_iff
#print axioms ICFallDegrees.hasLFDBound_iff_forall_saturates
#print axioms ICFallDegrees.exists_strictFall_of_not_hasLFDBound
#print axioms ICFallDegrees.hasLFDBound_zero_iff_no_strictFall
#print axioms ICFallDegrees.isLastFallDegree_zero_iff
#print axioms ICFallDegrees.isLastFallDegree_iff_greatest_strictFall
