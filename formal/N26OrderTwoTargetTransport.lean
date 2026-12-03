import ICFallDegrees.GrowthRationalMobius
import Mathlib.FieldTheory.Finite.Basic

/-!
# The curve equation and guards for the odd-stage target

The abscissa is the existing rationalZ, written in N21's numerator order.
The new ordinate identity is an algebraic statement on E_a, with no group-law
identification assumed. The E0 specialization uses exactly N25's guards.
-/

namespace HigherSummandTargetTransport

open ICFallDegrees.GrowthRationalCoordinates ICFallDegrees.GrowthRationalMobius

section Field

variable {K : Type*} [Field K]

/-- N21's target is literally the existing rational companion coordinate. -/
theorem source_target_eq_rationalZ (a t : K) :
    (t+a+2)/(t-1) = rationalZ a t := by
  unfold rationalZ
  congr 1
  ring

/-- The transported ordinate satisfies the same E_a equation, including degenerate a. -/
theorem order_two_curve_transport (a t y : K)
    (hcurve : y^2 = t^3 + a*t - 1 - a) (ht : t ≠ 1) :
    (-(a+3)*y/(t-1)^2)^2 =
      ((t+a+2)/(t-1))^3 + a*((t+a+2)/(t-1)) - 1 - a := by
  rw [div_pow, mul_pow, hcurve]
  field_simp [sub_ne_zero.mpr ht]
  ring

/-- The two abscissa exclusions are inherited from the existing Möbius-map laws. -/
theorem order_two_target_guards (a t y : K) (ht : t ≠ 1)
    (ha : a+3 ≠ 0) (hy : y ≠ 0) (hnum : t+a+2 ≠ 0) :
    (t+a+2)/(t-1) ≠ 0 ∧ (t+a+2)/(t-1) ≠ 1 ∧
      -(a+3)*y/(t-1)^2 ≠ 0 := by
  have hn : t+2+a ≠ 0 := by simpa only [add_right_comm t 2 a] using hnum
  refine ⟨?_, ?_, ?_⟩
  · rw [source_target_eq_rationalZ]
    exact rationalZ_ne_zero a t ht hn
  · rw [source_target_eq_rationalZ]
    exact rationalZ_ne_one a t ht ha
  · exact div_ne_zero (mul_ne_zero (neg_ne_zero.mpr ha) hy)
      (pow_ne_zero 2 (sub_ne_zero.mpr ht))

end Field

/-- N25's original E0 target yields a valid nonzero odd-stage E0 target. -/
theorem e0_target_transport_zmod (p : ℕ) [Fact p.Prime] (hp : 5 < p)
    (t y : ZMod p) (hcurve : y^2 = t^3 - 1)
    (hy : y ≠ 0) (ht : t ≠ 1) (htm2 : t ≠ -2) :
    (-3*y/(t-1)^2)^2 = ((t+2)/(t-1))^3 - 1 ∧
      (t+2)/(t-1) ≠ 0 ∧ (t+2)/(t-1) ≠ 1 ∧ -3*y/(t-1)^2 ≠ 0 := by
  have hthree : (3 : ZMod p) ≠ 0 := by
    intro hz
    have hdiv := (ZMod.natCast_zmod_eq_zero_iff_dvd 3 p).mp hz
    have hle := Nat.le_of_dvd (by decide : 0 < 3) hdiv
    omega
  have hc : y^2 = t^3 + (0 : ZMod p)*t - 1 - 0 := by simpa using hcurve
  have hnum : t+(0 : ZMod p)+2 ≠ 0 := by
    intro hz
    apply htm2
    linear_combination hz
  refine ⟨?_, ?_⟩
  · simpa only [zero_add, add_zero, zero_mul, sub_zero] using
      order_two_curve_transport 0 t y hc ht
  · simpa only [zero_add, add_zero] using
      order_two_target_guards 0 t y ht (by simpa using hthree) hy hnum

end HigherSummandTargetTransport

#print axioms HigherSummandTargetTransport.source_target_eq_rationalZ
#print axioms HigherSummandTargetTransport.order_two_curve_transport
#print axioms HigherSummandTargetTransport.order_two_target_guards
#print axioms HigherSummandTargetTransport.e0_target_transport_zmod
