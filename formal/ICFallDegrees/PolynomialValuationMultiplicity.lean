import ICFallDegrees.GrowthEllipticBranchLocal
import ICFallDegrees.GrowthNonTorsionTargetValuation
import Mathlib.Algebra.Polynomial.Div

/-!
# Polynomial multiplicities at the actual curve places

An exact root-power factorization determines the polynomial valuation.
The standard nonbranch and branch valuations then give ramification
factors one and two. No global product formula is assumed.
-/

namespace ICFallDegrees.PolynomialValuationMultiplicity

open Polynomial WeierstrassCurve.Affine
open GrowthSecant GrowthNonTorsionInfinity GrowthNonTorsionInfinitySecant
open GrowthNonTorsionTargetLocal GrowthNonTorsionTargetValuation GrowthEllipticBranchLocal
open Multiplicative

/-- Apply the existing exact polynomial root factorization to a residue-compatible valuation. -/
theorem valuation_polynomial_of_residue {K F Γ₀ : Type*} [Field K] [Field F]
    [LinearOrderedCommGroupWithZero Γ₀] (φ : K[X] →+* F) (v : Valuation F Γ₀)
    (t : K) (hunit : ∀ q : K[X], q.eval t ≠ 0 → v (φ q) = 1)
    (p : K[X]) (hp : p ≠ 0) :
    v (φ p) = (v (φ (X - C t))) ^ p.rootMultiplicity t := by
  obtain ⟨q, hfactor, hq⟩ := p.exists_eq_pow_rootMultiplicity_mul_and_not_dvd hp t
  have hqeval : q.eval t ≠ 0 := by
    intro hzero
    exact hq (Polynomial.dvd_iff_isRoot.mpr hzero)
  calc
    v (φ p) = v (φ ((X - C t) ^ p.rootMultiplicity t * q)) :=
      congrArg (fun z => v (φ z)) hfactor
    _ = (v (φ (X - C t))) ^ p.rootMultiplicity t := by
      rw [map_mul, map_pow, map_mul, map_pow, hunit q hqeval, mul_one]

variable {K : Type*} [Field K]

/-- The polynomial part of the standard coordinate ring evaluates by the existing residue map. -/
theorem pointEval_polynomial (W : WeierstrassCurve.Affine K) (t Y : K)
    (hR : W.Equation t Y) (p : K[X]) :
    pointEval W t Y hR (algebraMap K[X] W.CoordinateRing p) = p.eval t :=
  AdjoinRoot.lift_of _

/-- Polynomial multiplicity at an actual nonbranch point has ramification factor one. -/
theorem targetValuation_polynomial (W : WeierstrassCurve.Affine K) (t Y : K)
    (hR : W.Equation t Y) (hns : W.Nonsingular t Y) (hY : Y ≠ W.negY t Y)
    (p : K[X]) (hp : p ≠ 0) :
    targetValuation W t Y hR hns hY
        (algebraMap W.CoordinateRing W.FunctionField (algebraMap K[X] W.CoordinateRing p)) =
      ↑(ofAdd (-(p.rootMultiplicity t : ℤ))) := by
  let φ : K[X] →+* W.FunctionField :=
    (algebraMap W.CoordinateRing W.FunctionField).comp (algebraMap K[X] W.CoordinateRing)
  have hlinear : φ (X - C t) = fieldX W - constants W t := by
    simp only [φ, RingHom.comp_apply, map_sub]
    rfl
  have hunit : ∀ q : K[X], q.eval t ≠ 0 → targetValuation W t Y hR hns hY (φ q) = 1 := by
    intro q hq
    apply targetValuation_unit W t Y hR hns hY
    change pointEval W t Y hR (algebraMap K[X] W.CoordinateRing q) ≠ 0
    rw [pointEval_polynomial]
    exact hq
  have h := valuation_polynomial_of_residue φ (targetValuation W t Y hR hns hY) t hunit p hp
  rw [hlinear, targetValuation_parameter, ← WithZero.coe_pow, ← ofAdd_nsmul] at h
  simpa only [nsmul_eq_mul, mul_neg, mul_one] using h

/-- Polynomial multiplicity at an actual branch point has ramification factor two. -/
theorem branchValuation_polynomial (a b t : K) (hroot : cubic a b t = 0)
    (hder : 3 * t ^ 2 + a ≠ 0) (p : K[X]) (hp : p ≠ 0) :
    branchValuation a b t hroot hder
        (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField
          (algebraMap K[X] (shortCurve a b).CoordinateRing p)) =
      ↑(ofAdd (-2 * (p.rootMultiplicity t : ℤ))) := by
  let W := shortCurve a b
  let φ : K[X] →+* W.FunctionField :=
    (algebraMap W.CoordinateRing W.FunctionField).comp (algebraMap K[X] W.CoordinateRing)
  have hlinear : φ (X - C t) = fieldX W - constants W t := by
    simp only [φ, RingHom.comp_apply, map_sub]
    rfl
  have hunit : ∀ q : K[X], q.eval t ≠ 0 → branchValuation a b t hroot hder (φ q) = 1 := by
    intro q hq
    apply branchValuation_unit a b t hroot hder
    change pointEval (shortCurve a b) t 0 (branchEquation a b t hroot)
      (algebraMap K[X] (shortCurve a b).CoordinateRing q) ≠ 0
    rw [pointEval_polynomial]
    exact hq
  have h := valuation_polynomial_of_residue φ (branchValuation a b t hroot hder) t hunit p hp
  rw [hlinear, branchValuation_X_sub, ← WithZero.coe_pow, ← ofAdd_nsmul] at h
  simpa only [nsmul_eq_mul, mul_neg, neg_mul, mul_comm] using h

end ICFallDegrees.PolynomialValuationMultiplicity

#print axioms ICFallDegrees.PolynomialValuationMultiplicity.valuation_polynomial_of_residue
#print axioms ICFallDegrees.PolynomialValuationMultiplicity.pointEval_polynomial
#print axioms ICFallDegrees.PolynomialValuationMultiplicity.targetValuation_polynomial
#print axioms ICFallDegrees.PolynomialValuationMultiplicity.branchValuation_polynomial
