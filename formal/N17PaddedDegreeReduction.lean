import N8PaddedResultantProbe

/-!
# Exact padding factors when the left degree drops

The right prescribed degree remains two. A vanished left top coefficient
allows a first-column determinant expansion and contributes the right top
coefficient. Iteration records the factor lost by stripping left padding.
No domain, nonzero leading coefficient, or exact-degree hypothesis is used.
-/

noncomputable section

open scoped BigOperators
open Polynomial

namespace HigherSummandPaddedProbe

variable {R : Type*} [CommRing R]

/-- With a vanished left top coefficient, only row 2 survives in column 0. -/
theorem paddedMatrix_succ_two_firstColumn (d : ℕ) (F G : ℕ → R)
    (hF : F (d+1) = 0) (i : Fin (d+3)) :
    paddedMatrix (d+1) 2 F G i 0 = if i.val = 2 then G 2 else 0 := by
  by_cases hi : i.val = 2
  · simp [paddedMatrix, hi]
  · by_cases hlt : i.val < 2
    · by_cases hz : i.val = 0
      · simp [paddedMatrix, hz, hF]
      · have ho : i.val = 1 := by omega
        simp [paddedMatrix, ho]
    · simp only [paddedMatrix, Fin.val_zero, if_neg hlt,
        if_neg (show ¬ (i.val - 2 ≤ 0 ∧ 0 ≤ i.val) by omega), if_neg hi]

/-- Removing the surviving row and first column gives the smaller padded matrix. -/
theorem paddedMatrix_succ_two_minor (d : ℕ) (F G : ℕ → R)
    (hF : F (d+1) = 0) :
    (paddedMatrix (d+1) 2 F G).submatrix
        (Fin.succAbove (⟨2, by omega⟩ : Fin (d+3))) Fin.succ =
      paddedMatrix d 2 F G := by
  ext i j
  rw [Matrix.submatrix_apply]
  by_cases hi : i.val < 2
  · rw [Fin.succAbove_of_castSucc_lt _ _ hi]
    have hcast : i.castSucc.val = i.val := rfl
    simp only [paddedMatrix, hcast, Fin.val_succ, if_pos hi]
    split_ifs with hold hnew
    · congr 1
      omega
    · have he : d+1 - (j.val+1-i.val) = d+1 := by omega
      rw [he, hF]
    · omega
    · rfl
  · have hge : 2 ≤ i.val := by omega
    rw [Fin.succAbove_of_le_castSucc _ _ hge]
    simp only [paddedMatrix, Fin.val_succ,
      if_neg (show ¬ (i.val+1 < 2) by omega), if_neg hi]
    split_ifs with hold hnew
    · congr 1
      omega
    · omega
    · omega
    · rfl

/-- Dropping one vanished left top coefficient contributes the right quadratic top. -/
theorem paddedResultant_succ_left_two (d : ℕ) (F G : ℕ → R)
    (hF : F (d+1) = 0) :
    paddedResultant (d+1) 2 F G = G 2 * paddedResultant d 2 F G := by
  classical
  unfold paddedResultant
  rw [Matrix.det_succ_column_zero,
    Finset.sum_eq_single (⟨2, by omega⟩ : Fin (d+3))]
  · rw [paddedMatrix_succ_two_minor d F G hF]
    simp [paddedMatrix_succ_two_firstColumn d F G hF]
  · intro i _ hi
    have hne : i.val ≠ 2 := by
      intro he
      exact hi (Fin.ext he)
    rw [paddedMatrix_succ_two_firstColumn d F G hF, if_neg hne]
    simp only [mul_zero, zero_mul]
  · intro h
    exact False.elim (h (Finset.mem_univ _))

/-- Every added left padding position contributes one right top coefficient. -/
theorem paddedResultant_coeff_add_padding_two (r s : ℕ) (P : R[X])
    (hP : P.natDegree ≤ r) (G : ℕ → R) :
    paddedResultant (r+s) 2 P.coeff G =
      G 2 ^ s * paddedResultant r 2 P.coeff G := by
  induction s with
  | zero => simp
  | succ s ih =>
    have hz : P.coeff (r+s+1) = 0 :=
      Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)
    rw [Nat.add_succ, paddedResultant_succ_left_two (r+s) P.coeff G hz, ih,
      pow_succ]
    ring

/-- Compare any larger prescribed left degree with a valid polynomial degree bound. -/
theorem paddedResultant_coeff_padding_two (r d : ℕ) (P : R[X])
    (hP : P.natDegree ≤ r) (hrd : r ≤ d) (G : ℕ → R) :
    paddedResultant d 2 P.coeff G =
      G 2 ^ (d-r) * paddedResultant r 2 P.coeff G := by
  have h := paddedResultant_coeff_add_padding_two r (d-r) P hP G
  simpa only [show r+(d-r) = d by omega] using h

end HigherSummandPaddedProbe

#print axioms HigherSummandPaddedProbe.paddedMatrix_succ_two_firstColumn
#print axioms HigherSummandPaddedProbe.paddedMatrix_succ_two_minor
#print axioms HigherSummandPaddedProbe.paddedResultant_succ_left_two
#print axioms HigherSummandPaddedProbe.paddedResultant_coeff_add_padding_two
#print axioms HigherSummandPaddedProbe.paddedResultant_coeff_padding_two
