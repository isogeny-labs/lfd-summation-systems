import ICFallDegrees.GrowthEllipticDerivation
import ICFallDegrees.GrowthNonTorsionTargetValuation
import ICFallDegrees.DifferentialValuation
import ICFallDegrees.GrowthEllipticBranchLocal

/-!
# Finite-point regularity of the actual elliptic derivation

An actual coordinate derivation extended to its standard fraction field
preserves every localization image. The actual point DVR adic valuations
therefore satisfy the regularity premise of the generic local differential
estimates. No global divisor or height assertion is made.
-/

noncomputable section

namespace ICFallDegrees.GrowthEllipticDerivationLocal

open GrowthEllipticDerivation
open scoped nonZeroDivisors Multiplicative

section LocalizationImage

variable {K A B F : Type*} [CommRing K] [CommRing A] [CommRing B] [Field F]
  [Algebra K A] [Algebra A F] [Algebra K F] [IsScalarTower K A F]
  [IsFractionRing A F] [Algebra A B] [Algebra B F] [IsScalarTower A B F]
  (M : Submonoid A) [IsLocalization M B]

theorem localization_mk'_image (hM : M ≤ nonZeroDivisors A) (a : A) (s : M) :
    algebraMap B F (IsLocalization.mk' B a s) = algebraMap A F a / algebraMap A F s := by
  rw [← IsLocalization.mk'_eq_algebraMap_mk'_of_submonoid_le
    (S := B) (T := F) hM a s]
  exact IsFractionRing.mk'_eq_div _

/-- The numerator and squared denominator give an actual element of the same localization. -/
theorem extendToFractionField_localization_image (hM : M ≤ nonZeroDivisors A)
    (d : Derivation K A A) (z : B) :
    ∃ w : B, algebraMap B F w = extendToFractionField d (algebraMap B F z) := by
  obtain ⟨a,s,rfl⟩ := IsLocalization.mk'_surjective M z
  refine ⟨IsLocalization.mk' B ((s:A)*d a-a*d (s:A)) (s^2), ?_⟩
  rw [localization_mk'_image M hM, localization_mk'_image M hM,
    Derivation.leibniz_div, extendToFractionField_algebraMap,
    extendToFractionField_algebraMap]
  simp only [SubmonoidClass.coe_pow, map_pow, map_sub, map_mul,
    smul_eq_mul, div_eq_mul_inv, inv_pow]
  ring

end LocalizationImage

section LocalAdicIntegers

variable {B F : Type*} [CommRing B] [IsDedekindDomain B] [IsLocalRing B]
  [Field F] [Algebra B F] [IsFractionRing B F]

/-- The adic valuation at a height-one prime of a local Dedekind domain has that ring as integers. -/
theorem local_adicValuation_integers (p : IsDedekindDomain.HeightOneSpectrum B) :
    (p.valuation F).Integers B where
  hom_inj := IsFractionRing.injective B F
  map_le_one := p.valuation_le_one
  exists_of_le_one := by
    intro x hx
    have hrange : x ∈ (algebraMap B F).range := by
      apply IsDedekindDomain.HeightOneSpectrum.mem_integers_of_valuation_le_one F x
      intro q
      have hqp : q = p := by
        apply IsDedekindDomain.HeightOneSpectrum.ext
        exact (IsLocalRing.eq_maximalIdeal q.isMaximal).trans
          (IsLocalRing.eq_maximalIdeal p.isMaximal).symm
      simpa only [hqp] using hx
    exact hrange

end LocalAdicIntegers

section ValuationImage

variable {K B F Γ₀ : Type*} [CommRing K] [CommRing B] [Field F]
  [Algebra K F] [Algebra B F] [LinearOrderedCommGroupWithZero Γ₀]

/-- Exact image preservation discharges the valuation-ring regularity premise. -/
theorem valuation_regular_of_image (D : Derivation K F F) (v : Valuation F Γ₀)
    (hv : v.Integers B)
    (himage : ∀ z : B, ∃ w : B, algebraMap B F w = D (algebraMap B F z))
    (f : F) (hf : v f ≤ 1) : v (D f) ≤ 1 := by
  obtain ⟨z,rfl⟩ := hv.exists_of_le_one hf
  obtain ⟨w,hw⟩ := himage z
  rw [← hw]
  exact hv.map_le_one w

end ValuationImage

section PointLocalRing

open WeierstrassCurve.Affine
open GrowthNonTorsionInfinity GrowthNonTorsionInfinitySecant
open GrowthNonTorsionTargetLocal GrowthNonTorsionTargetValuation

variable {K : Type*} [Field K]

/-- Every actual point-local ring image is preserved, without a smoothness premise. -/
theorem pointLocal_derivation_image (a b t Y : K) (hR : (shortCurve a b).Equation t Y)
    (z : PointLocalRing (shortCurve a b) t Y hR) :
    ∃ w : PointLocalRing (shortCurve a b) t Y hR,
      algebraMap (PointLocalRing (shortCurve a b) t Y hR) (shortCurve a b).FunctionField w =
        fieldDerivation a b
          (algebraMap (PointLocalRing (shortCurve a b) t Y hR) (shortCurve a b).FunctionField z) :=
  extendToFractionField_localization_image
    (targetIdeal (shortCurve a b) t Y hR).primeCompl
    (targetIdeal (shortCurve a b) t Y hR).primeCompl_le_nonZeroDivisors
    (coordinateDerivation a b) z

/-- The actual previously constructed target valuation has the actual point-local ring as integers. -/
theorem targetValuation_integers (W : WeierstrassCurve.Affine K) (t Y : K)
    (hR : W.Equation t Y) (hns : W.Nonsingular t Y) (hY : Y ≠ W.negY t Y) :
    (targetValuation W t Y hR hns hY).Integers (PointLocalRing W t Y hR) := by
  letI := pointLocal_dvr W t Y hR hns hY
  exact local_adicValuation_integers (B := PointLocalRing W t Y hR) (F := W.FunctionField) _

theorem targetValuation_regular (a b t Y : K) (hR : (shortCurve a b).Equation t Y)
    (hns : (shortCurve a b).Nonsingular t Y) (hY : Y ≠ (shortCurve a b).negY t Y)
    (f : (shortCurve a b).FunctionField)
    (hf : targetValuation (shortCurve a b) t Y hR hns hY f ≤ 1) :
    targetValuation (shortCurve a b) t Y hR hns hY (fieldDerivation a b f) ≤ 1 :=
  valuation_regular_of_image (fieldDerivation a b)
    (targetValuation (shortCurve a b) t Y hR hns hY)
    (targetValuation_integers (shortCurve a b) t Y hR hns hY)
    (pointLocal_derivation_image a b t Y hR) f hf

theorem targetValuation_derivation_le (a b t Y : K) (hR : (shortCurve a b).Equation t Y)
    (hns : (shortCurve a b).Nonsingular t Y) (hY : Y ≠ (shortCurve a b).negY t Y)
    (f : (shortCurve a b).FunctionField) :
    targetValuation (shortCurve a b) t Y hR hns hY (fieldDerivation a b f) ≤
      (↑(Multiplicative.ofAdd (1:ℤ)) : ℤₘ₀) *
        targetValuation (shortCurve a b) t Y hR hns hY f :=
  DifferentialValuation.derivation_le
    (targetValuation (shortCurve a b) t Y hR hns hY) (fieldDerivation a b)
    (targetValuation_regular a b t Y hR hns hY)
    (fieldX (shortCurve a b)-constants (shortCurve a b) t)
    (targetValuation_parameter (shortCurve a b) t Y hR hns hY) f

theorem targetValuation_normalized_iterate_le (a b t Y : K)
    (hR : (shortCurve a b).Equation t Y) (hns : (shortCurve a b).Nonsingular t Y)
    (hY : Y ≠ (shortCurve a b).negY t Y) (f : (shortCurve a b).FunctionField) (n : ℕ) :
    targetValuation (shortCurve a b) t Y hR hns hY
        (((fieldDerivation a b)^[n] f)/f) ≤ ↑(Multiplicative.ofAdd (n:ℤ)) :=
  DifferentialValuation.normalized_iterate_le
    (targetValuation (shortCurve a b) t Y hR hns hY) (fieldDerivation a b)
    (targetValuation_regular a b t Y hR hns hY)
    (fieldX (shortCurve a b)-constants (shortCurve a b) t)
    (targetValuation_parameter (shortCurve a b) t Y hR hns hY) f n

theorem targetValuation_normalized_iterate_le_one (a b t Y : K)
    (hR : (shortCurve a b).Equation t Y) (hns : (shortCurve a b).Nonsingular t Y)
    (hY : Y ≠ (shortCurve a b).negY t Y) (f : (shortCurve a b).FunctionField)
    (hf : targetValuation (shortCurve a b) t Y hR hns hY f = 1) (n : ℕ) :
    targetValuation (shortCurve a b) t Y hR hns hY (((fieldDerivation a b)^[n] f)/f) ≤ 1 :=
  DifferentialValuation.normalized_iterate_le_one (fieldDerivation a b)
    (targetValuation (shortCurve a b) t Y hR hns hY)
    (targetValuation_regular a b t Y hR hns hY) f hf n

end PointLocalRing

section BranchPoint

open GrowthSecant GrowthNonTorsionInfinity GrowthNonTorsionInfinitySecant
open GrowthNonTorsionTargetLocal GrowthEllipticBranchLocal

variable {K : Type*} [Field K]

/-- N37's actual branch valuation has the same actual point-local ring as integers. -/
theorem branchValuation_integers (a b t : K) (hroot : cubic a b t = 0)
    (hder : 3*t^2+a ≠ 0) :
    (branchValuation a b t hroot hder).Integers (BranchLocalRing a b t hroot) := by
  letI := branchLocal_dvr a b t hroot hder
  exact local_adicValuation_integers (F := (shortCurve a b).FunctionField)
    (branchPlace a b t hroot hder)

theorem branchValuation_regular (a b t : K) (hroot : cubic a b t = 0)
    (hder : 3*t^2+a ≠ 0) (f : (shortCurve a b).FunctionField)
    (hf : branchValuation a b t hroot hder f ≤ 1) :
    branchValuation a b t hroot hder (fieldDerivation a b f) ≤ 1 :=
  valuation_regular_of_image (fieldDerivation a b) (branchValuation a b t hroot hder)
    (branchValuation_integers a b t hroot hder)
    (pointLocal_derivation_image a b t 0 (branchEquation a b t hroot)) f hf

theorem branchValuation_derivation_le (a b t : K) (hroot : cubic a b t = 0)
    (hder : 3*t^2+a ≠ 0) (f : (shortCurve a b).FunctionField) :
    branchValuation a b t hroot hder (fieldDerivation a b f) ≤
      (↑(Multiplicative.ofAdd (1:ℤ)) : ℤₘ₀) * branchValuation a b t hroot hder f :=
  DifferentialValuation.derivation_le (branchValuation a b t hroot hder)
    (fieldDerivation a b) (branchValuation_regular a b t hroot hder)
    (fieldY (shortCurve a b)) (branchValuation_Y a b t hroot hder) f

theorem branchValuation_normalized_iterate_le (a b t : K) (hroot : cubic a b t = 0)
    (hder : 3*t^2+a ≠ 0) (f : (shortCurve a b).FunctionField) (n : ℕ) :
    branchValuation a b t hroot hder (((fieldDerivation a b)^[n] f)/f) ≤
      ↑(Multiplicative.ofAdd (n:ℤ)) :=
  DifferentialValuation.normalized_iterate_le (branchValuation a b t hroot hder)
    (fieldDerivation a b) (branchValuation_regular a b t hroot hder)
    (fieldY (shortCurve a b)) (branchValuation_Y a b t hroot hder) f n

theorem branchValuation_normalized_iterate_le_one (a b t : K) (hroot : cubic a b t = 0)
    (hder : 3*t^2+a ≠ 0) (f : (shortCurve a b).FunctionField)
    (hf : branchValuation a b t hroot hder f = 1) (n : ℕ) :
    branchValuation a b t hroot hder (((fieldDerivation a b)^[n] f)/f) ≤ 1 :=
  DifferentialValuation.normalized_iterate_le_one (fieldDerivation a b)
    (branchValuation a b t hroot hder) (branchValuation_regular a b t hroot hder) f hf n

end BranchPoint

end ICFallDegrees.GrowthEllipticDerivationLocal

#print axioms ICFallDegrees.GrowthEllipticDerivationLocal.extendToFractionField_localization_image
#print axioms ICFallDegrees.GrowthEllipticDerivationLocal.local_adicValuation_integers
#print axioms ICFallDegrees.GrowthEllipticDerivationLocal.valuation_regular_of_image
#print axioms ICFallDegrees.GrowthEllipticDerivationLocal.pointLocal_derivation_image
#print axioms ICFallDegrees.GrowthEllipticDerivationLocal.targetValuation_integers
#print axioms ICFallDegrees.GrowthEllipticDerivationLocal.targetValuation_regular
#print axioms ICFallDegrees.GrowthEllipticDerivationLocal.targetValuation_derivation_le
#print axioms ICFallDegrees.GrowthEllipticDerivationLocal.targetValuation_normalized_iterate_le
#print axioms ICFallDegrees.GrowthEllipticDerivationLocal.targetValuation_normalized_iterate_le_one
#print axioms ICFallDegrees.GrowthEllipticDerivationLocal.branchValuation_integers
#print axioms ICFallDegrees.GrowthEllipticDerivationLocal.branchValuation_regular
#print axioms ICFallDegrees.GrowthEllipticDerivationLocal.branchValuation_derivation_le
#print axioms ICFallDegrees.GrowthEllipticDerivationLocal.branchValuation_normalized_iterate_le
#print axioms ICFallDegrees.GrowthEllipticDerivationLocal.branchValuation_normalized_iterate_le_one
