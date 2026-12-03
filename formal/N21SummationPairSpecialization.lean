import N16SummationSymmetry

/-!
# Repeated order-two pairs and the actual source argument order

The source sequence is x,y,ones,t. The final target moves into the base
stage by an actual finite permutation of the canonical family. Every scalar
factor remains explicit, including when it vanishes.
-/

noncomputable section

open Polynomial

namespace HigherSummandRecursion

open HigherSummandPaddedProbe
open ICFallDegrees.SummandGrowthTransfer

theorem two_pow_pair_stage (j r : ℕ) :
    2^(j+2*r+1) = 2^(j+1) * 4^r := by
  rw [show j+2*r+1 = (j+1)+2*r by omega, pow_add, pow_mul]
  norm_num

variable {R : Type*} [CommRing R]

/-- Appending r final pairs realizes the existing scalar iteration exactly. -/
theorem summationValue_order_two_iterate (a : R) (v : ℕ → R) (j r : ℕ)
    (ones : ∀ i, j+3 ≤ i → i < j+2*r+3 → v i = 1) :
    summationValue a (-1-a) v (j+2*r) =
      pairIterate ((a+3)^(2^(j+1))) (summationValue a (-1-a) v j) r := by
  induction r with
  | zero => simp [pairIterate]
  | succ r ih =>
    have hprior := ih (fun i hlow hhigh => ones i hlow (by omega))
    have h₁ : v ((j+2*r)+3) = 1 := ones _ (by omega) (by omega)
    have h₂ : v ((j+2*r)+4) = 1 := ones _ (by omega) (by omega)
    have hscalar : ((a+3)^4)^(2^((j+2*r)+1)) =
        ((a+3)^(2^(j+1)))^(4^(r+1)) := by
      simp only [← pow_mul]
      congr 1
      rw [two_pow_pair_stage, pow_succ]
      ring
    rw [show j+2*(r+1) = (j+2*r)+2 by omega,
      summationValue_order_two_pair a v (j+2*r) h₁ h₂,
      hprior, pairIterate, hscalar]

/-- The closed scalar follows from the previously proved pairIterate formula. -/
theorem summationValue_order_two_closed (a : R) (v : ℕ → R) (j r : ℕ)
    (ones : ∀ i, j+3 ≤ i → i < j+2*r+3 → v i = 1) :
    summationValue a (-1-a) v (j+2*r) =
      ((a+3)^(2^(j+1)))^(r*4^r) * (summationValue a (-1-a) v j)^(4^r) := by
  rw [summationValue_order_two_iterate a v j r ones, pairIterate_closed]

/-- The stage-n source order is x,y,n copies of 1,t. -/
def pairSourceSequence (x y t : R) (n : ℕ) : ℕ → R :=
  Function.update (fun i => if i = 0 then x else if i = 1 then y else 1) (n+2) t

/-- Injective finite indices commute with a transposition before extension. -/
theorem sequenceOfFin_swap_val {n : ℕ} (v : ℕ → R) (a b : Fin n)
    (i : ℕ) (hi : i < n) :
    sequenceOfFin (fun k => v (Equiv.swap a b k).val) i =
      v (Equiv.swap a.val b.val i) := by
  rw [sequenceOfFin, dif_pos hi]
  exact congrArg v
    ((show Function.Injective (fun k : Fin n => k.val) from Fin.val_injective).map_swap
      a b ⟨i, hi⟩)

/-- Moving the final target back to the base slot leaves all pinned entries one. -/
theorem pairSourceSequence_swap_target (x y t : R) (j r : ℕ) :
    pairSourceSequence x y t (j+2*r) ∘ Equiv.swap (j+2) (j+2*r+2) =
      pairSourceSequence x y t j := by
  let B : ℕ → R := fun i => if i = 0 then x else if i = 1 then y else 1
  let σ : Equiv.Perm ℕ := Equiv.swap (j+2) (j+2*r+2)
  have hb : B (j+2) = B (j+2*r+2) := by
    simp [B, show j+2 ≠ 0 by omega, show j+2 ≠ 1 by omega,
      show j+2*r+2 ≠ 0 by omega, show j+2*r+2 ≠ 1 by omega]
  have hB : B ∘ σ = B := funext (Equiv.apply_swap_eq_self hb)
  have h := Function.update_comp_eq_of_injective B σ.injective (j+2) t
  rw [show σ (j+2) = j+2*r+2 from Equiv.swap_apply_left _ _, hB] at h
  exact h

/-- Full symmetry binds the source order to appended order-two pairs, including r=0. -/
theorem pairSourceSequence_move_target (a b x y t : R) (j r : ℕ) :
    summationValue a b (pairSourceSequence x y t (j+2*r)) (j+2*r) =
      summationValue a b (pairSourceSequence x y t j) (j+2*r) := by
  let p : Fin (j+2*r+3) := ⟨j+2, by omega⟩
  let q : Fin (j+2*r+3) := ⟨j+2*r+2, by omega⟩
  let σ := Equiv.swap p q
  have hlocal : ∀ i, i < j+2*r+3 →
      sequenceOfFin (fun k => pairSourceSequence x y t (j+2*r) (σ k).val) i =
        pairSourceSequence x y t j i := by
    intro i hi
    rw [sequenceOfFin_swap_val _ p q i hi]
    exact congr_fun (pairSourceSequence_swap_target x y t j r) i
  calc
    _ = summationValue a b
        (sequenceOfFin (fun k => pairSourceSequence x y t (j+2*r) (σ k).val))
        (j+2*r) := (summationValue_perm a b (j+2*r) _ σ).symm
    _ = _ := summationValue_congr_prefix _ _ _ _ _ hlocal

/-- Closed specialization in the actual source order x,y,ones,t. -/
theorem pairSourceSequence_closed (a x y t : R) (j r : ℕ) :
    summationValue a (-1-a) (pairSourceSequence x y t (j+2*r)) (j+2*r) =
      ((a+3)^(2^(j+1)))^(r*4^r) *
        (summationValue a (-1-a) (pairSourceSequence x y t j) j)^(4^r) := by
  rw [pairSourceSequence_move_target]
  apply summationValue_order_two_closed
  intro i hlow _
  unfold pairSourceSequence
  rw [Function.update_of_ne (by omega)]
  simp [show i ≠ 0 by omega, show i ≠ 1 by omega]

/-- Even source arity: m=2r+2 input variables, followed by the fixed target. -/
theorem pairSource_even (a x y t : R) (r : ℕ) :
    summationValue a (-1-a) (pairSourceSequence x y t (2*r)) (2*r) =
      ((a+3)^2)^(r*4^r) * (s3 a (-1-a) x y t)^(4^r) := by
  simpa [pairSourceSequence, summationValue_zero] using
    pairSourceSequence_closed a x y t 0 r

/-- Odd source arity: retain the actual S4 base before a rational substitution. -/
theorem pairSource_odd_base (a x y t : R) (r : ℕ) :
    summationValue a (-1-a) (pairSourceSequence x y t (2*r+1)) (2*r+1) =
      ((a+3)^4)^(r*4^r) * (HigherSummandS4Probe.s4 a (-1-a) x y 1 t)^(4^r) := by
  simpa [pairSourceSequence, summationValue_one, Nat.add_comm] using
    pairSourceSequence_closed a x y t 1 r

section OddTranslation

variable {K : Type*} [Field K]

/-- Literal S3(1,t,Z) is a scalar square of a linear polynomial when t≠1. -/
theorem s3_one_linear_square (a t : K) (ht : t ≠ 1) :
    s3Polynomial a (-1-a) 1 t =
      Polynomial.C ((t-1)^2) *
        (Polynomial.X-Polynomial.C ((t+a+2)/(t-1)))^2 := by
  have hd : t-1 ≠ 0 := sub_ne_zero.mpr ht
  have htop : (1-t)^2 = (t-1)^2 := by ring
  have hlinear : -2*((1+t)*(t+a)+2*(-1-a)) =
      -2*(t-1)^2*((t+a+2)/(t-1)) := by
    field_simp [hd]
    ring
  have hconstant : (t-a)^2-4*(-1-a)*(1+t) =
      (t-1)^2*((t+a+2)/(t-1))^2 := by
    field_simp [hd]
    ring
  rw [s3Polynomial, s3Coeffs, paddedPolynomial_quadraticCoeffs]
  simp only [one_mul]
  rw [htop, hlinear, hconstant]
  simp only [Polynomial.C_mul, Polynomial.C_pow, Polynomial.C_neg, _root_.map_ofNat]
  ring

/-- The odd S4 base follows from padded quadratic evaluation with its exact scalar. -/
theorem s4_order_two_translate (a x y t : K) (ht : t ≠ 1) :
    HigherSummandS4Probe.s4 a (-1-a) x y 1 t =
      (t-1)^4 * (s3 a (-1-a) x y ((t+a+2)/(t-1)))^2 := by
  rw [← paddedResultant_s3_s3, ← s3Polynomial_coeff a (-1-a) 1 t,
    s3_one_linear_square a t ht, paddedResultant_quadratic_linear_power]
  change ((t-1)^2)^2 * (s3Polynomial a (-1-a) x y).eval ((t+a+2)/(t-1)) ^ 2 = _
  rw [s3Polynomial_eval]
  ring

/-- Odd source arity with the explicit order-two rational translate of the target. -/
theorem pairSource_odd (a x y t : K) (r : ℕ) (ht : t ≠ 1) :
    summationValue a (-1-a) (pairSourceSequence x y t (2*r+1)) (2*r+1) =
      ((a+3)^4)^(r*4^r) * (t-1)^(4^(r+1)) *
        (s3 a (-1-a) x y ((t+a+2)/(t-1)))^(2*4^r) := by
  rw [pairSource_odd_base, s4_order_two_translate a x y t ht, mul_pow]
  have hpow : 4*4^r = 4^(r+1) := by
    rw [pow_succ]
    exact Nat.mul_comm _ _
  simp only [← pow_mul, hpow, mul_assoc]

end OddTranslation

end HigherSummandRecursion

#print axioms HigherSummandRecursion.two_pow_pair_stage
#print axioms HigherSummandRecursion.summationValue_order_two_iterate
#print axioms HigherSummandRecursion.summationValue_order_two_closed
#print axioms HigherSummandRecursion.sequenceOfFin_swap_val
#print axioms HigherSummandRecursion.pairSourceSequence_swap_target
#print axioms HigherSummandRecursion.pairSourceSequence_move_target
#print axioms HigherSummandRecursion.pairSourceSequence_closed
#print axioms HigherSummandRecursion.pairSource_even
#print axioms HigherSummandRecursion.pairSource_odd_base
#print axioms HigherSummandRecursion.s3_one_linear_square
#print axioms HigherSummandRecursion.s4_order_two_translate
#print axioms HigherSummandRecursion.pairSource_odd
