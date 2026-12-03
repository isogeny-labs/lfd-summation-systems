import N12SummationRecursion
import Mathlib.Data.ZMod.Basic

/-!
# Nonvanishing of the literal S3 coefficient polynomial

Over a field of characteristic different from two, a zero S3 polynomial
forces the explicit singular parameter relations. A nonzero discriminant
therefore rules out the zero polynomial for every pair of coordinates.
This is polynomial nonvanishing, not nonvanishing at every field value.
-/

noncomputable section

open Polynomial

namespace HigherSummandRecursion

open HigherSummandPaddedProbe

section Field

variable {K : Type*} [Field K]

/-- The three literal S3 coefficients force singular parameters if all vanish.
Only the scalar two is cancelled; characteristic three remains permitted. -/
theorem s3Polynomial_eq_zero_forces_singular (a b x y : K)
    (two_ne : (2 : K) ≠ 0) (zero : s3Polynomial a b x y = 0) :
    x = y ∧ a = -3*x^2 ∧ b = 2*x^3 := by
  have hquadratic : (x-y)^2 = 0 := by
    have h := congrArg (fun p : K[X] => p.coeff 2) zero
    simpa [s3Polynomial_coeff, s3Coeffs, quadraticCoeffs] using h
  have hxy : x = y := by
    apply sub_eq_zero.mp
    have hmul : (x-y)*(x-y) = 0 := by simpa only [pow_two] using hquadratic
    rcases mul_eq_zero.mp hmul with h | h
    · exact h
    · exact h
  subst y
  have hlinear : -2*((x+x)*(x*x+a)+2*b) = 0 := by
    have h := congrArg (fun p : K[X] => p.coeff 1) zero
    simpa [s3Polynomial_coeff, s3Coeffs, quadraticCoeffs] using h
  have hconstant : (x*x-a)^2-4*b*(x+x) = 0 := by
    have h := congrArg (fun p : K[X] => p.coeff 0) zero
    simpa [s3Polynomial_coeff, s3Coeffs, quadraticCoeffs] using h
  have hcurve : x^3+a*x+b = 0 := by
    have hprod : ((2 : K)*2)*(x^3+a*x+b) = 0 := by
      calc
        ((2 : K)*2)*(x^3+a*x+b) = -(-2*((x+x)*(x*x+a)+2*b)) := by ring
        _ = 0 := by rw [hlinear, neg_zero]
    exact (mul_eq_zero.mp hprod).resolve_left (mul_ne_zero two_ne two_ne)
  have hsquare : (3*x^2+a)^2 = 0 := by
    calc
      (3*x^2+a)^2 = ((x*x-a)^2-4*b*(x+x)) + (8*x)*(x^3+a*x+b) := by ring
      _ = 0 := by rw [hconstant, hcurve, mul_zero, add_zero]
  have hderivative : 3*x^2+a = 0 := by
    have hmul : (3*x^2+a)*(3*x^2+a) = 0 := by simpa only [pow_two] using hsquare
    rcases mul_eq_zero.mp hmul with h | h
    · exact h
    · exact h
  have ha : a = -3*x^2 := by linear_combination hderivative
  have hb : b = 2*x^3 := by
    rw [ha] at hcurve
    linear_combination hcurve
  exact ⟨rfl, ha, hb⟩

/-- A nonzero discriminant prevents the literal S3 polynomial from vanishing. -/
theorem s3Polynomial_ne_zero (a b x y : K) (two_ne : (2 : K) ≠ 0)
    (disc : 4*a^3+27*b^2 ≠ 0) : s3Polynomial a b x y ≠ 0 := by
  intro zero
  obtain ⟨_, ha, hb⟩ := s3Polynomial_eq_zero_forces_singular a b x y two_ne zero
  apply disc
  rw [ha, hb]
  ring

end Field

/-- Nonzero discriminant alone does not suffice if characteristic two is allowed. -/
theorem characteristic_two_nonzero_disc_zero_s3 :
    s3Polynomial (0 : ZMod 2) 1 0 0 = 0 ∧
      (4*(0 : ZMod 2)^3+27*1^2) ≠ 0 := by
  have two_eq_zero : (2 : ZMod 2) = 0 := by decide
  have twentyseven_ne_zero : (27 : ZMod 2) ≠ 0 := by decide
  constructor
  · apply Polynomial.ext
    intro i
    simp [s3Polynomial_coeff, s3Coeffs, quadraticCoeffs, two_eq_zero]
  · simpa using twentyseven_ne_zero

end HigherSummandRecursion

#print axioms HigherSummandRecursion.s3Polynomial_eq_zero_forces_singular
#print axioms HigherSummandRecursion.s3Polynomial_ne_zero
#print axioms HigherSummandRecursion.characteristic_two_nonzero_disc_zero_s3
