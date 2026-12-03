import ICFallDegrees.GrowthEllipticPlaces
import ICFallDegrees.FiniteCofactorHeight

/-!
# Actual function-field finite support and product formula

The coordinate product formula extends to actual nonzero fractions.
The exact support filters the proved finite enclosure by value different
from one. Integer exponents are recovered from the existing unit value;
positive exponents denote poles. No global product or divisor model is
assumed in the actual-field endpoints.
-/

noncomputable section

open scoped BigOperators Multiplicative

namespace ICFallDegrees.GrowthEllipticProductFormula

open Polynomial WeierstrassCurve.Affine
open GrowthNonTorsionInfinitySecant GrowthEllipticPlaces

section Exponents

variable {F : Type*} [Field F]

/-- The existing valuation on field units, with the adjoined zero removed. -/
def unitValue (v : Valuation F ℤₘ₀) : Fˣ →* Multiplicative ℤ :=
  WithZero.unitsWithZeroEquiv.toMonoidHom.comp (Units.map (v : F →* ℤₘ₀))

theorem coe_unitValue (v : Valuation F ℤₘ₀) (u : Fˣ) :
    (↑(unitValue v u) : ℤₘ₀) = v (u : F) :=
  WithZero.coe_unitsWithZeroEquiv_eq_units_val (Units.map (v : F →* ℤₘ₀) u)

/-- A total exponent convention; logarithmic laws below retain nonzero hypotheses. -/
def valuationExponent (v : Valuation F ℤₘ₀) (f : F) : ℤ := by
  classical
  exact if hf : f = 0 then 0 else (unitValue v (Units.mk0 f hf)).toAdd

theorem valuation_eq_exp (v : Valuation F ℤₘ₀) (f : F) (hf : f ≠ 0) :
    v f = (↑(Multiplicative.ofAdd (valuationExponent v f)) : ℤₘ₀) := by
  classical
  rw [valuationExponent, dif_neg hf]
  exact (coe_unitValue v (Units.mk0 f hf)).symm

theorem valuationExponent_eq_iff (v : Valuation F ℤₘ₀) (f : F) (hf : f ≠ 0)
    (n : ℤ) :
    valuationExponent v f = n ↔ v f = (↑(Multiplicative.ofAdd n) : ℤₘ₀) := by
  constructor
  · intro h
    simpa only [h] using valuation_eq_exp v f hf
  · intro h
    exact Multiplicative.ofAdd.injective
      (WithZero.coe_inj.mp ((valuation_eq_exp v f hf).symm.trans h))

theorem valuationExponent_le_iff (v : Valuation F ℤₘ₀) (f : F) (hf : f ≠ 0)
    (n : ℤ) :
    valuationExponent v f ≤ n ↔ v f ≤ (↑(Multiplicative.ofAdd n) : ℤₘ₀) := by
  rw [valuation_eq_exp v f hf, WithZero.coe_le_coe]
  rfl

theorem valuationExponent_mul (v : Valuation F ℤₘ₀) (f g : F)
    (hf : f ≠ 0) (hg : g ≠ 0) :
    valuationExponent v (f*g) = valuationExponent v f + valuationExponent v g := by
  apply (valuationExponent_eq_iff v (f*g) (mul_ne_zero hf hg) _).mpr
  rw [map_mul, valuation_eq_exp v f hf, valuation_eq_exp v g hg,
    ofAdd_add, WithZero.coe_mul]

theorem valuationExponent_div (v : Valuation F ℤₘ₀) (f g : F)
    (hf : f ≠ 0) (hg : g ≠ 0) :
    valuationExponent v (f/g) = valuationExponent v f - valuationExponent v g := by
  apply (valuationExponent_eq_iff v (f/g) (div_ne_zero hf hg) _).mpr
  rw [Valuation.map_div, valuation_eq_exp v f hf, valuation_eq_exp v g hg,
    ofAdd_sub, WithZero.coe_div]

theorem valuationExponent_pow (v : Valuation F ℤₘ₀) (f : F) (hf : f ≠ 0)
    (n : ℕ) : valuationExponent v (f^n) = (n : ℤ)*valuationExponent v f := by
  apply (valuationExponent_eq_iff v (f^n) (pow_ne_zero n hf) _).mpr
  rw [map_pow, valuation_eq_exp v f hf, ← WithZero.coe_pow, ← ofAdd_nsmul]
  simp only [nsmul_eq_mul]

end Exponents

variable {K : Type*} [Field K]

local instance (a b : K) : DecidableEq (shortCurve a b).Point := Classical.decEq _

/-- Integer exponent of the actual point value, with positive sign for poles. -/
def valueExponent (a b : K) (h2 : (2 : K) ≠ 0) (P : (shortCurve a b).Point)
    (f : (shortCurve a b).FunctionField) : ℤ :=
  valuationExponent (pointValuation a b h2 P) f

theorem pointValuation_eq_exp (a b : K) (h2 : (2 : K) ≠ 0)
    (P : (shortCurve a b).Point) (f : (shortCurve a b).FunctionField) (hf : f ≠ 0) :
    pointValuation a b h2 P f =
      (↑(Multiplicative.ofAdd (valueExponent a b h2 P f)) : ℤₘ₀) :=
  valuation_eq_exp (pointValuation a b h2 P) f hf

theorem valueExponent_eq_iff (a b : K) (h2 : (2 : K) ≠ 0)
    (P : (shortCurve a b).Point) (f : (shortCurve a b).FunctionField) (hf : f ≠ 0)
    (n : ℤ) : valueExponent a b h2 P f = n ↔
      pointValuation a b h2 P f = (↑(Multiplicative.ofAdd n) : ℤₘ₀) :=
  valuationExponent_eq_iff (pointValuation a b h2 P) f hf n

theorem valueExponent_eq_zero_iff (a b : K) (h2 : (2 : K) ≠ 0)
    (P : (shortCurve a b).Point) (f : (shortCurve a b).FunctionField) (hf : f ≠ 0) :
    valueExponent a b h2 P f = 0 ↔ pointValuation a b h2 P f = 1 := by
  simpa only [ofAdd_zero, WithZero.coe_one] using valueExponent_eq_iff a b h2 P f hf 0

theorem valueExponent_le_iff (a b : K) (h2 : (2 : K) ≠ 0)
    (P : (shortCurve a b).Point) (f : (shortCurve a b).FunctionField) (hf : f ≠ 0)
    (n : ℤ) : valueExponent a b h2 P f ≤ n ↔
      pointValuation a b h2 P f ≤ (↑(Multiplicative.ofAdd n) : ℤₘ₀) :=
  valuationExponent_le_iff (pointValuation a b h2 P) f hf n

theorem valueExponent_mul (a b : K) (h2 : (2 : K) ≠ 0) (P : (shortCurve a b).Point)
    (f g : (shortCurve a b).FunctionField) (hf : f ≠ 0) (hg : g ≠ 0) :
    valueExponent a b h2 P (f*g) = valueExponent a b h2 P f + valueExponent a b h2 P g :=
  valuationExponent_mul (pointValuation a b h2 P) f g hf hg

theorem valueExponent_div (a b : K) (h2 : (2 : K) ≠ 0) (P : (shortCurve a b).Point)
    (f g : (shortCurve a b).FunctionField) (hf : f ≠ 0) (hg : g ≠ 0) :
    valueExponent a b h2 P (f/g) = valueExponent a b h2 P f - valueExponent a b h2 P g :=
  valuationExponent_div (pointValuation a b h2 P) f g hf hg

theorem valueExponent_pow (a b : K) (h2 : (2 : K) ≠ 0) (P : (shortCurve a b).Point)
    (f : (shortCurve a b).FunctionField) (hf : f ≠ 0) (n : ℕ) :
    valueExponent a b h2 P (f^n) = (n : ℤ)*valueExponent a b h2 P f :=
  valuationExponent_pow (pointValuation a b h2 P) f hf n

theorem valueExponent_zero (a b : K) (h2 : (2 : K) ≠ 0) (P : (shortCurve a b).Point) :
    valueExponent a b h2 P 0 = 0 := by
  simp only [valueExponent, valuationExponent, dif_pos rfl]

theorem valueExponent_one (a b : K) (h2 : (2 : K) ≠ 0) (P : (shortCurve a b).Point) :
    valueExponent a b h2 P 1 = 0 :=
  (valueExponent_eq_zero_iff a b h2 P 1 one_ne_zero).mpr (map_one _)

private theorem exists_nonzero_fraction (a b : K) (f : (shortCurve a b).FunctionField)
    (hf : f ≠ 0) :
    ∃ u v : (shortCurve a b).CoordinateRing, u ≠ 0 ∧ v ≠ 0 ∧
      algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u /
        algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField v = f := by
  obtain ⟨u,v,hv,h⟩ := IsFractionRing.div_surjective (A := (shortCurve a b).CoordinateRing) f
  refine ⟨u,v,?_,(mem_nonZeroDivisors_iff_ne_zero.mp hv),h⟩
  intro hu
  apply hf
  simpa only [hu, map_zero, zero_div] using h.symm

/-- A finite union of the actual numerator and denominator coordinate enclosures. -/
def fractionEnclosure (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (u v : (shortCurve a b).CoordinateRing) : Finset (shortCurve a b).Point :=
  coordinateSupport a b hΔ u ∪ coordinateSupport a b hΔ v

theorem fractionEnclosure_unit_outside (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (u v : (shortCurve a b).CoordinateRing)
    (hu : u ≠ 0) (hv : v ≠ 0) (P : (shortCurve a b).Point)
    (hP : P ∉ fractionEnclosure a b hΔ u v) :
    pointValuation a b h2 P
      (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u /
        algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField v) = 1 := by
  have hPu : P ∉ coordinateSupport a b hΔ u := fun h =>
    hP (Finset.mem_union_left _ h)
  have hPv : P ∉ coordinateSupport a b hΔ v := fun h =>
    hP (Finset.mem_union_right _ h)
  rw [Valuation.map_div,
    pointValuation_coordinate_eq_one_of_not_mem a b hΔ h2 u hu P hPu,
    pointValuation_coordinate_eq_one_of_not_mem a b hΔ h2 v hv P hPv,
    one_div_one]

theorem exists_finite_unit_enclosure (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (f : (shortCurve a b).FunctionField) (hf : f ≠ 0) :
    ∃ S : Finset (shortCurve a b).Point,
      ∀ P, P ∉ S → pointValuation a b h2 P f = 1 := by
  obtain ⟨u,v,hu,hv,h⟩ := exists_nonzero_fraction a b f hf
  refine ⟨fractionEnclosure a b hΔ u v, fun P hP => ?_⟩
  rw [← h]
  exact fractionEnclosure_unit_outside a b hΔ h2 u v hu hv P hP

/-- Exact nonunit support for nonzero functions; the zero convention is empty. -/
def functionSupport (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0) (h2 : (2 : K) ≠ 0)
    (f : (shortCurve a b).FunctionField) : Finset (shortCurve a b).Point := by
  classical
  exact if hf : f = 0 then ∅ else
    (Classical.choose (exists_finite_unit_enclosure a b hΔ h2 f hf)).filter
      (fun P => pointValuation a b h2 P f ≠ 1)

theorem mem_functionSupport (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (f : (shortCurve a b).FunctionField) (hf : f ≠ 0)
    (P : (shortCurve a b).Point) :
    P ∈ functionSupport a b hΔ h2 f ↔ pointValuation a b h2 P f ≠ 1 := by
  classical
  rw [functionSupport, dif_neg hf, Finset.mem_filter]
  constructor
  · exact And.right
  · intro h
    refine ⟨?_,h⟩
    by_contra hP
    exact h (Classical.choose_spec (exists_finite_unit_enclosure a b hΔ h2 f hf) P hP)

theorem pointValuation_eq_one_of_not_mem_functionSupport (a b : K)
    (hΔ : (shortCurve a b).Δ ≠ 0) (h2 : (2 : K) ≠ 0)
    (f : (shortCurve a b).FunctionField) (hf : f ≠ 0) (P : (shortCurve a b).Point)
    (hP : P ∉ functionSupport a b hΔ h2 f) : pointValuation a b h2 P f = 1 := by
  by_contra h
  exact hP ((mem_functionSupport a b hΔ h2 f hf P).mpr h)

theorem valueExponent_eq_zero_of_not_mem_functionSupport (a b : K)
    (hΔ : (shortCurve a b).Δ ≠ 0) (h2 : (2 : K) ≠ 0)
    (f : (shortCurve a b).FunctionField) (hf : f ≠ 0) (P : (shortCurve a b).Point)
    (hP : P ∉ functionSupport a b hΔ h2 f) : valueExponent a b h2 P f = 0 :=
  (valueExponent_eq_zero_iff a b h2 P f hf).mpr
    (pointValuation_eq_one_of_not_mem_functionSupport a b hΔ h2 f hf P hP)

theorem functionSupport_zero (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) : functionSupport a b hΔ h2 0 = ∅ := by
  simp only [functionSupport, dif_pos rfl]

theorem functionSupport_one (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) : functionSupport a b hΔ h2 1 = ∅ := by
  apply Finset.eq_empty_iff_forall_not_mem.mpr
  intro P hP
  exact ((mem_functionSupport a b hΔ h2 1 one_ne_zero P).mp hP) (map_one _)

section AlgebraicallyClosed

variable [IsAlgClosed K]

private theorem coordinate_product_of_support_subset (a b : K)
    (hΔ : (shortCurve a b).Δ ≠ 0) (h2 : (2 : K) ≠ 0)
    (u : (shortCurve a b).CoordinateRing) (hu : u ≠ 0)
    (T : Finset (shortCurve a b).Point) (hT : coordinateSupport a b hΔ u ⊆ T) :
    (∏ P ∈ T, pointValuation a b h2 P
      (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u)) = 1 := by
  calc
    _ = ∏ P ∈ coordinateSupport a b hΔ u, pointValuation a b h2 P
      (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u) :=
        (Finset.prod_subset hT (fun P _ hP =>
          pointValuation_coordinate_eq_one_of_not_mem a b hΔ h2 u hu P hP)).symm
    _ = 1 := coordinate_product_formula a b hΔ h2 u hu

/-- The actual fraction product follows by division of the two coordinate products. -/
theorem fractionEnclosure_product (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (u v : (shortCurve a b).CoordinateRing)
    (hu : u ≠ 0) (hv : v ≠ 0) :
    (∏ P ∈ fractionEnclosure a b hΔ u v, pointValuation a b h2 P
      (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u /
        algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField v)) = 1 := by
  simp_rw [Valuation.map_div]
  rw [Finset.prod_div_distrib,
    coordinate_product_of_support_subset a b hΔ h2 u hu _ Finset.subset_union_left,
    coordinate_product_of_support_subset a b hΔ h2 v hv _ Finset.subset_union_right,
    one_div_one]

/-- Product one on the exact finite support of every actual nonzero function. -/
theorem function_product_formula (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (f : (shortCurve a b).FunctionField) (hf : f ≠ 0) :
    (∏ P ∈ functionSupport a b hΔ h2 f, pointValuation a b h2 P f) = 1 := by
  obtain ⟨u,v,hu,hv,h⟩ := exists_nonzero_fraction a b f hf
  have hsub : functionSupport a b hΔ h2 f ⊆ fractionEnclosure a b hΔ u v := by
    intro P hP
    by_contra hn
    have hunit : pointValuation a b h2 P f = 1 := by
      rw [← h]
      exact fractionEnclosure_unit_outside a b hΔ h2 u v hu hv P hn
    exact ((mem_functionSupport a b hΔ h2 f hf P).mp hP) hunit
  calc
    _ = ∏ P ∈ fractionEnclosure a b hΔ u v, pointValuation a b h2 P f :=
      Finset.prod_subset hsub (fun P _ hP =>
        pointValuation_eq_one_of_not_mem_functionSupport a b hΔ h2 f hf P hP)
    _ = 1 := by
      rw [← h]
      exact fractionEnclosure_product a b hΔ h2 u v hu hv

/-- Any finite enclosure of the exact support has the same actual product one. -/
theorem function_product_of_support_subset (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (f : (shortCurve a b).FunctionField) (hf : f ≠ 0)
    (T : Finset (shortCurve a b).Point) (hT : functionSupport a b hΔ h2 f ⊆ T) :
    (∏ P ∈ T, pointValuation a b h2 P f) = 1 := by
  calc
    _ = ∏ P ∈ functionSupport a b hΔ h2 f, pointValuation a b h2 P f :=
      (Finset.prod_subset hT (fun P _ hP =>
        pointValuation_eq_one_of_not_mem_functionSupport a b hΔ h2 f hf P hP)).symm
    _ = 1 := function_product_formula a b hΔ h2 f hf

theorem sum_valueExponent_functionSupport (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (f : (shortCurve a b).FunctionField) (hf : f ≠ 0) :
    (∑ P ∈ functionSupport a b hΔ h2 f, valueExponent a b h2 P f) = 0 :=
  FiniteCofactorHeight.sum_eq_zero_of_valuation_product
    (functionSupport a b hΔ h2 f) (pointValuation a b h2) f (fun P => valueExponent a b h2 P f)
    (fun P _ => pointValuation_eq_exp a b h2 P f hf)
    (function_product_formula a b hΔ h2 f hf)

theorem sum_valueExponent_of_support_subset (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (f : (shortCurve a b).FunctionField) (hf : f ≠ 0)
    (T : Finset (shortCurve a b).Point) (hT : functionSupport a b hΔ h2 f ⊆ T) :
    (∑ P ∈ T, valueExponent a b h2 P f) = 0 :=
  FiniteCofactorHeight.sum_eq_zero_of_valuation_product
    T (pointValuation a b h2) f (fun P => valueExponent a b h2 P f)
    (fun P _ => pointValuation_eq_exp a b h2 P f hf)
    (function_product_of_support_subset a b hΔ h2 f hf T hT)

end AlgebraicallyClosed

end ICFallDegrees.GrowthEllipticProductFormula

#print axioms ICFallDegrees.GrowthEllipticProductFormula.coe_unitValue
#print axioms ICFallDegrees.GrowthEllipticProductFormula.valuation_eq_exp
#print axioms ICFallDegrees.GrowthEllipticProductFormula.valuationExponent_eq_iff
#print axioms ICFallDegrees.GrowthEllipticProductFormula.valuationExponent_le_iff
#print axioms ICFallDegrees.GrowthEllipticProductFormula.valuationExponent_mul
#print axioms ICFallDegrees.GrowthEllipticProductFormula.valuationExponent_div
#print axioms ICFallDegrees.GrowthEllipticProductFormula.valuationExponent_pow
#print axioms ICFallDegrees.GrowthEllipticProductFormula.pointValuation_eq_exp
#print axioms ICFallDegrees.GrowthEllipticProductFormula.valueExponent_eq_iff
#print axioms ICFallDegrees.GrowthEllipticProductFormula.valueExponent_eq_zero_iff
#print axioms ICFallDegrees.GrowthEllipticProductFormula.valueExponent_le_iff
#print axioms ICFallDegrees.GrowthEllipticProductFormula.valueExponent_mul
#print axioms ICFallDegrees.GrowthEllipticProductFormula.valueExponent_div
#print axioms ICFallDegrees.GrowthEllipticProductFormula.valueExponent_pow
#print axioms ICFallDegrees.GrowthEllipticProductFormula.valueExponent_zero
#print axioms ICFallDegrees.GrowthEllipticProductFormula.valueExponent_one
#print axioms ICFallDegrees.GrowthEllipticProductFormula.fractionEnclosure_unit_outside
#print axioms ICFallDegrees.GrowthEllipticProductFormula.exists_finite_unit_enclosure
#print axioms ICFallDegrees.GrowthEllipticProductFormula.mem_functionSupport
#print axioms ICFallDegrees.GrowthEllipticProductFormula.pointValuation_eq_one_of_not_mem_functionSupport
#print axioms ICFallDegrees.GrowthEllipticProductFormula.valueExponent_eq_zero_of_not_mem_functionSupport
#print axioms ICFallDegrees.GrowthEllipticProductFormula.functionSupport_zero
#print axioms ICFallDegrees.GrowthEllipticProductFormula.functionSupport_one
#print axioms ICFallDegrees.GrowthEllipticProductFormula.fractionEnclosure_product
#print axioms ICFallDegrees.GrowthEllipticProductFormula.function_product_formula
#print axioms ICFallDegrees.GrowthEllipticProductFormula.function_product_of_support_subset
#print axioms ICFallDegrees.GrowthEllipticProductFormula.sum_valueExponent_functionSupport
#print axioms ICFallDegrees.GrowthEllipticProductFormula.sum_valueExponent_of_support_subset
