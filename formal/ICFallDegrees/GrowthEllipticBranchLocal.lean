import ICFallDegrees.HigherSummandFunctionField

/-!
# The actual local ring and valuation at a short-curve branch point

At (t,0), the nonzero x-partial makes x²+t*x+t²+a a local unit. Thus the
actual y-coordinate generates the local maximal ideal. The same standard
function field receives its normalized adic valuation, with y-value -1
and (x-t)-value -2. No global product or height formula is used.
-/

noncomputable section

namespace ICFallDegrees.GrowthEllipticBranchLocal

open Polynomial WeierstrassCurve.Affine
open GrowthSecant GrowthNonTorsionInfinity GrowthNonTorsionInfinitySecant
open GrowthNonTorsionTargetLocal GrowthNonTorsionTargetSecant HigherSummandFunctionField
open scoped Multiplicative

variable {K : Type*} [Field K]

theorem branchEquation (a b t : K) (hroot : cubic a b t = 0) :
    (shortCurve a b).Equation t 0 := by
  exact target_equation a b t 0 (by simpa using hroot.symm)

/-- This is an abbreviation for the existing point localization, not a new local model. -/
abbrev BranchLocalRing (a b t : K) (hroot : cubic a b t = 0) :=
  PointLocalRing (shortCurve a b) t 0 (branchEquation a b t hroot)

private theorem XClass_eq (W : WeierstrassCurve.Affine K) (t : K) :
    CoordinateRing.XClass W t = coordinateX W - algebraMap K W.CoordinateRing t := by
  simp only [CoordinateRing.XClass, Polynomial.C_sub, map_sub, coordinateX,
    AdjoinRoot.mk_C]
  rfl

private theorem YClass_zero (W : WeierstrassCurve.Affine K) :
    CoordinateRing.YClass W 0 = coordinateY W := by
  simp only [CoordinateRing.YClass, map_zero, sub_zero, coordinateY]

/-- The factor which is a unit at a nonsingular branch point. -/
def branchFactor (a b t : K) : (shortCurve a b).CoordinateRing :=
  (coordinateX (shortCurve a b))^2 +
    algebraMap K (shortCurve a b).CoordinateRing t * coordinateX (shortCurve a b) +
    algebraMap K (shortCurve a b).CoordinateRing (t^2+a)

theorem branchFactor_eval (a b t : K) (hroot : cubic a b t = 0) :
    pointEval (shortCurve a b) t 0 (branchEquation a b t hroot) (branchFactor a b t) =
      3*t^2+a := by
  simp only [branchFactor, map_add, map_mul, map_pow, pointEval_X, pointEval_constant]
  ring

/-- Exact ramification identity in the actual coordinate ring. -/
theorem branch_factor (a b t : K) (hroot : cubic a b t = 0) :
    (coordinateY (shortCurve a b))^2 =
      CoordinateRing.XClass (shortCurve a b) t * branchFactor a b t := by
  let W := shortCurve a b
  apply IsFractionRing.injective W.CoordinateRing W.FunctionField
  simp only [map_pow, map_mul, XClass_eq, map_sub, branchFactor, map_add,
    ← IsScalarTower.algebraMap_apply]
  change (fieldY W)^2 = (fieldX W - constants W t) *
    ((fieldX W)^2 + constants W t * fieldX W + ((constants W t)^2+constants W a))
  rw [shortCurve_equation, cubic]
  have hc : (constants W t)^3 + constants W a * constants W t + constants W b = 0 := by
    simpa only [cubic, map_add, map_mul, map_pow, map_zero] using congrArg (constants W) hroot
  linear_combination hc

def branchParameter (a b t : K) (hroot : cubic a b t = 0) : BranchLocalRing a b t hroot :=
  algebraMap (shortCurve a b).CoordinateRing (BranchLocalRing a b t hroot)
    (coordinateY (shortCurve a b))

theorem branchFactor_isUnit (a b t : K) (hroot : cubic a b t = 0)
    (hder : 3*t^2+a ≠ 0) :
    IsUnit (algebraMap (shortCurve a b).CoordinateRing (BranchLocalRing a b t hroot)
      (branchFactor a b t)) := by
  apply (IsLocalization.AtPrime.isUnit_to_map_iff _
    (targetIdeal (shortCurve a b) t 0 (branchEquation a b t hroot)) _).2
  change pointEval (shortCurve a b) t 0 (branchEquation a b t hroot) (branchFactor a b t) ≠ 0
  rw [branchFactor_eval a b t hroot]
  exact hder

theorem branchLocal_maximal_principal (a b t : K) (hroot : cubic a b t = 0)
    (hder : 3*t^2+a ≠ 0) :
    IsLocalRing.maximalIdeal (BranchLocalRing a b t hroot) =
      Ideal.span {branchParameter a b t hroot} := by
  let W := shortCurve a b
  let B := BranchLocalRing a b t hroot
  let f := algebraMap W.CoordinateRing B
  have he : IsLocalRing.maximalIdeal B =
      Ideal.span {f (CoordinateRing.XClass W t), f (coordinateY W)} := by
    calc
      _ = Ideal.map f (targetIdeal W t 0 (branchEquation a b t hroot)) :=
        Localization.AtPrime.map_eq_maximalIdeal.symm
      _ = Ideal.map f (pointIdeal W t 0) :=
        congrArg (Ideal.map f) (pointIdeal_eq_ker W t 0 (branchEquation a b t hroot)).symm
      _ = _ := by
        simp only [pointIdeal, CoordinateRing.XYIdeal, Ideal.map_span,
          map_zero, YClass_zero, Set.image_pair]
  change IsLocalRing.maximalIdeal B = Ideal.span {f (coordinateY W)}
  rw [he]
  apply le_antisymm
  · apply Ideal.span_le.mpr
    rintro z (rfl | rfl)
    · apply (Ideal.mul_unit_mem_iff_mem _ (branchFactor_isUnit a b t hroot hder)).mp
      have hrel := congrArg f (branch_factor a b t hroot)
      rw [map_pow, map_mul] at hrel
      rw [← hrel]
      exact Ideal.pow_mem_of_mem _ (Ideal.subset_span (Set.mem_singleton _)) 2 (by decide)
    · exact Ideal.subset_span (Set.mem_singleton _)
  · apply Ideal.span_le.mpr
    rintro z rfl
    exact Ideal.subset_span (Set.mem_insert_of_mem _ (Set.mem_singleton _))

theorem branchParameter_ne_zero (a b t : K) (hroot : cubic a b t = 0) :
    branchParameter a b t hroot ≠ 0 := by
  have hy : coordinateY (shortCurve a b) ≠ 0 := by
    simpa only [YClass_zero] using CoordinateRing.YClass_ne_zero (shortCurve a b) 0
  simpa only [branchParameter, map_zero] using
    (IsLocalization.injective (BranchLocalRing a b t hroot)
      (targetIdeal (shortCurve a b) t 0 (branchEquation a b t hroot)).primeCompl_le_nonZeroDivisors).ne hy

theorem branchLocal_not_field (a b t : K) (hroot : cubic a b t = 0)
    (hder : 3*t^2+a ≠ 0) : ¬ IsField (BranchLocalRing a b t hroot) := by
  intro hf
  have hm := IsLocalRing.isField_iff_maximalIdeal_eq.mp hf
  rw [branchLocal_maximal_principal a b t hroot hder] at hm
  exact branchParameter_ne_zero a b t hroot (Ideal.span_singleton_eq_bot.mp hm)

theorem branchLocal_dvr (a b t : K) (hroot : cubic a b t = 0)
    (hder : 3*t^2+a ≠ 0) : IsDiscreteValuationRing (BranchLocalRing a b t hroot) := by
  apply ((IsDiscreteValuationRing.TFAE _ (branchLocal_not_field a b t hroot hder)).out 4 0).mp
  rw [branchLocal_maximal_principal a b t hroot hder]
  exact ⟨_, rfl⟩

/-- The actual branch-point maximal ideal as a height-one place. -/
def branchPlace (a b t : K) (hroot : cubic a b t = 0) (hder : 3*t^2+a ≠ 0) :
    IsDedekindDomain.HeightOneSpectrum (BranchLocalRing a b t hroot) := by
  letI := branchLocal_dvr a b t hroot hder
  exact ⟨IsLocalRing.maximalIdeal _, inferInstance, IsDiscreteValuationRing.not_a_field _⟩

def branchValuation (a b t : K) (hroot : cubic a b t = 0) (hder : 3*t^2+a ≠ 0) :
    Valuation (shortCurve a b).FunctionField ℤₘ₀ := by
  letI := branchLocal_dvr a b t hroot hder
  exact (branchPlace a b t hroot hder).valuation (shortCurve a b).FunctionField

theorem branchValuation_Y (a b t : K) (hroot : cubic a b t = 0) (hder : 3*t^2+a ≠ 0) :
    branchValuation a b t hroot hder (fieldY (shortCurve a b)) =
      ↑(Multiplicative.ofAdd (-1 : ℤ)) := by
  letI := branchLocal_dvr a b t hroot hder
  let W := shortCurve a b
  let B := BranchLocalRing a b t hroot
  let p := branchPlace a b t hroot hder
  have he : fieldY W = algebraMap B W.FunctionField (branchParameter a b t hroot) := by
    rw [branchParameter, ← IsScalarTower.algebraMap_apply]
    rfl
  change p.valuation W.FunctionField _ = _
  rw [he, p.valuation_of_algebraMap]
  exact p.intValuation_singleton (branchParameter_ne_zero a b t hroot)
    (branchLocal_maximal_principal a b t hroot hder)

theorem branchValuation_unit (a b t : K) (hroot : cubic a b t = 0) (hder : 3*t^2+a ≠ 0)
    (u : (shortCurve a b).CoordinateRing)
    (hu : pointEval (shortCurve a b) t 0 (branchEquation a b t hroot) u ≠ 0) :
    branchValuation a b t hroot hder
      (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u) = 1 := by
  letI := branchLocal_dvr a b t hroot hder
  let W := shortCurve a b
  let B := BranchLocalRing a b t hroot
  let p := branchPlace a b t hroot hder
  let f := algebraMap W.CoordinateRing B
  have hu' : IsUnit (f u) :=
    (IsLocalization.AtPrime.isUnit_to_map_iff _
      (targetIdeal W t 0 (branchEquation a b t hroot)) u).2 hu
  change p.valuation W.FunctionField _ = _
  rw [IsScalarTower.algebraMap_apply W.CoordinateRing B, p.valuation_of_algebraMap]
  apply le_antisymm (p.intValuation_le_one _)
  apply le_of_not_gt
  intro hlt
  have hm : f u ∈ IsLocalRing.maximalIdeal B :=
    Ideal.dvd_span_singleton.mp ((p.intValuation_lt_one_iff_dvd _).mp hlt)
  exact (IsLocalRing.not_mem_maximalIdeal.mpr hu') hm

theorem branchValuation_X_sub (a b t : K) (hroot : cubic a b t = 0) (hder : 3*t^2+a ≠ 0) :
    branchValuation a b t hroot hder (fieldX (shortCurve a b) - constants (shortCurve a b) t) =
      ↑(Multiplicative.ofAdd (-2 : ℤ)) := by
  let W := shortCurve a b
  let v := branchValuation a b t hroot hder
  let f := algebraMap W.CoordinateRing W.FunctionField
  have hunit : v (f (branchFactor a b t)) = 1 :=
    branchValuation_unit a b t hroot hder _
      (by rw [branchFactor_eval a b t hroot]; exact hder)
  have he : (fieldY W)^2 = (fieldX W - constants W t) * f (branchFactor a b t) := by
    have h := congrArg f (branch_factor a b t hroot)
    simpa only [map_pow, map_mul, XClass_eq, map_sub] using h
  have hv := congrArg v he
  rw [map_pow, map_mul, branchValuation_Y, hunit, mul_one] at hv
  rw [← hv]
  norm_num [← WithZero.coe_pow, ← ofAdd_nsmul]

theorem branchValuation_constant (a b t : K) (hroot : cubic a b t = 0) (hder : 3*t^2+a ≠ 0)
    (c : K) (hc : c ≠ 0) :
    branchValuation a b t hroot hder (constants (shortCurve a b) c) = 1 := by
  simpa only [constants, RingHom.comp_apply, ← IsScalarTower.algebraMap_apply] using
    branchValuation_unit a b t hroot hder
      (algebraMap K (shortCurve a b).CoordinateRing c) (by simpa using hc)

/-- Branch and existing nonbranch cases cover every nonsingular short-curve point in odd characteristic. -/
theorem allPointLocal_dvr (a b t Y : K) (hR : (shortCurve a b).Equation t Y)
    (hns : (shortCurve a b).Nonsingular t Y) (h2 : (2 : K) ≠ 0) :
    IsDiscreteValuationRing (PointLocalRing (shortCurve a b) t Y hR) := by
  by_cases hY : Y = 0
  · subst Y
    have hroot : cubic a b t = 0 := by
      have h := (equation_iff t (0 : K)).mp hR
      simpa [shortCurve, cubic] using h.symm
    have hder : 3*t^2+a ≠ 0 := by
      have h := (nonsingular_iff t (0 : K)).mp hns
      have hd : (0 : K) ≠ 3*t^2+a := by simpa [shortCurve] using h.2
      exact hd.symm
    exact branchLocal_dvr a b t hroot hder
  · exact pointLocal_dvr (shortCurve a b) t Y hR hns (target_not_neg a b t Y h2 hY)

end ICFallDegrees.GrowthEllipticBranchLocal

#print axioms ICFallDegrees.GrowthEllipticBranchLocal.branchEquation
#print axioms ICFallDegrees.GrowthEllipticBranchLocal.branchFactor_eval
#print axioms ICFallDegrees.GrowthEllipticBranchLocal.branch_factor
#print axioms ICFallDegrees.GrowthEllipticBranchLocal.branchFactor_isUnit
#print axioms ICFallDegrees.GrowthEllipticBranchLocal.branchLocal_maximal_principal
#print axioms ICFallDegrees.GrowthEllipticBranchLocal.branchParameter_ne_zero
#print axioms ICFallDegrees.GrowthEllipticBranchLocal.branchLocal_not_field
#print axioms ICFallDegrees.GrowthEllipticBranchLocal.branchLocal_dvr
#print axioms ICFallDegrees.GrowthEllipticBranchLocal.branchValuation_Y
#print axioms ICFallDegrees.GrowthEllipticBranchLocal.branchValuation_unit
#print axioms ICFallDegrees.GrowthEllipticBranchLocal.branchValuation_X_sub
#print axioms ICFallDegrees.GrowthEllipticBranchLocal.branchValuation_constant
#print axioms ICFallDegrees.GrowthEllipticBranchLocal.allPointLocal_dvr
