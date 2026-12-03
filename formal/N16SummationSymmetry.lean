import N14SummationGrouping
import Mathlib.GroupTheory.Perm.Sign

/-!
# All-argument symmetry of the canonical summation family

The adjacent-swap induction quantifies over the coefficient ring inside its
induction proposition. Its prefix step therefore applies the induction
hypothesis over R[X] and recovers a polynomial identity by evaluation at X.
Full finite symmetry follows from the existing adjacent-generation theorem.
-/

noncomputable section

universe u

open Polynomial

namespace HigherSummandRecursion

open HigherSummandPaddedProbe

/-- Every adjacent argument swap preserves the actual scalar family.
The coefficient ring is generalized inside the induction proposition. -/
theorem summationValue_adjacent (j : ℕ) :
    ∀ {R : Type u} [CommRing R] (a b : R) (v : ℕ → R) (i : ℕ),
      i+1 < j+3 →
      summationValue a b (v ∘ Equiv.swap i (i+1)) j = summationValue a b v j := by
  induction j using Nat.twoStepInduction with
  | zero =>
    intro R _ a b v i hi
    have hi' : i ≤ 1 := by omega
    interval_cases i
    · simpa [summationValue_zero, Function.comp_def, Equiv.swap_apply_def] using
        s3_swap_first a b (v 1) (v 0) (v 2)
    · simpa [summationValue_zero, Function.comp_def, Equiv.swap_apply_def] using
        s3_swap_last a b (v 0) (v 2) (v 1)
  | one =>
    intro R _ a b v i hi
    have hi' : i ≤ 2 := by omega
    interval_cases i
    · simpa [summationValue_one, Function.comp_def, Equiv.swap_apply_def] using
        HigherSummandS4Probe.swap_first a b (v 1) (v 0) (v 2) (v 3)
    · simpa [summationValue_one, Function.comp_def, Equiv.swap_apply_def] using
        HigherSummandS4Probe.swap_middle a b (v 0) (v 2) (v 1) (v 3)
    · simpa [summationValue_one, Function.comp_def, Equiv.swap_apply_def] using
        HigherSummandS4Probe.swap_last a b (v 0) (v 1) (v 3) (v 2)
  | more j _ ih =>
    intro R _ a b v i hi
    by_cases hpref : i+1 < j+3
    · have hfix : Equiv.swap i (i+1) (j+3) = j+3 :=
        Equiv.swap_apply_of_ne_of_ne (by omega) (by omega)
      have hfix' : Equiv.swap i (i+1) (j+4) = j+4 :=
        Equiv.swap_apply_of_ne_of_ne (by omega) (by omega)
      let w : ℕ → R[X] :=
        Function.update (fun k => Polynomial.C (v k)) (j+3) Polynomial.X
      have hs := ih (R := R[X]) (Polynomial.C a) (Polynomial.C b) w i (by omega)
      have hu := Function.update_comp_eq_of_injective
        (fun k => Polynomial.C (v k)) (Equiv.swap i (i+1)).injective
        (j+3) Polynomial.X
      rw [hfix] at hu
      dsimp only [w] at hs
      rw [hu] at hs
      have hpoly : summationPolynomial a b (v ∘ Equiv.swap i (i+1)) (j+1) =
          summationPolynomial a b v (j+1) := by
        simpa only [Function.comp_def, summationValue_update_C_X] using hs
      change summationValue a b (v ∘ Equiv.swap i (i+1)) ((j+1)+1) =
        summationValue a b v ((j+1)+1)
      simp only [summationValue_succ_source, hpoly, Function.comp_apply, hfix, hfix']
    · have htail : i = j+2 ∨ i = j+3 := by omega
      rcases htail with rfl | rfl
      · have hpoly : summationPolynomial a b (v ∘ Equiv.swap (j+2) (j+3)) j =
            summationPolynomial a b v j := by
          apply summationPolynomial_congr_prefix
          intro k hk
          change v (Equiv.swap (j+2) (j+3) k) = v k
          rw [Equiv.swap_apply_of_ne_of_ne (by omega) (by omega)]
        have hfix : Equiv.swap (j+2) (j+3) (j+4) = j+4 :=
          Equiv.swap_apply_of_ne_of_ne (by omega) (by omega)
        simp only [summationValue_grouping, hpoly, Function.comp_apply,
          Equiv.swap_apply_left, Equiv.swap_apply_right, hfix]
        exact congrArg (fun P : R[X] =>
          paddedResultant (2^(j+1)) 4 (summationPolynomial a b v j).coeff P.coeff)
          (HigherSummandS4Probe.swap_middle (Polynomial.C a) (Polynomial.C b)
            Polynomial.X (Polynomial.C (v (j+3))) (Polynomial.C (v (j+2)))
            (Polynomial.C (v (j+4))))
      · have hpoly : summationPolynomial a b (v ∘ Equiv.swap (j+3) (j+4)) j =
            summationPolynomial a b v j := by
          apply summationPolynomial_congr_prefix
          intro k hk
          change v (Equiv.swap (j+3) (j+4) k) = v k
          rw [Equiv.swap_apply_of_ne_of_ne (by omega) (by omega)]
        have hfix : Equiv.swap (j+3) (j+4) (j+2) = j+2 :=
          Equiv.swap_apply_of_ne_of_ne (by omega) (by omega)
        simp only [summationValue_grouping, hpoly, Function.comp_apply,
          Equiv.swap_apply_left, Equiv.swap_apply_right, hfix]
        exact congrArg (fun P : R[X] =>
          paddedResultant (2^(j+1)) 4 (summationPolynomial a b v j).coeff P.coeff)
          (HigherSummandS4Probe.swap_last (Polynomial.C a) (Polynomial.C b)
            Polynomial.X (Polynomial.C (v (j+2))) (Polynomial.C (v (j+4)))
            (Polynomial.C (v (j+3))))

section FiniteTuples

variable {R : Type*} [CommRing R]

/-- Extend a finite tuple for the existing sequence API. Locality removes the tail. -/
def sequenceOfFin {n : ℕ} (v : Fin n → R) (i : ℕ) : R :=
  if h : i < n then v ⟨i, h⟩ else 0

theorem sequenceOfFin_apply {n : ℕ} (v : Fin n → R) (i : Fin n) :
    sequenceOfFin v i.val = v i := by
  simp only [sequenceOfFin, dif_pos i.isLt]

/-- The same canonical scalar family on a finite tuple of its exact arity. -/
def summationTuple (a b : R) (j : ℕ) (v : Fin (j+3) → R) : R :=
  summationValue a b (sequenceOfFin v) j

theorem summationTuple_of_sequence (a b : R) (j : ℕ) (v : ℕ → R) :
    summationTuple a b j (fun i => v i.val) = summationValue a b v j := by
  unfold summationTuple
  apply summationValue_congr_prefix
  intro i hi
  simp only [sequenceOfFin, dif_pos hi]

theorem summationTuple_adjacent (a b : R) (j : ℕ)
    (v : Fin (j+3) → R) (i : Fin (j+2)) :
    summationTuple a b j (v ∘ Equiv.swap i.castSucc i.succ) =
      summationTuple a b j v := by
  unfold summationTuple
  let σ : Equiv.Perm ℕ := Equiv.swap i.val (i.val+1)
  have hlocal : ∀ k, k < j+3 →
      sequenceOfFin (v ∘ Equiv.swap i.castSucc i.succ) k =
        (sequenceOfFin v ∘ σ) k := by
    intro k hk
    let x : Fin (j+3) := ⟨k, hk⟩
    have hmap : (Equiv.swap i.castSucc i.succ x).val = σ k :=
      (show Function.Injective (fun y : Fin (j+3) => y.val) from
        Fin.val_injective).map_swap _ _ _
    change sequenceOfFin (v ∘ Equiv.swap i.castSucc i.succ) x.val =
      sequenceOfFin v (σ k)
    rw [← hmap]
    simp only [sequenceOfFin_apply, Function.comp_apply]
  calc
    _ = summationValue a b (sequenceOfFin v ∘ σ) j :=
      summationValue_congr_prefix _ _ _ _ _ hlocal
    _ = summationValue a b (sequenceOfFin v) j :=
      summationValue_adjacent j a b (sequenceOfFin v) i.val (by have := i.isLt; omega)

/-- Full symmetry follows from the existing generation by adjacent swaps. -/
theorem summationTuple_perm (a b : R) (j : ℕ) (v : Fin (j+3) → R)
    (σ : Equiv.Perm (Fin (j+3))) :
    summationTuple a b j (v ∘ σ) = summationTuple a b j v := by
  let M : Submonoid (Equiv.Perm (Fin (j+3))) := {
    carrier := {τ | ∀ w, summationTuple a b j (w ∘ τ) = summationTuple a b j w}
    one_mem' := by intro w; rfl
    mul_mem' := by
      intro τ ρ hτ hρ w
      change summationTuple a b j ((w ∘ τ) ∘ ρ) = summationTuple a b j w
      rw [hρ, hτ]
  }
  have hall : (⊤ : Submonoid (Equiv.Perm (Fin (j+3)))) ≤ M := by
    rw [← Equiv.Perm.mclosure_swap_castSucc_succ (j+2)]
    apply Submonoid.closure_le.mpr
    rintro _ ⟨i, rfl⟩
    exact fun w => summationTuple_adjacent a b j w i
  exact hall (show σ ∈ (⊤ : Submonoid (Equiv.Perm (Fin (j+3)))) from trivial) v

/-- Finite argument permutations preserve the original sequence family as well. -/
theorem summationValue_perm (a b : R) (j : ℕ) (v : ℕ → R)
    (σ : Equiv.Perm (Fin (j+3))) :
    summationValue a b (sequenceOfFin (fun i => v (σ i).val)) j =
      summationValue a b v j := by
  change summationTuple a b j ((fun i => v i.val) ∘ σ) = summationValue a b v j
  rw [summationTuple_perm, summationTuple_of_sequence]

end FiniteTuples

end HigherSummandRecursion

#print axioms HigherSummandRecursion.summationValue_adjacent
#print axioms HigherSummandRecursion.sequenceOfFin_apply
#print axioms HigherSummandRecursion.summationTuple_of_sequence
#print axioms HigherSummandRecursion.summationTuple_adjacent
#print axioms HigherSummandRecursion.summationTuple_perm
#print axioms HigherSummandRecursion.summationValue_perm
