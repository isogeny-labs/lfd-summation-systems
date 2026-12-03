import N11PaddedInterchangeDescent

/-!
# Canonical fixed-degree summation recursion

`summationPolynomial a b u j` represents S_(j+3), with its final argument
left as the polynomial variable. It consumes the first j+2 entries of u.
The successor uses prescribed padded degrees, including after specialization.
-/

noncomputable section

open scoped BigOperators
open Polynomial

namespace HigherSummandPaddedProbe

variable {R S : Type*} [CommRing R] [CommRing S]

theorem map_quadraticCoeffs (f : R →+* S) (a b c : R) (i : ℕ) :
    f (quadraticCoeffs a b c i) = quadraticCoeffs (f a) (f b) (f c) i := by
  unfold quadraticCoeffs
  split_ifs <;> simp only [map_zero]

theorem paddedPolynomial_quadraticCoeffs (a b c : R) :
    paddedPolynomial 2 (quadraticCoeffs a b c) =
      Polynomial.C c + Polynomial.C b * Polynomial.X +
        Polynomial.C a * Polynomial.X^2 := by
  simp [paddedPolynomial, quadraticCoeffs, Finset.sum_range_succ]

theorem coeff_paddedPolynomial_quadraticCoeffs (a b c : R) :
    (paddedPolynomial 2 (quadraticCoeffs a b c)).coeff = quadraticCoeffs a b c := by
  funext i
  rw [coeff_paddedPolynomial]
  by_cases hi : i ≤ 2
  · exact if_pos hi
  · simp only [if_neg hi]
    symm
    simp [quadraticCoeffs, show i ≠ 0 by omega, show i ≠ 1 by omega,
      show i ≠ 2 by omega]

end HigherSummandPaddedProbe

namespace HigherSummandRecursion

open HigherSummandPaddedProbe

variable {R S : Type*} [CommRing R] [CommRing S]

/-- Ascending coefficients of the literal canonical S3 quadratic. -/
def s3Coeffs (a b x y : R) : ℕ → R :=
  quadraticCoeffs ((x-y)^2) (-2*((x+y)*(x*y+a)+2*b))
    ((x*y-a)^2-4*b*(x+y))

def s3Polynomial (a b x y : R) : R[X] :=
  paddedPolynomial 2 (s3Coeffs a b x y)

def s3 (a b x y z : R) : R :=
  (x-y)^2*z^2 - 2*((x+y)*(x*y+a)+2*b)*z +
    (x*y-a)^2-4*b*(x+y)

theorem map_s3Coeffs (f : R →+* S) (a b x y : R) (i : ℕ) :
    f (s3Coeffs a b x y i) = s3Coeffs (f a) (f b) (f x) (f y) i := by
  simp [s3Coeffs, map_quadraticCoeffs, _root_.map_ofNat]

theorem map_s3Polynomial (f : R →+* S) (a b x y : R) :
    (s3Polynomial a b x y).map f = s3Polynomial (f a) (f b) (f x) (f y) := by
  simp only [s3Polynomial, map_paddedPolynomial, map_s3Coeffs]

theorem s3Polynomial_coeff (a b x y : R) :
    (s3Polynomial a b x y).coeff = s3Coeffs a b x y :=
  coeff_paddedPolynomial_quadraticCoeffs _ _ _

theorem s3Polynomial_eval (a b x y z : R) :
    (s3Polynomial a b x y).eval z = s3 a b x y z := by
  rw [s3Polynomial, s3Coeffs, paddedPolynomial_quadraticCoeffs]
  simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C,
    Polynomial.eval_X, Polynomial.eval_pow]
  unfold s3
  ring

theorem s3_swap_first (a b x y z : R) : s3 a b x y z = s3 a b y x z := by
  unfold s3
  ring

theorem s3_swap_last (a b x y z : R) : s3 a b x y z = s3 a b x z y := by
  unfold s3
  ring

/-- Q(i,j) is the coefficient of Z^i T^j in S3(x,T,Z). -/
def s3Tensor (a b x : R) (i j : ℕ) : R :=
  quadraticCoeffs
    (quadraticCoeffs 1 (-2*x) (x^2) j)
    (quadraticCoeffs (-2*x) (-2*(x^2+a)) (-2*a*x-4*b) j)
    (quadraticCoeffs (x^2) (-2*a*x-4*b) (a^2-4*b*x) j) i

theorem map_s3Tensor (f : R →+* S) (a b x : R) (i j : ℕ) :
    f (s3Tensor a b x i j) = s3Tensor (f a) (f b) (f x) i j := by
  simp [s3Tensor, map_quadraticCoeffs, _root_.map_ofNat]

theorem s3Tensor_symm (a b x : R) (i j : ℕ) :
    s3Tensor a b x i j = s3Tensor a b x j i := by
  by_cases hi0 : i = 0 <;> by_cases hi1 : i = 1 <;> by_cases hi2 : i = 2 <;>
    by_cases hj0 : j = 0 <;> by_cases hj1 : j = 1 <;> by_cases hj2 : j = 2 <;>
    simp_all [s3Tensor, quadraticCoeffs]

/-- The tensor is bound to the literal S3 formula in the eliminated variable Z. -/
theorem interchangeQw_s3Tensor (a b x : R) (i : ℕ) :
    interchangeQw (s3Tensor a b x) i =
      s3Coeffs (Polynomial.C a) (Polynomial.C b) (Polynomial.C x) Polynomial.X i := by
  by_cases hi0 : i = 0 <;> by_cases hi1 : i = 1 <;> by_cases hi2 : i = 2 <;>
    simp_all [interchangeQw, s3Tensor, s3Coeffs, quadraticCoeffs,
      paddedPolynomial, Finset.sum_range_succ, _root_.map_ofNat] <;> ring

theorem interchangeQz_s3Tensor (a b x : R) (j : ℕ) :
    interchangeQz (s3Tensor a b x) j =
      s3Coeffs (Polynomial.C a) (Polynomial.C b) (Polynomial.C x) Polynomial.X j := by
  rw [← interchangeQw_s3Tensor]
  unfold interchangeQz interchangeQw
  congr 1
  funext i
  exact s3Tensor_symm a b x i j

/-- The canonical right-pair family, retaining the final argument as X. -/
def summationPolynomial (a b : R) (u : ℕ → R) : ℕ → R[X]
  | 0 => s3Polynomial a b (u 0) (u 1)
  | j+1 => interchangeLeftInner (2^(j+1)) (summationPolynomial a b u j).coeff
      (s3Tensor a b (u (j+2)))

/-- Literal source-form recursion, with the eliminated polynomial first. -/
theorem summationPolynomial_succ_source (a b : R) (u : ℕ → R) (j : ℕ) :
    summationPolynomial a b u (j+1) =
      paddedResultant (2^(j+1)) 2
        (fun i => Polynomial.C ((summationPolynomial a b u j).coeff i))
        (s3Coeffs (Polynomial.C a) (Polynomial.C b)
          (Polynomial.C (u (j+2))) Polynomial.X) := by
  simp only [summationPolynomial, interchangeLeftInner]
  congr 1
  funext i
  exact interchangeQw_s3Tensor a b (u (j+2)) i

theorem map_summationPolynomial (f : R →+* S) (a b : R) (u : ℕ → R) (j : ℕ) :
    (summationPolynomial a b u j).map f =
      summationPolynomial (f a) (f b) (fun i => f (u i)) j := by
  induction j with
  | zero => exact map_s3Polynomial f a b (u 0) (u 1)
  | succ j ih =>
    simp only [summationPolynomial, map_interchangeLeftInner]
    rw [← ih]
    simp only [Polynomial.coeff_map_eq_comp, Function.comp_def, map_s3Tensor]

theorem summationPolynomial_congr_prefix (a b : R) (u v : ℕ → R) (j : ℕ)
    (h : ∀ i, i < j+2 → u i = v i) :
    summationPolynomial a b u j = summationPolynomial a b v j := by
  induction j with
  | zero => simp only [summationPolynomial, h 0 (by omega), h 1 (by omega)]
  | succ j ih =>
    have hp : summationPolynomial a b u j = summationPolynomial a b v j :=
      ih (fun i hi => h i (by omega))
    simp only [summationPolynomial, hp, h (j+2) (by omega)]

/-- The final-coordinate degree bound; no exact-degree hypothesis is required. -/
theorem summationPolynomial_degree (a b : R) (u : ℕ → R) (j : ℕ) :
    (summationPolynomial a b u j).natDegree ≤ 2^(j+1) := by
  cases j with
  | zero => exact paddedPolynomial_natDegree_bound 2 _
  | succ j =>
    simpa only [summationPolynomial, pow_succ, Nat.mul_comm] using
      interchangeLeftInner_degree (2^(j+1)) (summationPolynomial a b u j).coeff
        (s3Tensor a b (u (j+2)))

/-- The prescribed array retains every coefficient of the recursive polynomial. -/
theorem summationPolynomial_reconstruct (a b : R) (u : ℕ → R) (j : ℕ) :
    paddedPolynomial (2^(j+1)) (summationPolynomial a b u j).coeff =
      summationPolynomial a b u j :=
  paddedPolynomial_reconstruct_of_natDegree _ _ (summationPolynomial_degree a b u j)

/-- Evaluate the lifted family at X to recover the polynomial itself. -/
theorem summationPolynomial_C_eval_X (a b : R) (u : ℕ → R) (j : ℕ) :
    (summationPolynomial (Polynomial.C a) (Polynomial.C b)
      (fun i => Polynomial.C (u i)) j).eval Polynomial.X =
        summationPolynomial a b u j := by
  rw [← map_summationPolynomial Polynomial.C a b u j,
    Polynomial.eval_map, Polynomial.eval₂_C_X]

/-- Scalar S_(j+3), with all j+3 arguments supplied by the sequence. -/
def summationValue (a b : R) (u : ℕ → R) (j : ℕ) : R :=
  (summationPolynomial a b u j).eval (u (j+2))

theorem summationValue_zero (a b : R) (u : ℕ → R) :
    summationValue a b u 0 = s3 a b (u 0) (u 1) (u 2) :=
  s3Polynomial_eval _ _ _ _ _

theorem map_summationValue (f : R →+* S) (a b : R) (u : ℕ → R) (j : ℕ) :
    f (summationValue a b u j) =
      summationValue (f a) (f b) (fun i => f (u i)) j := by
  unfold summationValue
  rw [← Polynomial.eval₂_at_apply f, ← Polynomial.eval_map, map_summationPolynomial]

theorem summationValue_congr_prefix (a b : R) (u v : ℕ → R) (j : ℕ)
    (h : ∀ i, i < j+3 → u i = v i) :
    summationValue a b u j = summationValue a b v j := by
  unfold summationValue
  rw [summationPolynomial_congr_prefix a b u v j (fun i hi => h i (by omega)),
    h (j+2) (by omega)]

/-- Evaluation gives the actual fixed-size right-pair scalar recurrence. -/
theorem summationValue_succ_source (a b : R) (u : ℕ → R) (j : ℕ) :
    summationValue a b u (j+1) =
      paddedResultant (2^(j+1)) 2 (summationPolynomial a b u j).coeff
        (s3Coeffs a b (u (j+2)) (u (j+3))) := by
  unfold summationValue
  rw [summationPolynomial_succ_source, eval_paddedResultant]
  simp only [Polynomial.eval_C]
  congr 1
  funext i
  simpa only [Polynomial.coe_evalRingHom, Polynomial.eval_C, Polynomial.eval_X] using
    map_s3Coeffs (Polynomial.evalRingHom (u (j+3)))
      (Polynomial.C a) (Polynomial.C b) (Polynomial.C (u (j+2))) Polynomial.X i

/-- Ring-parametric scalar identities can recover polynomial identities at X. -/
theorem summationValue_update_C_X (a b : R) (u : ℕ → R) (j : ℕ) :
    summationValue (Polynomial.C a) (Polynomial.C b)
      (Function.update (fun i => Polynomial.C (u i)) (j+2) Polynomial.X) j =
        summationPolynomial a b u j := by
  unfold summationValue
  rw [summationPolynomial_congr_prefix (Polynomial.C a) (Polynomial.C b)
    (Function.update (fun i => Polynomial.C (u i)) (j+2) Polynomial.X)
    (fun i => Polynomial.C (u i)) j
    (fun i hi => Function.update_of_ne (by omega) _ _), Function.update_self]
  exact summationPolynomial_C_eval_X a b u j

end HigherSummandRecursion

#print axioms HigherSummandPaddedProbe.map_quadraticCoeffs
#print axioms HigherSummandPaddedProbe.paddedPolynomial_quadraticCoeffs
#print axioms HigherSummandPaddedProbe.coeff_paddedPolynomial_quadraticCoeffs
#print axioms HigherSummandRecursion.map_s3Coeffs
#print axioms HigherSummandRecursion.map_s3Polynomial
#print axioms HigherSummandRecursion.s3Polynomial_coeff
#print axioms HigherSummandRecursion.s3Polynomial_eval
#print axioms HigherSummandRecursion.s3_swap_first
#print axioms HigherSummandRecursion.s3_swap_last
#print axioms HigherSummandRecursion.map_s3Tensor
#print axioms HigherSummandRecursion.s3Tensor_symm
#print axioms HigherSummandRecursion.interchangeQw_s3Tensor
#print axioms HigherSummandRecursion.interchangeQz_s3Tensor
#print axioms HigherSummandRecursion.summationPolynomial_succ_source
#print axioms HigherSummandRecursion.map_summationPolynomial
#print axioms HigherSummandRecursion.summationPolynomial_congr_prefix
#print axioms HigherSummandRecursion.summationPolynomial_degree
#print axioms HigherSummandRecursion.summationPolynomial_reconstruct
#print axioms HigherSummandRecursion.summationPolynomial_C_eval_X
#print axioms HigherSummandRecursion.summationValue_zero
#print axioms HigherSummandRecursion.map_summationValue
#print axioms HigherSummandRecursion.summationValue_congr_prefix
#print axioms HigherSummandRecursion.summationValue_succ_source
#print axioms HigherSummandRecursion.summationValue_update_C_X
