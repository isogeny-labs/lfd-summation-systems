import ICFallDegrees.FiniteCofactorHeight
import ICFallDegrees.GrowthEllipticPlaces
import ICFallDegrees.HigherSummandFunctionField
import Mathlib.Algebra.BigOperators.Intervals

/-!
# Actual common-pole bounds for normalized monomial cofactors

All valuations, monomials, and derivatives below use the existing
standard function field and actual curve Point carrier. The local
adapters reuse proved regularity and uniformizers; the global assembly
will consume the separately proved coordinate support and fraction
product formula.
-/

noncomputable section

namespace ICFallDegrees.GrowthEllipticCofactorHeight

open Polynomial WeierstrassCurve.Affine
open GrowthSecant GrowthSpread GrowthNonTorsionInfinity GrowthNonTorsionInfinitySecant
open GrowthEllipticDerivation GrowthEllipticDerivationLocal GrowthEllipticConjugationValuation
open GrowthEllipticPlaces HigherSummandFunctionField DifferentialWronskian
open scoped BigOperators Multiplicative

variable {K : Type*} [Field K]

local instance (a b : K) : DecidableEq (shortCurve a b).Point := Classical.decEq _

/-- The exact sum of derivative orders in an n-column normalized Wronskian. -/
def rowBudget (n : ℕ) : ℤ := ∑ i : Fin n, (i.val : ℤ)

theorem rowBudget_nonneg (n : ℕ) : 0 ≤ rowBudget n :=
  Finset.sum_nonneg (fun i _ => Int.natCast_nonneg i.val)

theorem rowBudget_twice (n : ℕ) : 2 * rowBudget n = (n : ℤ) * ((n : ℤ) - 1) := by
  have hnat : (∑ i : Fin n, i.val) * 2 = n * (n - 1) := by
    simpa only [Finset.sum_range] using Finset.sum_range_id_mul_two n
  cases n with
  | zero => simp [rowBudget]
  | succ n =>
    have h : (∑ i : Fin (n + 1), (i.val : ℤ)) * 2 = ((n : ℤ) + 1) * n := by
      exact_mod_cast hnat
    dsimp only [rowBudget]
    push_cast
    nlinarith [h]

/-- Unified finite-point regularity comes directly from its actual local-ring image. -/
theorem finitePointValuation_regular (a b x y : K)
    (hns : (shortCurve a b).Nonsingular x y) (h2 : (2 : K) ≠ 0)
    (f : (shortCurve a b).FunctionField)
    (hf : finitePointValuation a b x y hns h2 f ≤ 1) :
    finitePointValuation a b x y hns h2 (fieldDerivation a b f) ≤ 1 :=
  valuation_regular_of_image (fieldDerivation a b)
    (finitePointValuation a b x y hns h2)
    (finitePointValuation_integers a b x y hns h2)
    (pointLocal_derivation_image a b x y hns.1) f hf

/-- The same row budget holds at every actual point, including infinity and branches. -/
theorem point_normalized_det_le (a b : K) (h2 : (2 : K) ≠ 0)
    (P : (shortCurve a b).Point) {n : ℕ} (f : Fin n → (shortCurve a b).FunctionField) :
    pointValuation a b h2 P (normalizedMatrix (fieldDerivation a b) f).det ≤
      ↑(Multiplicative.ofAdd (rowBudget n)) := by
  cases P with
  | zero => exact DifferentialWronskianValuation.infinity_normalized_det_le a b f
  | @some x y hns =>
    change finitePointValuation a b x y hns h2
      (normalizedMatrix (fieldDerivation a b) f).det ≤ _
    by_cases hy : y = 0
    · subst y
      exact DifferentialWronskianValuation.normalized_det_le (fieldDerivation a b)
        (finitePointValuation a b x 0 hns h2)
        (finitePointValuation_regular a b x 0 hns h2)
        (fieldY (shortCurve a b)) (finitePointValuation_Y a b x hns h2) f
    · exact DifferentialWronskianValuation.normalized_det_le (fieldDerivation a b)
        (finitePointValuation a b x y hns h2)
        (finitePointValuation_regular a b x y hns h2)
        (fieldX (shortCurve a b) - constants (shortCurve a b) x)
        (finitePointValuation_X_sub a b x y hns h2 hy) f

/-- At a finite actual point, a valuation-unit family has normalized determinant value at most one. -/
theorem point_normalized_det_le_one (a b : K) (h2 : (2 : K) ≠ 0)
    (P : (shortCurve a b).Point) (hP : P ≠ 0)
    {n : ℕ} (f : Fin n → (shortCurve a b).FunctionField)
    (hf : ∀ j, pointValuation a b h2 P (f j) = 1) :
    pointValuation a b h2 P (normalizedMatrix (fieldDerivation a b) f).det ≤ 1 := by
  cases P with
  | zero => exact False.elim (hP rfl)
  | @some x y hns =>
    exact DifferentialWronskianValuation.normalized_det_le_one (fieldDerivation a b)
      (finitePointValuation a b x y hns h2)
      (finitePointValuation_regular a b x y hns h2) f hf

theorem monomial_ne_zero (a b t Y : K) (ht : t ≠ 0) (e : Fin 2 →₀ ℕ) :
    mono (coordinates a b t Y) e ≠ 0 :=
  mul_ne_zero (pow_ne_zero _ (coordinates_ne_zero a b t Y ht 0))
    (pow_ne_zero _ (coordinates_ne_zero a b t Y ht 1))

theorem point_monomial_value_eq_one (a b t Y : K) (h2 : (2 : K) ≠ 0)
    (P : (shortCurve a b).Point)
    (hc : ∀ i, pointValuation a b h2 P (coordinates a b t Y i) = 1)
    (e : Fin 2 →₀ ℕ) :
    pointValuation a b h2 P (mono (coordinates a b t Y) e) = 1 := by
  simp only [mono, map_mul, map_pow, hc, one_pow, one_mul]

/-- A selected nonzero coefficient proves the replacement cofactor nonzero algebraically. -/
theorem normalized_replacement_ne_zero (a b t Y : K) (ht : t ≠ 0)
    {n : ℕ} (e : Fin n → (Fin 2 →₀ ℕ)) (enew : Fin 2 →₀ ℕ)
    (c : Fin n → (shortCurve a b).FunctionField) (i : Fin n)
    (hc : ∀ j, fieldDerivation a b (c j) = 0) (hci : c i ≠ 0)
    (hrel : mono (coordinates a b t Y) enew =
      ∑ j, c j * mono (coordinates a b t Y) (e j))
    (hW : (matrix (fieldDerivation a b)
      (fun j => mono (coordinates a b t Y) (e j))).det ≠ 0) :
    (normalizedMatrix (fieldDerivation a b)
      (Function.update (fun j => mono (coordinates a b t Y) (e j)) i
        (mono (coordinates a b t Y) enew))).det ≠ 0 := by
  rw [det_normalizedMatrix_update (fieldDerivation a b) _ c _ i
    (fun j => monomial_ne_zero a b t Y ht (e j))
    (monomial_ne_zero a b t Y ht enew) hc hrel]
  exact mul_ne_zero
    (div_ne_zero (mul_ne_zero hci (monomial_ne_zero a b t Y ht (e i)))
      (monomial_ne_zero a b t Y ht enew))
    (det_normalizedMatrix_ne_zero (fieldDerivation a b) _
      (fun j => monomial_ne_zero a b t Y ht (e j)) hW)

/-- A displayed finite support turns the actual local bounds into one common budget.
The final instance supplies this unit premise from the actual coordinate support. -/
theorem normalized_det_le_on_support (a b : K) (h2 : (2 : K) ≠ 0)
    (S : Finset (shortCurve a b).Point) (hzero : (0 : (shortCurve a b).Point) ∈ S)
    {n : ℕ} (f : Fin n → (shortCurve a b).FunctionField)
    (hunit : ∀ P, P ∉ S → ∀ j, pointValuation a b h2 P (f j) = 1)
    (P : (shortCurve a b).Point) :
    pointValuation a b h2 P (normalizedMatrix (fieldDerivation a b) f).det ≤
      ↑(Multiplicative.ofAdd (if P ∈ S then rowBudget n else 0)) := by
  by_cases hP : P ∈ S
  · rw [if_pos hP]
    exact point_normalized_det_le a b h2 P f
  · rw [if_neg hP, ofAdd_zero, WithZero.coe_one]
    have hP0 : P ≠ 0 := by
      rintro rfl
      exact hP hzero
    exact point_normalized_det_le_one a b h2 P hP0 f (hunit P hP)

end ICFallDegrees.GrowthEllipticCofactorHeight

#print axioms ICFallDegrees.GrowthEllipticCofactorHeight.rowBudget_nonneg
#print axioms ICFallDegrees.GrowthEllipticCofactorHeight.rowBudget_twice
#print axioms ICFallDegrees.GrowthEllipticCofactorHeight.finitePointValuation_regular
#print axioms ICFallDegrees.GrowthEllipticCofactorHeight.point_normalized_det_le
#print axioms ICFallDegrees.GrowthEllipticCofactorHeight.point_normalized_det_le_one
#print axioms ICFallDegrees.GrowthEllipticCofactorHeight.monomial_ne_zero
#print axioms ICFallDegrees.GrowthEllipticCofactorHeight.point_monomial_value_eq_one
#print axioms ICFallDegrees.GrowthEllipticCofactorHeight.normalized_replacement_ne_zero

#print axioms ICFallDegrees.GrowthEllipticCofactorHeight.normalized_det_le_on_support
