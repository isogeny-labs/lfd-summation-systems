import N16SummationSymmetry

/-!
# First-pair recurrence for the canonical polynomial family

This is the universal polynomial recurrence used by the native elimination
order. Interpolation and inverse-DFT implementation correctness are separate.
-/

noncomputable section

namespace HigherSummandRecursion

open HigherSummandPaddedProbe

variable {R : Type*} [CommRing R]

/-- Transport the existing block-rotation law through finite tuple extension. -/
theorem sequenceOfFin_rotate_block (d e : ℕ) (v : ℕ → R) (i : ℕ)
    (hi : i < d+e) :
    sequenceOfFin (fun r : Fin (d+e) => v (((finRotate (d+e))^e) r).val) i =
      v (if i < d then e+i else i-d) := by
  rw [sequenceOfFin, dif_pos hi, padded_rotate_block_val]

/-- The actual canonical family satisfies the native first-pair elimination order. -/
theorem summationValue_first_pair (a b : R) (v : ℕ → R) (j : ℕ) :
    summationValue a b v (j+1) =
      paddedResultant 2 (2^(j+1)) (s3Coeffs a b (v 0) (v 1))
        (summationPolynomial a b (fun i => v (i+2)) j).coeff := by
  let σ : Equiv.Perm (Fin (j+4)) := (finRotate (j+4))^2
  let w : ℕ → R := sequenceOfFin (fun i => v (σ i).val)
  have hw (i : ℕ) (hi : i < j+4) :
      w i = v (if i < j+2 then 2+i else i-(j+2)) :=
    sequenceOfFin_rotate_block (j+2) 2 v i hi
  have hp : summationPolynomial a b w j =
      summationPolynomial a b (fun i => v (i+2)) j := by
    apply summationPolynomial_congr_prefix
    intro i hi
    rw [hw i (by omega), if_pos hi, Nat.add_comm 2 i]
  have hw₀ : w (j+2) = v 0 := by
    rw [hw (j+2) (by omega)]
    simp
  have hw₁ : w (j+3) = v 1 := by
    rw [hw (j+3) (by omega), if_neg (by omega), show j+3-(j+2) = 1 by omega]
  have hv : summationValue a b w (j+1) = summationValue a b v (j+1) :=
    summationValue_perm a b (j+1) v σ
  rw [← hv, summationValue_succ_source, hp, hw₀, hw₁]
  simpa using (paddedResultant_swap_even_right (2^(j+1)) 1
    (summationPolynomial a b (fun i => v (i+2)) j).coeff
    (s3Coeffs a b (v 0) (v 1))).symm

end HigherSummandRecursion

#print axioms HigherSummandRecursion.sequenceOfFin_rotate_block
#print axioms HigherSummandRecursion.summationValue_first_pair
