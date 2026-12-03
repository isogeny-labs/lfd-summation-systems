import ICFallDegrees.GrowthEllipticConjugationValuation
import ICFallDegrees.PolynomialValuationMultiplicity

/-!
# Exact coordinate norm-fiber identities

The norm polynomial is the actual Algebra.norm over K[X]. Its root
multiplicity gives the product over the two nonbranch points and the
single branch-point value. No global product formula is assumed.
-/

noncomputable section

namespace ICFallDegrees.GrowthEllipticNormFiber

open Polynomial WeierstrassCurve.Affine
open GrowthSecant GrowthNonTorsionInfinity GrowthNonTorsionInfinitySecant
open GrowthNonTorsionTargetLocal GrowthNonTorsionTargetSecant GrowthEllipticBranchLocal
open GrowthEllipticConjugationValuation PolynomialValuationMultiplicity WeierstrassConjugation
open Multiplicative

variable {K : Type*} [Field K]

theorem finitePointValuation_coordinate_le_one (a b t Y : K)
    (hns : (shortCurve a b).Nonsingular t Y) (h2 : (2 : K) ≠ 0)
    (u : (shortCurve a b).CoordinateRing) :
    finitePointValuation a b t Y hns h2
      (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u) ≤ 1 := by
  simpa only [← IsScalarTower.algebraMap_apply] using
    (finitePointValuation_integers a b t Y hns h2).map_le_one
      (algebraMap (shortCurve a b).CoordinateRing (PointLocalRing (shortCurve a b) t Y hns.1) u)

theorem finitePointValuation_polynomial_of_ne_zero (a b t Y : K)
    (hns : (shortCurve a b).Nonsingular t Y) (h2 : (2 : K) ≠ 0) (hY : Y ≠ 0)
    (p : K[X]) (hp : p ≠ 0) :
    finitePointValuation a b t Y hns h2
      (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField
        (algebraMap K[X] (shortCurve a b).CoordinateRing p)) =
      ↑(ofAdd (-(p.rootMultiplicity t : ℤ))) := by
  rw [finitePointValuation_eq_target a b t Y hns h2 (target_not_neg a b t Y h2 hY)]
  exact targetValuation_polynomial (shortCurve a b) t Y hns.1 hns _ p hp

theorem finitePointValuation_polynomial_of_zero (a b t : K)
    (hns : (shortCurve a b).Nonsingular t 0) (h2 : (2 : K) ≠ 0)
    (p : K[X]) (hp : p ≠ 0) :
    finitePointValuation a b t 0 hns h2
      (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField
        (algebraMap K[X] (shortCurve a b).CoordinateRing p)) =
      ↑(ofAdd (-2*(p.rootMultiplicity t : ℤ))) := by
  have hroot : cubic a b t = 0 := by
    have h := (equation_iff t (0 : K)).mp hns.1
    simpa [shortCurve, cubic] using h.symm
  have hder : 3*t^2+a ≠ 0 := by
    have h := (nonsingular_iff t (0 : K)).mp hns
    have hd : (0 : K) ≠ 3*t^2+a := by simpa [shortCurve] using h.2
    exact hd.symm
  rw [finitePointValuation_eq_branch a b t hns h2 hroot hder]
  exact branchValuation_polynomial a b t hroot hder p hp

/-- Exact norm product for the actual coordinate element at conjugate points. -/
theorem norm_product (a b t Y : K) (hns : (shortCurve a b).Nonsingular t Y)
    (h2 : (2 : K) ≠ 0) (u : (shortCurve a b).CoordinateRing) :
    finitePointValuation a b t Y hns h2
        (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u) *
      finitePointValuation a b t (-Y) (short_nonsingular_neg a b t Y hns) h2
        (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u) =
      finitePointValuation a b t Y hns h2
        (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField
          (algebraMap K[X] (shortCurve a b).CoordinateRing (Algebra.norm K[X] u))) := by
  let W := shortCurve a b
  let ι := algebraMap W.CoordinateRing W.FunctionField
  let v := finitePointValuation a b t Y hns h2
  calc
    _ = v (ι u) * v (fieldConjugation W (ι u)) := by
      rw [finitePointValuation_conjugation]
    _ = v (ι u * fieldConjugation W (ι u)) := (map_mul v _ _).symm
    _ = v (ι (u * coordinateConjugation W u)) := by
      rw [fieldConjugation_map]
      exact congrArg v (map_mul ι u (coordinateConjugation W u)).symm
    _ = _ := congrArg (fun z : W.CoordinateRing => v (ι z)) (mul_coordinateConjugation W u)

theorem norm_fiber_nonbranch (a b t Y : K) (hns : (shortCurve a b).Nonsingular t Y)
    (h2 : (2 : K) ≠ 0) (hY : Y ≠ 0) (u : (shortCurve a b).CoordinateRing) (hu : u ≠ 0) :
    finitePointValuation a b t Y hns h2
        (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u) *
      finitePointValuation a b t (-Y) (short_nonsingular_neg a b t Y hns) h2
        (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u) =
      ↑(ofAdd (-((Algebra.norm K[X] u).rootMultiplicity t : ℤ))) := by
  rw [norm_product]
  exact finitePointValuation_polynomial_of_ne_zero a b t Y hns h2 hY _
    ((Algebra.norm_ne_zero_iff_of_basis (CoordinateRing.basis (shortCurve a b))).2 hu)

theorem norm_fiber_branch (a b t : K) (hns : (shortCurve a b).Nonsingular t 0)
    (h2 : (2 : K) ≠ 0) (u : (shortCurve a b).CoordinateRing) (hu : u ≠ 0) :
    finitePointValuation a b t 0 hns h2
      (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u) =
      ↑(ofAdd (-((Algebra.norm K[X] u).rootMultiplicity t : ℤ))) := by
  have h := norm_product a b t 0 hns h2 u
  simp only [neg_zero, ← pow_two] at h
  rw [finitePointValuation_polynomial_of_zero a b t hns h2 _
    ((Algebra.norm_ne_zero_iff_of_basis (CoordinateRing.basis (shortCurve a b))).2 hu)] at h
  apply (sq_eq_sq₀ (show (0 : ℤₘ₀) ≤ _ from bot_le)
    (show (0 : ℤₘ₀) ≤ _ from bot_le)).mp
  rw [h, ← WithZero.coe_pow, ← ofAdd_nsmul]
  congr 1
  change -2*((Algebra.norm K[X] u).rootMultiplicity t : ℤ) =
    (2 : ℕ) • (-((Algebra.norm K[X] u).rootMultiplicity t : ℤ))
  simp only [nsmul_eq_mul, Nat.cast_ofNat]
  ring

/-- A nonzero norm residue excludes every actual finite valuation over that abscissa from support. -/
theorem finitePointValuation_norm_eval_ne_zero (a b t Y : K)
    (hns : (shortCurve a b).Nonsingular t Y) (h2 : (2 : K) ≠ 0)
    (u : (shortCurve a b).CoordinateRing) (hn : (Algebra.norm K[X] u).eval t ≠ 0) :
    finitePointValuation a b t Y hns h2
      (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u) = 1 := by
  have hnval := finitePointValuation_unit a b t Y hns h2
    (algebraMap K[X] (shortCurve a b).CoordinateRing (Algebra.norm K[X] u))
    (by rw [pointEval_polynomial]; exact hn)
  have hprod := (norm_product a b t Y hns h2 u).trans hnval
  apply le_antisymm (finitePointValuation_coordinate_le_one a b t Y hns h2 u)
  calc
    (1 : ℤₘ₀) = _ := hprod.symm
    _ ≤ finitePointValuation a b t Y hns h2
        (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u) * 1 :=
      mul_le_mul_left' (finitePointValuation_coordinate_le_one a b t (-Y)
        (short_nonsingular_neg a b t Y hns) h2 u) _
    _ = _ := mul_one _

theorem finitePointValuation_ne_one_implies_norm_root (a b t Y : K)
    (hns : (shortCurve a b).Nonsingular t Y) (h2 : (2 : K) ≠ 0)
    (u : (shortCurve a b).CoordinateRing)
    (hu : finitePointValuation a b t Y hns h2
      (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u) ≠ 1) :
    (Algebra.norm K[X] u).eval t = 0 := by
  by_contra hn
  exact hu (finitePointValuation_norm_eval_ne_zero a b t Y hns h2 u hn)

end ICFallDegrees.GrowthEllipticNormFiber

#print axioms ICFallDegrees.GrowthEllipticNormFiber.finitePointValuation_coordinate_le_one
#print axioms ICFallDegrees.GrowthEllipticNormFiber.finitePointValuation_polynomial_of_ne_zero
#print axioms ICFallDegrees.GrowthEllipticNormFiber.finitePointValuation_polynomial_of_zero
#print axioms ICFallDegrees.GrowthEllipticNormFiber.norm_product
#print axioms ICFallDegrees.GrowthEllipticNormFiber.norm_fiber_nonbranch
#print axioms ICFallDegrees.GrowthEllipticNormFiber.norm_fiber_branch
#print axioms ICFallDegrees.GrowthEllipticNormFiber.finitePointValuation_norm_eval_ne_zero
#print axioms ICFallDegrees.GrowthEllipticNormFiber.finitePointValuation_ne_one_implies_norm_root
