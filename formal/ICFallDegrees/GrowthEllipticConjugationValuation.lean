import ICFallDegrees.GrowthEllipticDerivationLocal
import ICFallDegrees.WeierstrassConjugation

/-!
# Conjugation and actual finite-point valuations

The finite-point valuations are the normalized adic valuations of the
existing point localizations. Conjugation carries their integer rings to
the opposite-point rings and preserves a normalized uniformizer's value.
Thus it swaps the exact valuations, including at branch points.
-/

noncomputable section

namespace ICFallDegrees.GrowthEllipticConjugationValuation

open Polynomial WeierstrassCurve.Affine
open GrowthSecant GrowthNonTorsionInfinity GrowthNonTorsionInfinitySecant
open GrowthNonTorsionTargetLocal GrowthNonTorsionTargetValuation GrowthNonTorsionTargetSecant
open GrowthEllipticBranchLocal GrowthEllipticDerivationLocal WeierstrassConjugation
open scoped Multiplicative nonZeroDivisors

/-- Equivalent normalized integer-valued valuations agreeing on a uniformizer are equal. -/
theorem valuation_eq_of_isEquiv_of_uniformizer {F : Type*} [Field F]
    (v w : Valuation F ℤₘ₀) (hequiv : v.IsEquiv w) (π : F)
    (hv : v π = ↑(Multiplicative.ofAdd (-1 : ℤ)))
    (hw : w π = ↑(Multiplicative.ofAdd (-1 : ℤ))) : v = w := by
  ext f
  by_cases hf : f = 0
  · simp [hf]
  obtain ⟨u, n, hu, rfl⟩ := DifferentialValuation.exists_unit_mul_zpow v π hv f hf
  have hwu : w u = 1 := hequiv.eq_one_iff_eq_one.mp hu
  simp only [map_mul, map_zpow₀, hu, hwu, hv, hw]

variable {K : Type*} [Field K]

/-- Conjugation maps the actual point localization image into the opposite-point image. -/
theorem pointLocal_conjugation_image (W : WeierstrassCurve.Affine K) (t Y : K)
    (hR : W.Equation t Y) (z : PointLocalRing W t Y hR) :
    ∃ w : PointLocalRing W t (W.negY t Y) ((W.equation_neg t Y).mpr hR),
      algebraMap _ W.FunctionField w =
        fieldConjugation W (algebraMap (PointLocalRing W t Y hR) W.FunctionField z) := by
  let P := targetIdeal W t Y hR
  let Q := targetIdeal W t (W.negY t Y) ((W.equation_neg t Y).mpr hR)
  let B := PointLocalRing W t Y hR
  let B' := PointLocalRing W t (W.negY t Y) ((W.equation_neg t Y).mpr hR)
  obtain ⟨a, s, rfl⟩ := IsLocalization.mk'_surjective P.primeCompl z
  have hs : coordinateConjugation W (s : W.CoordinateRing) ∈ Q.primeCompl := by
    change pointEval W t (W.negY t Y) ((W.equation_neg t Y).mpr hR)
      (coordinateConjugation W (s : W.CoordinateRing)) ≠ 0
    rw [← pointEval_coordinateConjugation W t Y hR
      (coordinateConjugation W (s : W.CoordinateRing)), coordinateConjugation_involutive W s]
    exact s.property
  refine ⟨IsLocalization.mk' B' (coordinateConjugation W a)
    ⟨coordinateConjugation W (s : W.CoordinateRing), hs⟩, ?_⟩
  rw [localization_mk'_image Q.primeCompl Q.primeCompl_le_nonZeroDivisors,
    localization_mk'_image P.primeCompl P.primeCompl_le_nonZeroDivisors,
    map_div₀, fieldConjugation_map, fieldConjugation_map]

private theorem pointLocal_image_congr (W : WeierstrassCurve.Affine K) (t Y Z : K)
    (hYZ : Y = Z) (hR : W.Equation t Y) (hR' : W.Equation t Z) (x : W.FunctionField) :
    (∃ w : PointLocalRing W t Y hR, algebraMap _ W.FunctionField w = x) ↔
      (∃ w : PointLocalRing W t Z hR', algebraMap _ W.FunctionField w = x) := by
  subst Z
  rfl

theorem short_nonsingular_neg (a b t Y : K) (hns : (shortCurve a b).Nonsingular t Y) :
    (shortCurve a b).Nonsingular t (-Y) := by
  simpa only [WeierstrassCurve.Affine.negY, shortCurve, zero_mul, sub_zero] using
    ((shortCurve a b).nonsingular_neg t Y).mpr hns

def finitePlace (a b t Y : K) (hns : (shortCurve a b).Nonsingular t Y) (h2 : (2 : K) ≠ 0) :
    IsDedekindDomain.HeightOneSpectrum (PointLocalRing (shortCurve a b) t Y hns.1) := by
  letI := allPointLocal_dvr a b t Y hns.1 hns h2
  exact ⟨IsLocalRing.maximalIdeal _, inferInstance, IsDiscreteValuationRing.not_a_field _⟩

/-- The unified finite-place family uses the existing actual point local ring. -/
def finitePointValuation (a b t Y : K) (hns : (shortCurve a b).Nonsingular t Y)
    (h2 : (2 : K) ≠ 0) : Valuation (shortCurve a b).FunctionField ℤₘ₀ := by
  letI := allPointLocal_dvr a b t Y hns.1 hns h2
  exact (finitePlace a b t Y hns h2).valuation (shortCurve a b).FunctionField

theorem finitePointValuation_eq_target (a b t Y : K)
    (hns : (shortCurve a b).Nonsingular t Y) (h2 : (2 : K) ≠ 0)
    (hY : Y ≠ (shortCurve a b).negY t Y) :
    finitePointValuation a b t Y hns h2 = targetValuation (shortCurve a b) t Y hns.1 hns hY := rfl

theorem finitePointValuation_eq_branch (a b t : K)
    (hns : (shortCurve a b).Nonsingular t 0) (h2 : (2 : K) ≠ 0)
    (hroot : cubic a b t = 0) (hder : 3*t^2+a ≠ 0) :
    finitePointValuation a b t 0 hns h2 = branchValuation a b t hroot hder := rfl

theorem finitePointValuation_integers (a b t Y : K)
    (hns : (shortCurve a b).Nonsingular t Y) (h2 : (2 : K) ≠ 0) :
    (finitePointValuation a b t Y hns h2).Integers
      (PointLocalRing (shortCurve a b) t Y hns.1) := by
  letI := allPointLocal_dvr a b t Y hns.1 hns h2
  exact local_adicValuation_integers (F := (shortCurve a b).FunctionField)
    (finitePlace a b t Y hns h2)

theorem finitePointValuation_unit (a b t Y : K)
    (hns : (shortCurve a b).Nonsingular t Y) (h2 : (2 : K) ≠ 0)
    (u : (shortCurve a b).CoordinateRing)
    (hu : pointEval (shortCurve a b) t Y hns.1 u ≠ 0) :
    finitePointValuation a b t Y hns h2
      (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u) = 1 := by
  rw [IsScalarTower.algebraMap_apply (shortCurve a b).CoordinateRing
    (PointLocalRing (shortCurve a b) t Y hns.1)]
  apply (finitePointValuation_integers a b t Y hns h2).isUnit_iff_valuation_eq_one.mp
  exact (IsLocalization.AtPrime.isUnit_to_map_iff _
    (targetIdeal (shortCurve a b) t Y hns.1) u).2 hu

theorem fieldConjugation_constant (W : WeierstrassCurve.Affine K) (c : K) :
    fieldConjugation W (constants W c) = constants W c :=
  fieldConjugation_polynomial W (C c)

theorem short_fieldConjugation_Y (a b : K) :
    fieldConjugation (shortCurve a b) (fieldY (shortCurve a b)) = -fieldY (shortCurve a b) := by
  simpa [WeierstrassCurve.Affine.negPolynomial, shortCurve, fieldY, coordinateY] using
    fieldConjugation_Y (shortCurve a b)

private theorem branch_guards (a b t : K) (hns : (shortCurve a b).Nonsingular t 0) :
    cubic a b t = 0 ∧ 3*t^2+a ≠ 0 := by
  constructor
  · have h := (equation_iff t (0 : K)).mp hns.1
    simpa [shortCurve, cubic] using h.symm
  · have h := (nonsingular_iff t (0 : K)).mp hns
    have hd : (0 : K) ≠ 3*t^2+a := by simpa [shortCurve] using h.2
    exact hd.symm

theorem finitePointValuation_Y (a b t : K) (hns : (shortCurve a b).Nonsingular t 0)
    (h2 : (2 : K) ≠ 0) :
    finitePointValuation a b t 0 hns h2 (fieldY (shortCurve a b)) =
      ↑(Multiplicative.ofAdd (-1 : ℤ)) := by
  obtain ⟨hroot, hder⟩ := branch_guards a b t hns
  rw [finitePointValuation_eq_branch a b t hns h2 hroot hder]
  exact branchValuation_Y a b t hroot hder

theorem finitePointValuation_X_sub (a b t Y : K) (hns : (shortCurve a b).Nonsingular t Y)
    (h2 : (2 : K) ≠ 0) (hY : Y ≠ 0) :
    finitePointValuation a b t Y hns h2
      (fieldX (shortCurve a b) - constants (shortCurve a b) t) =
      ↑(Multiplicative.ofAdd (-1 : ℤ)) := by
  rw [finitePointValuation_eq_target a b t Y hns h2 (target_not_neg a b t Y h2 hY)]
  exact targetValuation_parameter (shortCurve a b) t Y hns.1 hns _

/-- The proved local-ring image transport preserves the exact finite valuation ring. -/
theorem finitePointValuation_conjugation_le_one (a b t Y : K)
    (hns : (shortCurve a b).Nonsingular t Y) (h2 : (2 : K) ≠ 0)
    (f : (shortCurve a b).FunctionField) (hf : finitePointValuation a b t Y hns h2 f ≤ 1) :
    finitePointValuation a b t (-Y) (short_nonsingular_neg a b t Y hns) h2
      (fieldConjugation (shortCurve a b) f) ≤ 1 := by
  obtain ⟨z, rfl⟩ := (finitePointValuation_integers a b t Y hns h2).exists_of_le_one hf
  have himage := pointLocal_conjugation_image (shortCurve a b) t Y hns.1 z
  have himage' : ∃ w : PointLocalRing (shortCurve a b) t (-Y)
      (short_nonsingular_neg a b t Y hns).1,
      algebraMap _ (shortCurve a b).FunctionField w =
        fieldConjugation (shortCurve a b)
          (algebraMap (PointLocalRing (shortCurve a b) t Y hns.1) (shortCurve a b).FunctionField z) := by
    exact (pointLocal_image_congr (shortCurve a b) t _ (-Y)
      (by simp [WeierstrassCurve.Affine.negY, shortCurve]) _ _ _).mp himage
  obtain ⟨w, hw⟩ := himage'
  rw [← hw]
  exact (finitePointValuation_integers a b t (-Y) (short_nonsingular_neg a b t Y hns) h2).map_le_one w

theorem finitePointValuation_conjugation_isEquiv (a b t Y : K)
    (hns : (shortCurve a b).Nonsingular t Y) (h2 : (2 : K) ≠ 0) :
    (finitePointValuation a b t Y hns h2).IsEquiv
      (Valuation.comap (fieldConjugation (shortCurve a b))
        (finitePointValuation a b t (-Y) (short_nonsingular_neg a b t Y hns) h2)) := by
  apply Valuation.isEquiv_iff_val_le_one.mpr
  intro f
  constructor
  · exact finitePointValuation_conjugation_le_one a b t Y hns h2 f
  · intro hf
    have h := finitePointValuation_conjugation_le_one a b t (-Y)
      (short_nonsingular_neg a b t Y hns) h2 (fieldConjugation (shortCurve a b) f) hf
    rw [fieldConjugation_involutive (shortCurve a b) f] at h
    simpa only [neg_neg] using h

/-- Exact opposite-point valuation transport on the actual standard function field. -/
theorem finitePointValuation_conjugation (a b t Y : K)
    (hns : (shortCurve a b).Nonsingular t Y) (h2 : (2 : K) ≠ 0)
    (f : (shortCurve a b).FunctionField) :
    finitePointValuation a b t Y hns h2 (fieldConjugation (shortCurve a b) f) =
      finitePointValuation a b t (-Y) (short_nonsingular_neg a b t Y hns) h2 f := by
  let W := shortCurve a b
  let v := finitePointValuation a b t Y hns h2
  let w := Valuation.comap (fieldConjugation W)
    (finitePointValuation a b t (-Y) (short_nonsingular_neg a b t Y hns) h2)
  have hequiv : v.IsEquiv w := finitePointValuation_conjugation_isEquiv a b t Y hns h2
  have heq : v = w := by
    by_cases hY : Y = 0
    · subst Y
      apply valuation_eq_of_isEquiv_of_uniformizer v w hequiv (fieldY W)
        (finitePointValuation_Y a b t hns h2)
      change finitePointValuation a b t (-0) (short_nonsingular_neg a b t 0 hns) h2
        (fieldConjugation W (fieldY W)) = _
      rw [short_fieldConjugation_Y, Valuation.map_neg]
      simpa only [neg_zero] using finitePointValuation_Y a b t hns h2
    · apply valuation_eq_of_isEquiv_of_uniformizer v w hequiv (fieldX W - constants W t)
        (finitePointValuation_X_sub a b t Y hns h2 hY)
      change finitePointValuation a b t (-Y) (short_nonsingular_neg a b t Y hns) h2
        (fieldConjugation W (fieldX W - constants W t)) = _
      rw [map_sub, fieldConjugation_X, fieldConjugation_constant]
      exact finitePointValuation_X_sub a b t (-Y)
        (short_nonsingular_neg a b t Y hns) h2 (neg_ne_zero.mpr hY)
  have h := congrArg (fun ν : Valuation W.FunctionField ℤₘ₀ => ν (fieldConjugation W f)) heq
  change v (fieldConjugation W f) =
    finitePointValuation a b t (-Y) (short_nonsingular_neg a b t Y hns) h2
      (fieldConjugation W (fieldConjugation W f)) at h
  rw [fieldConjugation_involutive W f] at h
  exact h

end ICFallDegrees.GrowthEllipticConjugationValuation

#print axioms ICFallDegrees.GrowthEllipticConjugationValuation.valuation_eq_of_isEquiv_of_uniformizer
#print axioms ICFallDegrees.GrowthEllipticConjugationValuation.pointLocal_conjugation_image
#print axioms ICFallDegrees.GrowthEllipticConjugationValuation.short_nonsingular_neg
#print axioms ICFallDegrees.GrowthEllipticConjugationValuation.finitePointValuation_eq_target
#print axioms ICFallDegrees.GrowthEllipticConjugationValuation.finitePointValuation_eq_branch
#print axioms ICFallDegrees.GrowthEllipticConjugationValuation.finitePointValuation_integers
#print axioms ICFallDegrees.GrowthEllipticConjugationValuation.finitePointValuation_unit
#print axioms ICFallDegrees.GrowthEllipticConjugationValuation.fieldConjugation_constant
#print axioms ICFallDegrees.GrowthEllipticConjugationValuation.short_fieldConjugation_Y
#print axioms ICFallDegrees.GrowthEllipticConjugationValuation.finitePointValuation_Y
#print axioms ICFallDegrees.GrowthEllipticConjugationValuation.finitePointValuation_X_sub
#print axioms ICFallDegrees.GrowthEllipticConjugationValuation.finitePointValuation_conjugation_le_one
#print axioms ICFallDegrees.GrowthEllipticConjugationValuation.finitePointValuation_conjugation_isEquiv
#print axioms ICFallDegrees.GrowthEllipticConjugationValuation.finitePointValuation_conjugation
