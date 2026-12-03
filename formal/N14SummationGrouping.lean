import N12SummationRecursion
import N13PaddedPowerEvaluation
import N8S4SymmetryProbe

/-!
# Canonical grouping and final order-two pairs

Universal padded interchange applies to the actual canonical recursion.
The inner determinant is the existing S4 polynomial, with its orientation
fixed explicitly. The order-two consequence pins the final two arguments;
all-argument symmetry remains a separate theorem.
-/

noncomputable section

open Polynomial

namespace HigherSummandRecursion

open HigherSummandPaddedProbe
open ICFallDegrees.SummandGrowthTransfer

variable {R : Type*} [CommRing R]

/-- Bind the actual S3 arrays to the already proved quadratic S4 determinant. -/
theorem paddedResultant_s3_s3 (a b x y z w : R) :
    paddedResultant 2 2 (s3Coeffs a b x y) (s3Coeffs a b z w) =
      HigherSummandS4Probe.s4 a b x y z w := by
  unfold paddedResultant s3Coeffs HigherSummandS4Probe.s4
  rw [matrix_two_two]
  exact HigherSummandS4Probe.det_quadratic_padded _ _ _ _ _ _

theorem summationValue_one (a b : R) (u : ℕ → R) :
    summationValue a b u 1 = HigherSummandS4Probe.s4 a b (u 0) (u 1) (u 2) (u 3) := by
  change summationValue a b u (0+1) = _
  rw [summationValue_succ_source]
  simp only [summationPolynomial, s3Polynomial_coeff]
  exact paddedResultant_s3_s3 a b (u 0) (u 1) (u 2) (u 3)

/-- Keep Qz first, then use the established first-pair symmetry of S4. -/
theorem canonical_s3_inner (a b r s t : R) :
    paddedResultant 2 2 (interchangeQz (s3Tensor a b r))
      (fun j => Polynomial.C (s3Coeffs a b s t j)) =
      HigherSummandS4Probe.s4 (Polynomial.C a) (Polynomial.C b)
        Polynomial.X (Polynomial.C r) (Polynomial.C s) (Polynomial.C t) := by
  have hQ : interchangeQz (s3Tensor a b r) =
      s3Coeffs (Polynomial.C a) (Polynomial.C b) (Polynomial.C r) Polynomial.X :=
    funext (interchangeQz_s3Tensor a b r)
  have hL : (fun j => Polynomial.C (s3Coeffs a b s t j)) =
      s3Coeffs (Polynomial.C a) (Polynomial.C b) (Polynomial.C s) (Polynomial.C t) :=
    funext (map_s3Coeffs Polynomial.C a b s t)
  rw [hQ, hL, paddedResultant_s3_s3]
  exact HigherSummandS4Probe.swap_first _ _ _ _ _ _

/-- Two actual right-recursion steps group into the canonical S4 polynomial. -/
theorem summationValue_grouping (a b : R) (u : ℕ → R) (j : ℕ) :
    summationValue a b u (j+2) =
      paddedResultant (2^(j+1)) 4 (summationPolynomial a b u j).coeff
        (HigherSummandS4Probe.s4 (Polynomial.C a) (Polynomial.C b)
          Polynomial.X (Polynomial.C (u (j+2)))
          (Polynomial.C (u (j+3))) (Polynomial.C (u (j+4)))).coeff := by
  have hd : 2^(j+2) = 2 * 2^(j+1) := by
    rw [pow_succ]
    exact Nat.mul_comm _ _
  change summationValue a b u ((j+1)+1) = _
  rw [summationValue_succ_source]
  change paddedResultant (2^(j+2)) 2 (summationPolynomial a b u (j+1)).coeff
    (s3Coeffs a b (u (j+3)) (u (j+4))) = _
  rw [summationPolynomial, hd, interchange_canonical, canonical_s3_inner]

/-- The existing order-two S4 identity instantiated as a polynomial identity. -/
theorem s4_order_two_polynomial (a t : R) :
    HigherSummandS4Probe.s4 (Polynomial.C a) (Polynomial.C (-1-a))
      Polynomial.X (Polynomial.C t) 1 1 =
      Polynomial.C ((a+3)^4) * (Polynomial.X-Polynomial.C t)^4 := by
  unfold HigherSummandS4Probe.s4
  simpa only [Polynomial.C_sub, Polynomial.C_neg, _root_.map_one,
    Polynomial.C_add, Polynomial.C_pow, _root_.map_ofNat] using
      order_two_pair_specialization (Polynomial.C a) Polynomial.X (Polynomial.C t)

/-- Appending a final pair of order-two coordinates gives the fourth-power law. -/
theorem summationValue_order_two_pair (a : R) (u : ℕ → R) (j : ℕ)
    (h₁ : u (j+3) = 1) (h₂ : u (j+4) = 1) :
    summationValue a (-1-a) u (j+2) =
      ((a+3)^4)^(2^(j+1)) * (summationValue a (-1-a) u j)^4 := by
  rw [summationValue_grouping, h₁, h₂]
  simp only [_root_.map_one]
  rw [s4_order_two_polynomial, paddedResultant_quartic_linear_power,
    summationPolynomial_reconstruct]
  rfl

end HigherSummandRecursion

#print axioms HigherSummandRecursion.paddedResultant_s3_s3
#print axioms HigherSummandRecursion.summationValue_one
#print axioms HigherSummandRecursion.canonical_s3_inner
#print axioms HigherSummandRecursion.summationValue_grouping
#print axioms HigherSummandRecursion.s4_order_two_polynomial
#print axioms HigherSummandRecursion.summationValue_order_two_pair
