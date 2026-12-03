import ICFallDegrees.GrowthEllipticPlaces
import ICFallDegrees.HigherSummandFunctionField
import ICFallDegrees.GrowthEllipticProductFormula

/-!
# Poles of the actual coordinate and secant companion

The coordinate is regular at every finite point. The literal secant
companion is regular away from its target, including the opposite point
where its displayed denominator vanishes. Its sole pole and the
coordinate's infinity pole both have exact order two.
The actual product formula then bounds each nonunit support by three
points, and their union by six.
-/

noncomputable section

namespace ICFallDegrees.GrowthEllipticCoordinateSupport

open Polynomial WeierstrassCurve.Affine
open GrowthSecant GrowthNonTorsionInfinity GrowthNonTorsionInfinitySecant
open GrowthNonTorsionTargetLocal GrowthNonTorsionTargetValuation GrowthNonTorsionTargetSecant
open GrowthEllipticConjugationValuation GrowthEllipticNormFiber GrowthEllipticPlaces
open GrowthEllipticProductFormula
open HigherSummandFunctionField
open scoped BigOperators Multiplicative

/-- Integer multiplicity bounds distinct support points after removing the sole pole. -/
theorem card_le_pole_order_add_one {ι : Type*} [DecidableEq ι]
    (S : Finset ι) (α : ι → ℤ) (p : ι) (d : ℕ) (hp : p ∈ S)
    (hsum : ∑ q ∈ S, α q = 0) (hpole : α p = (d : ℤ))
    (hnonzero : ∀ q ∈ S, α q ≠ 0)
    (hregular : ∀ q ∈ S, q ≠ p → α q ≤ 0) :
    S.card ≤ d + 1 := by
  have he := Finset.sum_erase_add S α hp
  rw [hsum, hpole] at he
  have hbound : (∑ q ∈ S.erase p, α q) ≤ -((S.erase p).card : ℤ) := by
    calc
      _ ≤ ∑ q ∈ S.erase p, (-1 : ℤ) := by
        apply Finset.sum_le_sum
        intro q hq
        have hm := Finset.mem_of_mem_erase hq
        have hn := hnonzero q hm
        have hr := hregular q hm (Finset.ne_of_mem_erase hq)
        omega
      _ = _ := by simp
  have hcard : (S.erase p).card ≤ d := by omega
  have hc := Finset.card_erase_add_one hp
  omega

variable {K : Type*} [Field K]

/-- The two literal secant numerators multiply to the discriminant factor. -/
theorem secantNumerator_mul_opposite (a b x t y Y : K)
    (hP : y^2 = cubic a b x) (hR : Y^2 = cubic a b t) :
    secantNumerator a b x t y Y * secantNumerator a b x t y (-Y) =
      (x-t)^2 * companionConstant a b x t := by
  calc
    _ = companion a b x t ^ 2 - 4*y^2*Y^2 := by
      unfold secantNumerator
      ring
    _ = companion a b x t ^ 2 - 4*cubic a b x*cubic a b t := by rw [hP, hR]
    _ = _ := by
      rw [sub_eq_iff_eq_add.mp (companion_discriminant a b x t)]
      ring

/-- Cancellation is in the actual function field, not in a point local ring. -/
theorem secantX_mul_opposite (a b x t y Y : K)
    (hP : y^2 = cubic a b x) (hR : Y^2 = cubic a b t) (hne : x ≠ t) :
    secantX a b x t y Y * secantNumerator a b x t y (-Y) =
      companionConstant a b x t := by
  rw [secantX, div_mul_eq_mul_div₀, secantNumerator_mul_opposite a b x t y Y hP hR]
  exact mul_div_cancel_left₀ _ (pow_ne_zero 2 (sub_ne_zero.mpr hne))

/-- The constant coefficient is a displayed element of the actual coordinate quotient. -/
def coordinateCompanionConstant (a b t : K) : (shortCurve a b).CoordinateRing :=
  let W := shortCurve a b
  let c := algebraMap K W.CoordinateRing
  (coordinateX W * c t - c a)^2 - 4*c b*(coordinateX W + c t)

theorem map_coordinateCompanionConstant (a b t : K) :
    algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField
      (coordinateCompanionConstant a b t) =
    companionConstant (constants (shortCurve a b) a) (constants (shortCurve a b) b)
      (fieldX (shortCurve a b)) (constants (shortCurve a b) t) := by
  simp only [coordinateCompanionConstant, companionConstant, map_sub, map_mul,
    map_pow, map_ofNat, map_add, fieldX, constants_eq_algebraMap,
    ← IsScalarTower.algebraMap_apply]

theorem map_coordinateParameter (a b t : K) :
    algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField
      (coordinateX (shortCurve a b) - algebraMap K (shortCurve a b).CoordinateRing t) =
    fieldX (shortCurve a b) - constants (shortCurve a b) t := by
  simp only [map_sub, fieldX, constants_eq_algebraMap, ← IsScalarTower.algebraMap_apply]

theorem pointEval_coordinateNumerator (a b s U t Y : K)
    (hns : (shortCurve a b).Nonsingular s U) :
    pointEval (shortCurve a b) s U hns.1 (coordinateNumerator a b t Y) =
      secantNumerator a b s t U Y := by
  simp only [coordinateNumerator, secantNumerator, companion, map_add, map_mul,
    map_ofNat, pointEval_X, pointEval_Y, pointEval_constant]

/-- The cancellation identity retains the exact numerator used by the target valuation. -/
theorem companion_mul_oppositeNumerator (a b t Y : K) (hR : Y^2 = cubic a b t) :
    companionX (shortCurve a b) a b t Y *
      algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField
        (coordinateNumerator a b t (-Y)) =
    algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField
      (coordinateCompanionConstant a b t) := by
  let W := shortCurve a b
  rw [map_coordinateNumerator, map_coordinateCompanionConstant]
  have hR' : (constants W Y)^2 = cubic (constants W a) (constants W b) (constants W t) := by
    simpa only [cubic, map_add, map_mul, map_pow] using congrArg (constants W) hR
  simpa only [companionX, map_neg] using
    secantX_mul_opposite (constants W a) (constants W b) (fieldX W) (constants W t)
      (fieldY W) (constants W Y) (shortCurve_equation a b) hR' (fieldX_ne_constant W t)

theorem finitePointValuation_X_le_one (a b s U : K)
    (hns : (shortCurve a b).Nonsingular s U) (h2 : (2 : K) ≠ 0) :
    finitePointValuation a b s U hns h2 (fieldX (shortCurve a b)) ≤ 1 :=
  finitePointValuation_coordinate_le_one a b s U hns h2 (coordinateX (shortCurve a b))

theorem finitePointValuation_X_sub_of_ne (a b s U t : K)
    (hns : (shortCurve a b).Nonsingular s U) (h2 : (2 : K) ≠ 0) (hst : s ≠ t) :
    finitePointValuation a b s U hns h2
      (fieldX (shortCurve a b) - constants (shortCurve a b) t) = 1 := by
  have h := finitePointValuation_unit a b s U hns h2
    (coordinateX (shortCurve a b) - algebraMap K (shortCurve a b).CoordinateRing t)
    (by simpa only [map_sub, pointEval_X, pointEval_constant] using sub_ne_zero.mpr hst)
  rwa [map_coordinateParameter] at h

/-- Away from the target abscissa the displayed denominator is an actual local unit. -/
theorem finitePointValuation_companion_of_abscissa_ne (a b s U t Y : K)
    (hns : (shortCurve a b).Nonsingular s U) (h2 : (2 : K) ≠ 0) (hst : s ≠ t) :
    finitePointValuation a b s U hns h2 (companionX (shortCurve a b) a b t Y) ≤ 1 := by
  have hnum := finitePointValuation_coordinate_le_one a b s U hns h2
    (coordinateNumerator a b t Y)
  rw [map_coordinateNumerator] at hnum
  change finitePointValuation a b s U hns h2 (secantX _ _ _ _ _ _) ≤ 1
  rw [secantX, Valuation.map_div, map_pow,
    finitePointValuation_X_sub_of_ne a b s U t hns h2 hst, one_pow, div_one]
  exact hnum

/-- A value-one claim retains the numerator's nonzero residue explicitly. -/
theorem finitePointValuation_companion_eq_one_of_residue_ne_zero (a b s U t Y : K)
    (hns : (shortCurve a b).Nonsingular s U) (h2 : (2 : K) ≠ 0) (hst : s ≠ t)
    (hnum : secantNumerator a b s t U Y ≠ 0) :
    finitePointValuation a b s U hns h2 (companionX (shortCurve a b) a b t Y) = 1 := by
  have hn := finitePointValuation_unit a b s U hns h2 (coordinateNumerator a b t Y)
    (by rwa [pointEval_coordinateNumerator a b s U t Y hns])
  rw [map_coordinateNumerator] at hn
  change finitePointValuation a b s U hns h2 (secantX _ _ _ _ _ _) = 1
  rw [secantX, Valuation.map_div, map_pow,
    finitePointValuation_X_sub_of_ne a b s U t hns h2 hst, one_pow, div_one, hn]

/-- At the opposite point, cancellation uses the other numerator as a local unit. -/
theorem finitePointValuation_companion_opposite_le_one (a b t Y : K)
    (hR : Y^2 = cubic a b t) (hns : (shortCurve a b).Nonsingular t (-Y))
    (h2 : (2 : K) ≠ 0) (hY : Y ≠ 0) :
    finitePointValuation a b t (-Y) hns h2 (companionX (shortCurve a b) a b t Y) ≤ 1 := by
  have hRneg : (-Y)^2 = cubic a b t := by simpa only [neg_sq] using hR
  have h4 : (4 : K) ≠ 0 := by
    simpa only [show (2 : K)*2 = 4 by norm_num] using mul_ne_zero h2 h2
  have hn := finitePointValuation_unit a b t (-Y) hns h2
    (coordinateNumerator a b t (-Y)) (by
      rw [evaluate_numerator a b t (-Y) hRneg]
      exact mul_ne_zero h4 (pow_ne_zero 2 (neg_ne_zero.mpr hY)))
  have hc := finitePointValuation_coordinate_le_one a b t (-Y) hns h2
    (coordinateCompanionConstant a b t)
  rw [← companion_mul_oppositeNumerator a b t Y hR, map_mul, hn, mul_one] at hc
  exact hc

/-- Every actual finite point other than the target is regular for the companion. -/
theorem finitePointValuation_companion_of_point_ne (a b s U t Y : K)
    (hR : Y^2 = cubic a b t) (hns : (shortCurve a b).Nonsingular s U)
    (h2 : (2 : K) ≠ 0) (hY : Y ≠ 0) (hne : s ≠ t ∨ U ≠ Y) :
    finitePointValuation a b s U hns h2 (companionX (shortCurve a b) a b t Y) ≤ 1 := by
  by_cases hst : s = t
  · subst s
    have hUY : U ≠ Y := hne.resolve_left (not_ne_iff.mpr rfl)
    have hs : U^2 = Y^2 := ((short_equation_iff_square a b t U).mp hns.1).trans hR.symm
    have hU : U = -Y := (sq_eq_sq_iff_eq_or_eq_neg.mp hs).resolve_left hUY
    subst U
    exact finitePointValuation_companion_opposite_le_one a b t Y hR hns h2 hY
  · exact finitePointValuation_companion_of_abscissa_ne a b s U t Y hns h2 hst

theorem pointValuation_X_of_ne_zero (a b : K) (h2 : (2 : K) ≠ 0)
    (P : (shortCurve a b).Point) (hP : P ≠ 0) :
    pointValuation a b h2 P (fieldX (shortCurve a b)) ≤ 1 := by
  cases P with
  | zero => exact False.elim (hP rfl)
  | @some s U hns => exact finitePointValuation_X_le_one a b s U hns h2

/-- The only pole of the companion is its literal target point. -/
theorem pointValuation_companion_of_ne_target (a b : K)
    (hΔ : (shortCurve a b).Δ ≠ 0) (h2 : (2 : K) ≠ 0) (t Y : K)
    (hR : Y^2 = cubic a b t) (hY : Y ≠ 0) (ht : t ≠ 0)
    (P : (shortCurve a b).Point) (hP : P ≠ pointOfSquare a b hΔ t Y hR) :
    pointValuation a b h2 P (companionX (shortCurve a b) a b t Y) ≤ 1 := by
  cases P with
  | zero => exact le_of_eq (infinityValuation_companion (shortCurve a b) a b t Y ht)
  | @some s U hns =>
      apply finitePointValuation_companion_of_point_ne a b s U t Y hR hns h2 hY
      by_cases hs : s = t
      · right
        intro hU
        subst s
        subst U
        exact hP rfl
      · exact Or.inl hs

theorem pointValuation_X_at_infinity (a b : K) (h2 : (2 : K) ≠ 0) :
    pointValuation a b h2 0 (fieldX (shortCurve a b)) =
      ↑(Multiplicative.ofAdd (2 : ℤ)) := infinityValuation_X (shortCurve a b)

theorem pointValuation_companion_at_target (a b : K)
    (hΔ : (shortCurve a b).Δ ≠ 0) (h2 : (2 : K) ≠ 0) (t Y : K)
    (hR : Y^2 = cubic a b t) (hY : Y ≠ 0) :
    pointValuation a b h2 (pointOfSquare a b hΔ t Y hR)
      (companionX (shortCurve a b) a b t Y) =
      ↑(Multiplicative.ofAdd (2 : ℤ)) := by
  change finitePointValuation a b t Y (nonsingularOfSquare a b hΔ t Y hR) h2 _ = _
  rw [finitePointValuation_eq_target a b t Y _ h2 (target_not_neg a b t Y h2 hY)]
  exact targetValuation_companion a b t Y hR h2 hY

theorem pointValuation_companion_at_infinity (a b : K) (h2 : (2 : K) ≠ 0)
    (t Y : K) (ht : t ≠ 0) :
    pointValuation a b h2 0 (companionX (shortCurve a b) a b t Y) = 1 :=
  infinityValuation_companion (shortCurve a b) a b t Y ht

theorem pointValuation_X_at_target (a b : K)
    (hΔ : (shortCurve a b).Δ ≠ 0) (h2 : (2 : K) ≠ 0) (t Y : K)
    (hR : Y^2 = cubic a b t) (ht : t ≠ 0) :
    pointValuation a b h2 (pointOfSquare a b hΔ t Y hR)
      (fieldX (shortCurve a b)) = 1 := by
  exact finitePointValuation_unit a b t Y (nonsingularOfSquare a b hΔ t Y hR) h2
    (coordinateX (shortCurve a b)) (by simpa only [pointEval_X] using ht)

private theorem exp_two_ne_one : (↑(Multiplicative.ofAdd (2 : ℤ)) : ℤₘ₀) ≠ 1 := by
  intro h
  have h' := WithZero.coe_inj.mp h
  change (2 : ℤ) = 0 at h'
  omega

private theorem fieldX_ne_zero (a b : K) : fieldX (shortCurve a b) ≠ 0 := by
  simpa only [map_zero] using fieldX_ne_constant (shortCurve a b) (0 : K)

/-- The pair support is the union of the actual nonunit supports of N27's two coordinates. -/
def pairSupport (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0) (h2 : (2 : K) ≠ 0)
    (t Y : K) : Finset (shortCurve a b).Point := by
  classical
  exact functionSupport a b hΔ h2 (fieldX (shortCurve a b)) ∪
    functionSupport a b hΔ h2 (companionX (shortCurve a b) a b t Y)

theorem zero_mem_pairSupport (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (t Y : K) :
    (0 : (shortCurve a b).Point) ∈ pairSupport a b hΔ h2 t Y := by
  classical
  apply Finset.mem_union_left
  apply (mem_functionSupport a b hΔ h2 (fieldX (shortCurve a b))
    (fieldX_ne_zero a b) 0).mpr
  rw [pointValuation_X_at_infinity]
  exact exp_two_ne_one

theorem target_mem_pairSupport (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (t Y : K) (hR : Y^2 = cubic a b t) (hY : Y ≠ 0) (ht : t ≠ 0) :
    pointOfSquare a b hΔ t Y hR ∈ pairSupport a b hΔ h2 t Y := by
  classical
  apply Finset.mem_union_right
  apply (mem_functionSupport a b hΔ h2 (companionX (shortCurve a b) a b t Y)
    (companion_ne_zero (shortCurve a b) a b t Y ht) (pointOfSquare a b hΔ t Y hR)).mpr
  rw [pointValuation_companion_at_target a b hΔ h2 t Y hR hY]
  exact exp_two_ne_one

/-- Outside the common actual support, each literal N27 coordinate has value one. -/
theorem coordinates_value_eq_one_of_not_mem (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (t Y : K) (ht : t ≠ 0) (P : (shortCurve a b).Point)
    (hP : P ∉ pairSupport a b hΔ h2 t Y) (i : Fin 2) :
    pointValuation a b h2 P (HigherSummandFunctionField.coordinates a b t Y i) = 1 := by
  classical
  have hxnot : P ∉ functionSupport a b hΔ h2 (fieldX (shortCurve a b)) := by
    intro hm
    exact hP (Finset.mem_union_left _ hm)
  have hznot : P ∉ functionSupport a b hΔ h2 (companionX (shortCurve a b) a b t Y) := by
    intro hm
    exact hP (Finset.mem_union_right _ hm)
  have hxv : pointValuation a b h2 P (fieldX (shortCurve a b)) = 1 := by
    by_contra h
    exact hxnot ((mem_functionSupport a b hΔ h2 (fieldX (shortCurve a b))
      (fieldX_ne_zero a b) P).mpr h)
  have hzv : pointValuation a b h2 P (companionX (shortCurve a b) a b t Y) = 1 := by
    by_contra h
    exact hznot ((mem_functionSupport a b hΔ h2 (companionX (shortCurve a b) a b t Y)
      (companion_ne_zero (shortCurve a b) a b t Y ht) P).mpr h)
  by_cases hi : i = 0
  · simpa only [HigherSummandFunctionField.coordinates, if_pos hi] using hxv
  · simpa only [HigherSummandFunctionField.coordinates, if_neg hi] using hzv

section AlgebraicallyClosed

variable [IsAlgClosed K]

/-- The actual product formula turns a sole double pole into at most three support points. -/
theorem functionSupport_card_le_of_unique_double_pole (a b : K)
    (hΔ : (shortCurve a b).Δ ≠ 0) (h2 : (2 : K) ≠ 0)
    (f : (shortCurve a b).FunctionField) (hf : f ≠ 0) (p : (shortCurve a b).Point)
    (hpole : pointValuation a b h2 p f = ↑(Multiplicative.ofAdd (2 : ℤ)))
    (hregular : ∀ P, P ≠ p → pointValuation a b h2 P f ≤ 1) :
    (functionSupport a b hΔ h2 f).card ≤ 3 := by
  classical
  refine card_le_pole_order_add_one (functionSupport a b hΔ h2 f)
    (fun P => valueExponent a b h2 P f) p 2 ?_
    (sum_valueExponent_functionSupport a b hΔ h2 f hf) ?_ ?_ ?_
  · apply (mem_functionSupport a b hΔ h2 f hf p).mpr
    rw [hpole]
    exact exp_two_ne_one
  · have h := (pointValuation_eq_exp a b h2 p f hf).symm.trans hpole
    exact WithZero.coe_inj.mp h
  · intro P hP hz
    exact ((mem_functionSupport a b hΔ h2 f hf P).mp hP)
      ((valueExponent_eq_zero_iff a b h2 P f hf).mp hz)
  · intro P _ hP
    apply (valueExponent_le_iff a b h2 P f hf 0).mpr
    simpa only [ofAdd_zero, WithZero.coe_one] using hregular P hP

theorem fieldX_support_card_le_three (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) :
    (functionSupport a b hΔ h2 (fieldX (shortCurve a b))).card ≤ 3 :=
  functionSupport_card_le_of_unique_double_pole a b hΔ h2 (fieldX (shortCurve a b))
    (fieldX_ne_zero a b) 0 (pointValuation_X_at_infinity a b h2)
    (pointValuation_X_of_ne_zero a b h2)

theorem companion_support_card_le_three (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (t Y : K) (hR : Y^2 = cubic a b t) (hY : Y ≠ 0) (ht : t ≠ 0) :
    (functionSupport a b hΔ h2 (companionX (shortCurve a b) a b t Y)).card ≤ 3 :=
  functionSupport_card_le_of_unique_double_pole a b hΔ h2
    (companionX (shortCurve a b) a b t Y) (companion_ne_zero (shortCurve a b) a b t Y ht)
    (pointOfSquare a b hΔ t Y hR) (pointValuation_companion_at_target a b hΔ h2 t Y hR hY)
    (pointValuation_companion_of_ne_target a b hΔ h2 t Y hR hY ht)

/-- A common support of at most six actual points for the literal two-coordinate map. -/
theorem pairSupport_card_le_six (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (t Y : K) (hR : Y^2 = cubic a b t) (hY : Y ≠ 0) (ht : t ≠ 0) :
    (pairSupport a b hΔ h2 t Y).card ≤ 6 := by
  classical
  calc
    _ ≤ (functionSupport a b hΔ h2 (fieldX (shortCurve a b))).card +
        (functionSupport a b hΔ h2 (companionX (shortCurve a b) a b t Y)).card :=
      Finset.card_union_le _ _
    _ ≤ 3 + 3 := Nat.add_le_add (fieldX_support_card_le_three a b hΔ h2)
      (companion_support_card_le_three a b hΔ h2 t Y hR hY ht)
    _ = 6 := rfl

end AlgebraicallyClosed

end ICFallDegrees.GrowthEllipticCoordinateSupport

#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.card_le_pole_order_add_one
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.secantNumerator_mul_opposite
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.secantX_mul_opposite
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.map_coordinateCompanionConstant
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.map_coordinateParameter
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.pointEval_coordinateNumerator
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.companion_mul_oppositeNumerator
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.finitePointValuation_X_le_one
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.finitePointValuation_X_sub_of_ne
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.finitePointValuation_companion_of_abscissa_ne
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.finitePointValuation_companion_eq_one_of_residue_ne_zero
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.finitePointValuation_companion_opposite_le_one
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.finitePointValuation_companion_of_point_ne
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.pointValuation_X_of_ne_zero
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.pointValuation_companion_of_ne_target
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.pointValuation_X_at_infinity
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.pointValuation_companion_at_target
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.pointValuation_companion_at_infinity
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.pointValuation_X_at_target
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.zero_mem_pairSupport
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.target_mem_pairSupport
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.coordinates_value_eq_one_of_not_mem
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.functionSupport_card_le_of_unique_double_pole
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.fieldX_support_card_le_three
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.companion_support_card_le_three
#print axioms ICFallDegrees.GrowthEllipticCoordinateSupport.pairSupport_card_le_six
