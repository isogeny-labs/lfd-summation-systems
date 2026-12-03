import ICFallDegrees.DifferentialWronskianCofactors
import ICFallDegrees.DifferentialValuation
import ICFallDegrees.GrowthEllipticDerivationInfinity
import ICFallDegrees.GrowthEllipticDerivationLocal
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
# Local valuation bounds for normalized Wronskians

A valuation bounds a determinant by the product of uniform row bounds.
Applying this to the existing normalized Wronskian gives the exact sum of
derivative orders as a local pole budget. Concrete infinity and finite-point
instances use the actual unscaled elliptic derivation. No global height
or common pole divisor is assumed or constructed here.
-/

noncomputable section

open scoped BigOperators Multiplicative

namespace DifferentialWronskianValuation

section Determinant

variable {R Γ₀ : Type*} [CommRing R] [LinearOrderedCommGroupWithZero Γ₀]

theorem valuation_int_unit_smul (v : Valuation R Γ₀) (u : ℤˣ) (x : R) :
    v (u • x) = v x := by
  rcases Int.units_eq_one_or u with h | h <;> simp [h, Units.smul_def]

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- An ultrametric determinant bound uses a row product, with no factorial factor. -/
theorem valuation_det_le_row_prod (v : Valuation R Γ₀) (M : Matrix ι ι R)
    (b : ι → Γ₀) (h : ∀ i j, v (M i j) ≤ b i) :
    v M.det ≤ ∏ i, b i := by
  classical
  rw [Matrix.det_apply]
  apply v.map_sum_le
  intro σ hσ
  rw [valuation_int_unit_smul, map_prod]
  calc
    (∏ i, v (M (σ i) i)) ≤ ∏ i, b (σ i) :=
      Finset.prod_le_prod' fun i _ => h (σ i) i
    _ = ∏ i, b i := Equiv.prod_comp σ b

end Determinant

section ExponentialProduct

variable {ι : Type*} [Fintype ι]

theorem prod_exp_eq_exp_sum (w : ι → ℤ) :
    (∏ i, (↑(Multiplicative.ofAdd (w i)) : ℤₘ₀)) =
      ↑(Multiplicative.ofAdd (∑ i, w i)) := by
  change (∏ i, (WithZero.coeMonoidHom : Multiplicative ℤ →* ℤₘ₀)
      (Multiplicative.ofAdd (w i))) =
    (WithZero.coeMonoidHom : Multiplicative ℤ →* ℤₘ₀)
      (Multiplicative.ofAdd (∑ i, w i))
  rw [← map_prod, ← ofAdd_sum]

end ExponentialProduct

section NormalizedMatrix

open DifferentialWronskian

variable {K F : Type*} [CommRing K] [Field F] [Algebra K F]

/-- Nonzero differential-constant column factors cancel from the exact normalized matrix. -/
theorem normalizedMatrix_const_mul (D : Derivation K F F) {n : ℕ} (f c : Fin n → F)
    (hc : ∀ j, D (c j) = 0) (hc0 : ∀ j, c j ≠ 0) :
    normalizedMatrix D (fun j => c j*f j) = normalizedMatrix D f := by
  funext i j
  change ((D : F → F)^[i.val]) (c j*f j) / (c j*f j) =
    ((D : F → F)^[i.val]) (f j) / f j
  rw [iterate_const_mul D (c j) (hc j) i.val (f j)]
  exact mul_div_mul_left _ _ (hc0 j)

section ArbitraryValueGroup

variable {Γ₀ : Type*} [LinearOrderedCommGroupWithZero Γ₀]

theorem normalized_det_le_of_row_bounds (D : Derivation K F F) (v : Valuation F Γ₀)
    {n : ℕ} (f : Fin n → F) (b : Fin n → Γ₀)
    (h : ∀ i j, v (((D : F → F)^[i.val]) (f j) / f j) ≤ b i) :
    v (normalizedMatrix D f).det ≤ ∏ i, b i :=
  valuation_det_le_row_prod v (normalizedMatrix D f) b h

/-- At a regular place, a valuation-unit family has an integral normalized determinant. -/
theorem normalized_det_le_one (D : Derivation K F F) (v : Valuation F Γ₀)
    (hregular : ∀ x : F, v x ≤ 1 → v (D x) ≤ 1)
    {n : ℕ} (f : Fin n → F) (hf : ∀ j, v (f j) = 1) :
    v (normalizedMatrix D f).det ≤ 1 := by
  have h := normalized_det_le_of_row_bounds D v f (fun _ => 1) (fun i j =>
    DifferentialValuation.normalized_iterate_le_one D v hregular (f j) (hf j) i.val)
  simpa only [Finset.prod_const_one] using h

/-- Coefficient poles do not enter the normalized determinant's unit-family support bound. -/
theorem normalized_const_mul_det_le_one (D : Derivation K F F) (v : Valuation F Γ₀)
    (hregular : ∀ x : F, v x ≤ 1 → v (D x) ≤ 1)
    {n : ℕ} (f c : Fin n → F) (hc : ∀ j, D (c j) = 0)
    (hc0 : ∀ j, c j ≠ 0) (hf : ∀ j, v (f j) = 1) :
    v (normalizedMatrix D (fun j => c j*f j)).det ≤ 1 := by
  rw [normalizedMatrix_const_mul D f c hc hc0]
  exact normalized_det_le_one D v hregular f hf

end ArbitraryValueGroup

/-- Exact exponential row-sum bound, including the empty normalized matrix. -/
theorem normalized_det_le_exp_sum (D : Derivation K F F) (v : Valuation F ℤₘ₀)
    {n : ℕ} (f : Fin n → F)
    (h : ∀ (i j : Fin n), v (((D : F → F)^[i.val]) (f j) / f j) ≤
      (↑(Multiplicative.ofAdd (i.val:ℤ)) : ℤₘ₀)) :
    v (normalizedMatrix D f).det ≤
      ↑(Multiplicative.ofAdd (∑ i : Fin n, (i.val:ℤ))) := by
  calc
    _ ≤ ∏ i : Fin n, (↑(Multiplicative.ofAdd (i.val:ℤ)) : ℤₘ₀) :=
      normalized_det_le_of_row_bounds D v f _ h
    _ = _ := prod_exp_eq_exp_sum _

/-- N33's regular discrete-valuation law gives the common normalized-Wronskian row budget. -/
theorem normalized_det_le (D : Derivation K F F) (v : Valuation F ℤₘ₀)
    (hregular : ∀ x : F, v x ≤ 1 → v (D x) ≤ 1)
    (π : F) (hπ : v π = ↑(Multiplicative.ofAdd (-1:ℤ)))
    {n : ℕ} (f : Fin n → F) :
    v (normalizedMatrix D f).det ≤
      ↑(Multiplicative.ofAdd (∑ i : Fin n, (i.val:ℤ))) :=
  normalized_det_le_exp_sum D v f (fun i j =>
    DifferentialValuation.normalized_iterate_le v D hregular π hπ (f j) i.val)

end NormalizedMatrix

section ActualEllipticField

open DifferentialWronskian
open ICFallDegrees.GrowthSecant ICFallDegrees.GrowthNonTorsionInfinity
  ICFallDegrees.GrowthNonTorsionInfinitySecant ICFallDegrees.GrowthEllipticDerivation
  ICFallDegrees.GrowthEllipticDerivationInfinity ICFallDegrees.GrowthEllipticDerivationLocal
  ICFallDegrees.GrowthNonTorsionTargetValuation ICFallDegrees.GrowthEllipticBranchLocal

variable {K : Type*} [Field K]

/-- Infinity uses the actual N31 iterate bound directly, without a regularity premise. -/
theorem infinity_normalized_iterate_le (a b : K) (f : (shortCurve a b).FunctionField)
    (n : ℕ) :
    infinityValuation (shortCurve a b) (((fieldDerivation a b)^[n] f)/f) ≤
      ↑(Multiplicative.ofAdd (n:ℤ)) := by
  by_cases hf : f = 0
  · simp [hf]
  rw [Valuation.map_div, div_le_iff₀ ((infinityValuation (shortCurve a b)).pos_iff.mpr hf)]
  exact infinityValuation_iterate_fieldDerivation_le a b n f

theorem infinity_normalized_det_le (a b : K) {n : ℕ}
    (f : Fin n → (shortCurve a b).FunctionField) :
    infinityValuation (shortCurve a b) (normalizedMatrix (fieldDerivation a b) f).det ≤
      ↑(Multiplicative.ofAdd (∑ i : Fin n, (i.val:ℤ))) :=
  normalized_det_le_exp_sum (fieldDerivation a b) (infinityValuation (shortCurve a b)) f
    (fun i j => infinity_normalized_iterate_le a b (f j) i.val)

theorem target_normalized_det_le (a b t Y : K) (hR : (shortCurve a b).Equation t Y)
    (hns : (shortCurve a b).Nonsingular t Y) (hY : Y ≠ (shortCurve a b).negY t Y)
    {n : ℕ} (f : Fin n → (shortCurve a b).FunctionField) :
    targetValuation (shortCurve a b) t Y hR hns hY
        (normalizedMatrix (fieldDerivation a b) f).det ≤
      ↑(Multiplicative.ofAdd (∑ i : Fin n, (i.val:ℤ))) :=
  normalized_det_le (fieldDerivation a b) (targetValuation (shortCurve a b) t Y hR hns hY)
    (targetValuation_regular a b t Y hR hns hY)
    (fieldX (shortCurve a b)-constants (shortCurve a b) t)
    (targetValuation_parameter (shortCurve a b) t Y hR hns hY) f

theorem target_normalized_det_le_one (a b t Y : K) (hR : (shortCurve a b).Equation t Y)
    (hns : (shortCurve a b).Nonsingular t Y) (hY : Y ≠ (shortCurve a b).negY t Y)
    {n : ℕ} (f : Fin n → (shortCurve a b).FunctionField)
    (hf : ∀ j, targetValuation (shortCurve a b) t Y hR hns hY (f j) = 1) :
    targetValuation (shortCurve a b) t Y hR hns hY
      (normalizedMatrix (fieldDerivation a b) f).det ≤ 1 :=
  normalized_det_le_one (fieldDerivation a b)
    (targetValuation (shortCurve a b) t Y hR hns hY)
    (targetValuation_regular a b t Y hR hns hY) f hf

theorem branch_normalized_det_le (a b t : K) (hroot : cubic a b t = 0)
    (hder : 3*t^2+a ≠ 0) {n : ℕ} (f : Fin n → (shortCurve a b).FunctionField) :
    branchValuation a b t hroot hder (normalizedMatrix (fieldDerivation a b) f).det ≤
      ↑(Multiplicative.ofAdd (∑ i : Fin n, (i.val:ℤ))) :=
  normalized_det_le (fieldDerivation a b) (branchValuation a b t hroot hder)
    (branchValuation_regular a b t hroot hder)
    (fieldY (shortCurve a b)) (branchValuation_Y a b t hroot hder) f

theorem branch_normalized_det_le_one (a b t : K) (hroot : cubic a b t = 0)
    (hder : 3*t^2+a ≠ 0) {n : ℕ} (f : Fin n → (shortCurve a b).FunctionField)
    (hf : ∀ j, branchValuation a b t hroot hder (f j) = 1) :
    branchValuation a b t hroot hder (normalizedMatrix (fieldDerivation a b) f).det ≤ 1 :=
  normalized_det_le_one (fieldDerivation a b) (branchValuation a b t hroot hder)
    (branchValuation_regular a b t hroot hder) f hf

end ActualEllipticField

end DifferentialWronskianValuation

#print axioms DifferentialWronskianValuation.valuation_int_unit_smul
#print axioms DifferentialWronskianValuation.valuation_det_le_row_prod
#print axioms DifferentialWronskianValuation.prod_exp_eq_exp_sum
#print axioms DifferentialWronskianValuation.normalizedMatrix_const_mul
#print axioms DifferentialWronskianValuation.normalized_det_le_of_row_bounds
#print axioms DifferentialWronskianValuation.normalized_det_le_one
#print axioms DifferentialWronskianValuation.normalized_const_mul_det_le_one
#print axioms DifferentialWronskianValuation.normalized_det_le_exp_sum
#print axioms DifferentialWronskianValuation.normalized_det_le
#print axioms DifferentialWronskianValuation.infinity_normalized_iterate_le
#print axioms DifferentialWronskianValuation.infinity_normalized_det_le
#print axioms DifferentialWronskianValuation.target_normalized_det_le
#print axioms DifferentialWronskianValuation.target_normalized_det_le_one
#print axioms DifferentialWronskianValuation.branch_normalized_det_le
#print axioms DifferentialWronskianValuation.branch_normalized_det_le_one
