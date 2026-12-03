import N11PaddedInterchangeDescent

/-!
# Evaluation against a padded even power of a linear polynomial

This is a generic adapter for later order-two summation specializations.
It keeps the prescribed matrix dimensions and permits degenerate scalars,
repeated roots, zero rings, and degree-zero blocks.
-/

noncomputable section

open scoped BigOperators
open Polynomial

namespace HigherSummandPaddedProbe

variable {R : Type*} [CommRing R]

theorem newtonPrefix_const (t : R) (n : ℕ) :
    newtonPrefix (fun _ => t) n = (Polynomial.X - Polynomial.C t)^n := by
  rw [newtonPrefix_eq_prod]
  simp

theorem scalar_linear_power_natDegree_le (a t : R) (n : ℕ) :
    (Polynomial.C a * (Polynomial.X - Polynomial.C t)^n).natDegree ≤ n := by
  apply (Polynomial.natDegree_C_mul_le a _).trans
  simpa only [Nat.mul_one] using
    Polynomial.natDegree_pow_le_of_le n (Polynomial.natDegree_X_sub_C_le t)

/-- The even right block fixes the sign; actual-degree drops do not alter it. -/
theorem paddedResultant_even_linear_power (d k : ℕ) (F : ℕ → R) (a t : R) :
    paddedResultant d (2*k) F
        (Polynomial.C a * (Polynomial.X - Polynomial.C t)^(2*k)).coeff =
      a^d * (paddedPolynomial d F).eval t ^ (2*k) := by
  let G : R[X] := Polynomial.C a * (Polynomial.X - Polynomial.C t)^(2*k)
  have hG : paddedPolynomial (2*k) G.coeff =
      Polynomial.C a * newtonPrefix (fun _ => t) (2*k) := by
    rw [paddedPolynomial_reconstruct_of_natDegree G (2*k)
      (scalar_linear_power_natDegree_le a t (2*k)), newtonPrefix_const]
  change paddedResultant d (2*k) F G.coeff = _
  rw [← paddedResultant_swap_even_right d k F G.coeff,
    paddedResultant_split_root_product (fun _ => t) G.coeff F a (2*k) d hG]
  simp

theorem paddedResultant_quadratic_linear_power (d : ℕ) (F : ℕ → R) (a t : R) :
    paddedResultant d 2 F
        (Polynomial.C a * (Polynomial.X - Polynomial.C t)^2).coeff =
      a^d * (paddedPolynomial d F).eval t ^ 2 := by
  simpa using paddedResultant_even_linear_power d 1 F a t

theorem paddedResultant_quartic_linear_power (d : ℕ) (F : ℕ → R) (a t : R) :
    paddedResultant d 4 F
        (Polynomial.C a * (Polynomial.X - Polynomial.C t)^4).coeff =
      a^d * (paddedPolynomial d F).eval t ^ 4 := by
  simpa using paddedResultant_even_linear_power d 2 F a t

end HigherSummandPaddedProbe

#print axioms HigherSummandPaddedProbe.newtonPrefix_const
#print axioms HigherSummandPaddedProbe.scalar_linear_power_natDegree_le
#print axioms HigherSummandPaddedProbe.paddedResultant_even_linear_power
#print axioms HigherSummandPaddedProbe.paddedResultant_quadratic_linear_power
#print axioms HigherSummandPaddedProbe.paddedResultant_quartic_linear_power
