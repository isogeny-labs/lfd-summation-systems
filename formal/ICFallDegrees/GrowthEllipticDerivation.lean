import ICFallDegrees.HigherSummandFunctionField
import Mathlib.RingTheory.Derivation.MapCoeffs
import Mathlib.Algebra.TrivSqZeroExt
import Mathlib.RingTheory.Localization.Basic

/-!
# A concrete derivation of the standard short-curve function field

The construction uses the existing coordinate quotient and fraction field.
The generic fraction extension is characteristic-free: its defining algebra
homomorphism into dual numbers is extended by localization. No constant-field,
p-basis, height, Wronskian, or growth premise is part of this construction.
-/

noncomputable section

namespace ICFallDegrees.GrowthEllipticDerivation

section FractionExtension

variable {K A F : Type*} [CommRing K] [CommRing A] [Field F]
  [Algebra K A] [Algebra A F] [Algebra K F] [IsScalarTower K A F]
  [IsFractionRing A F]

/-- A derivation gives an actual algebra map into the trivial square-zero extension. -/
def derivationJet (d : Derivation K A A) : A →ₐ[K] TrivSqZeroExt F F where
  toFun x := (algebraMap A F x, algebraMap A F (d x))
  map_zero' := by apply TrivSqZeroExt.ext <;> simp
  map_one' := by apply TrivSqZeroExt.ext <;> simp
  map_add' x y := by apply TrivSqZeroExt.ext <;> simp
  map_mul' x y := by
    apply TrivSqZeroExt.ext
    · simp
    · change algebraMap A F (d (x*y)) =
        algebraMap A F x * algebraMap A F (d y) +
          algebraMap A F (d x) * algebraMap A F y
      simp only [Derivation.leibniz, smul_eq_mul, map_add, map_mul]
      ring
  commutes' c := by
    apply TrivSqZeroExt.ext
    · change algebraMap A F (algebraMap K A c) = algebraMap K F c
      exact (IsScalarTower.algebraMap_apply K A F c).symm
    · change algebraMap A F (d (algebraMap K A c)) = 0
      simp

theorem derivationJet_isUnit (d : Derivation K A A) (s : nonZeroDivisors A) :
    IsUnit (derivationJet (F := F) d s) := by
  apply TrivSqZeroExt.isUnit_iff_isUnit_fst.mpr
  exact IsLocalization.map_units F s

/-- Localization extends the dual-number algebra map without a characteristic hypothesis. -/
def fractionJet (d : Derivation K A A) : F →ₐ[K] TrivSqZeroExt F F :=
  IsLocalization.liftAlgHom (M := nonZeroDivisors A) (derivationJet_isUnit (F := F) d)

theorem fractionJet_algebraMap (d : Derivation K A A) (x : A) :
    fractionJet d (algebraMap A F x) = derivationJet d x := by
  change IsLocalization.lift (derivationJet_isUnit (F := F) d)
    (algebraMap A F x) = _
  exact IsLocalization.lift_eq _ x

/-- The first coordinate of the extended jet is the identity on the entire fraction field. -/
theorem fractionJet_fst (d : Derivation K A A) (x : F) : (fractionJet d x).fst = x := by
  have h : ((TrivSqZeroExt.fstHom K F F).comp (fractionJet d)).toRingHom = RingHom.id F := by
    apply IsLocalization.ringHom_ext (nonZeroDivisors A)
    ext a
    change (fractionJet d (algebraMap A F a)).fst = algebraMap A F a
    rw [fractionJet_algebraMap]
    rfl
  exact DFunLike.congr_fun h x

/-- Characteristic-free extension of a base-ring derivation to its fraction field. -/
def extendToFractionField (d : Derivation K A A) : Derivation K F F where
  toFun x := (fractionJet d x).snd
  map_add' x y := by
    change (fractionJet d (x+y)).snd = _
    rw [map_add, TrivSqZeroExt.snd_add]
  map_smul' c x := by
    change (fractionJet d (c • x)).snd = _
    rw [map_smul, TrivSqZeroExt.snd_smul]
    rfl
  map_one_eq_zero' := by
    change (fractionJet (F := F) d 1).snd = 0
    rw [map_one]
    rfl
  leibniz' x y := by
    change (fractionJet d (x*y)).snd =
      x * (fractionJet d y).snd + y * (fractionJet d x).snd
    rw [map_mul]
    change (fractionJet d x).fst * (fractionJet d y).snd +
      (fractionJet d x).snd * (fractionJet d y).fst = _
    rw [fractionJet_fst, fractionJet_fst]
    ring

theorem extendToFractionField_algebraMap (d : Derivation K A A) (x : A) :
    extendToFractionField d (algebraMap A F x) = algebraMap A F (d x) := by
  change (fractionJet d (algebraMap A F x)).snd = _
  rw [fractionJet_algebraMap]
  rfl

end FractionExtension

section Bivariate

open Polynomial

variable {K : Type*} [CommRing K]

/-- The X partial derivative in the standard iterated-polynomial presentation K[X][Y]. -/
def coefficientPartial : Derivation K K[X][X] K[X][X] :=
  PolynomialModule.equivPolynomialSelf.compDer
    (Polynomial.derivative' (R := K)).mapCoeffs

@[simp] theorem coefficientPartial_C (p : K[X]) :
    coefficientPartial (Polynomial.C p) = Polynomial.C (Polynomial.derivative p) := by
  simp [coefficientPartial]

@[simp] theorem coefficientPartial_X :
    coefficientPartial (Polynomial.X : K[X][X]) = 0 := by
  simp [coefficientPartial]

/-- The literal polynomial vector field δX=2Y, δY=3X²+a. -/
def polynomialDerivation (a : K) : Derivation K K[X][X] K[X][X] :=
  (2*(Polynomial.X : K[X][X])) • coefficientPartial (K := K) +
    (3*(Polynomial.C (Polynomial.X : K[X]))^2 + Polynomial.C (Polynomial.C a)) •
      (Polynomial.derivative' (R := K[X])).restrictScalars K

@[simp] theorem polynomialDerivation_C_X (a : K) :
    polynomialDerivation a (Polynomial.C (Polynomial.X : K[X])) = 2*Polynomial.X := by
  simp [polynomialDerivation]

@[simp] theorem polynomialDerivation_X (a : K) :
    polynomialDerivation a (Polynomial.X : K[X][X]) =
      3*(Polynomial.C Polynomial.X)^2 + Polynomial.C (Polynomial.C a) := by
  simp [polynomialDerivation]

@[simp] theorem polynomialDerivation_constant (a c : K) :
    polynomialDerivation a (Polynomial.C (Polynomial.C c)) = 0 :=
  (polynomialDerivation a).map_algebraMap c

/-- The actual short-curve relation is annihilated as a polynomial identity. -/
theorem polynomialDerivation_relation (a b : K) :
    polynomialDerivation a ((Polynomial.X : K[X][X])^2 -
      ((Polynomial.C Polynomial.X)^3 +
        Polynomial.C (Polynomial.C a)*Polynomial.C Polynomial.X +
        Polynomial.C (Polynomial.C b))) = 0 := by
  simp only [map_sub, map_add, Derivation.leibniz, Derivation.leibniz_pow,
    polynomialDerivation_C_X, polynomialDerivation_X, polynomialDerivation_constant,
    smul_eq_mul, nsmul_eq_mul]
  norm_num
  ring

end Bivariate

section Curve

open Polynomial WeierstrassCurve.Affine
open GrowthNonTorsionInfinity GrowthNonTorsionInfinitySecant

variable {K : Type*} [Field K]

theorem polynomialDerivation_curve (a b : K) :
    polynomialDerivation a (shortCurve a b).polynomial = 0 := by
  simpa [shortCurve, WeierstrassCurve.Affine.polynomial] using
    polynomialDerivation_relation a b

/-- The existing coordinate quotient, as a K-algebra homomorphism. -/
def coordinateMk (a b : K) : K[X][X] →ₐ[K] (shortCurve a b).CoordinateRing :=
  Ideal.Quotient.mkₐ K (Ideal.span {(shortCurve a b).polynomial})

theorem coordinateMk_apply (a b : K) (p : K[X][X]) :
    coordinateMk a b p = CoordinateRing.mk (shortCurve a b) p := rfl

theorem coordinateMk_surjective (a b : K) : Function.Surjective (coordinateMk a b) :=
  Ideal.Quotient.mkₐ_surjective K _

/-- The exact principal kernel is stable under the polynomial vector field. -/
theorem polynomialDerivation_kernel (a b : K) (p : K[X][X])
    (hp : coordinateMk a b p = 0) : coordinateMk a b (polynomialDerivation a p) = 0 := by
  change AdjoinRoot.mk (shortCurve a b).polynomial p = 0 at hp
  obtain ⟨q, rfl⟩ := AdjoinRoot.mk_eq_zero.mp hp
  rw [Derivation.leibniz, polynomialDerivation_curve]
  simp only [smul_eq_mul, mul_zero, add_zero, map_mul]
  rw [coordinateMk_apply, AdjoinRoot.mk_self, zero_mul]

/-- Descent through the actual coordinate quotient; no differential structure is assumed. -/
def coordinateDerivation (a b : K) :
    Derivation K (shortCurve a b).CoordinateRing (shortCurve a b).CoordinateRing :=
  Derivation.liftOfSurjective (f := coordinateMk a b) (coordinateMk_surjective a b)
    (d := polynomialDerivation a) (polynomialDerivation_kernel a b)

theorem coordinateDerivation_mk (a b : K) (p : K[X][X]) :
    coordinateDerivation a b (CoordinateRing.mk (shortCurve a b) p) =
      CoordinateRing.mk (shortCurve a b) (polynomialDerivation a p) :=
  Derivation.liftOfSurjective_apply (f := coordinateMk a b) (coordinateMk_surjective a b)
    (polynomialDerivation_kernel a b) p

theorem coordinateDerivation_X (a b : K) :
    coordinateDerivation a b (coordinateX (shortCurve a b)) =
      2*coordinateY (shortCurve a b) := by
  change coordinateDerivation a b
    (CoordinateRing.mk (shortCurve a b) (Polynomial.C (Polynomial.X : K[X]))) = _
  rw [coordinateDerivation_mk, polynomialDerivation_C_X, map_mul, _root_.map_ofNat]
  rfl

theorem coordinateDerivation_Y (a b : K) :
    coordinateDerivation a b (coordinateY (shortCurve a b)) =
      3*(coordinateX (shortCurve a b))^2 + algebraMap K (shortCurve a b).CoordinateRing a := by
  change coordinateDerivation a b
    (CoordinateRing.mk (shortCurve a b) (Polynomial.X : K[X][X])) = _
  rw [coordinateDerivation_mk, polynomialDerivation_X, map_add, map_mul, map_pow,
    _root_.map_ofNat]
  rfl

/-- The concrete derivation on the existing standard fraction field. -/
def fieldDerivation (a b : K) :
    Derivation K (shortCurve a b).FunctionField (shortCurve a b).FunctionField :=
  extendToFractionField (coordinateDerivation a b)

theorem fieldDerivation_X (a b : K) :
    fieldDerivation a b (fieldX (shortCurve a b)) = 2*fieldY (shortCurve a b) := by
  change extendToFractionField (coordinateDerivation a b)
    (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField
      (coordinateX (shortCurve a b))) = _
  rw [extendToFractionField_algebraMap, coordinateDerivation_X, map_mul, _root_.map_ofNat]
  rfl

theorem fieldDerivation_Y (a b : K) :
    fieldDerivation a b (fieldY (shortCurve a b)) =
      3*(fieldX (shortCurve a b))^2 + constants (shortCurve a b) a := by
  change extendToFractionField (coordinateDerivation a b)
    (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField
      (coordinateY (shortCurve a b))) = _
  rw [extendToFractionField_algebraMap, coordinateDerivation_Y, map_add, map_mul,
    map_pow, _root_.map_ofNat]
  rfl

theorem fieldDerivation_constants (a b c : K) :
    fieldDerivation a b (constants (shortCurve a b) c) = 0 := by
  rw [HigherSummandFunctionField.constants_eq_algebraMap]
  exact (fieldDerivation a b).map_algebraMap c

theorem fieldY_ne_zero (W : WeierstrassCurve.Affine K) : fieldY W ≠ 0 := by
  intro h
  have hv := infinityValuation_Y W
  simp [h] at hv

/-- Normalize the actual nonzero vector field so that the x-coordinate has derivative one. -/
def normalizedDerivation (a b : K) :
    Derivation K (shortCurve a b).FunctionField (shortCurve a b).FunctionField :=
  (2*fieldY (shortCurve a b))⁻¹ • fieldDerivation a b

theorem normalizedDerivation_X (a b : K) (h2 : (2 : K) ≠ 0) :
    normalizedDerivation a b (fieldX (shortCurve a b)) = 1 := by
  have h2F : (2 : (shortCurve a b).FunctionField) ≠ 0 := by
    simpa only [_root_.map_ofNat, map_zero] using
      (algebraMap K (shortCurve a b).FunctionField).injective.ne h2
  change (2*fieldY (shortCurve a b))⁻¹ * fieldDerivation a b (fieldX (shortCurve a b)) = 1
  rw [fieldDerivation_X]
  exact inv_mul_cancel₀ (mul_ne_zero h2F (fieldY_ne_zero _))

theorem normalizedDerivation_Y (a b : K) :
    normalizedDerivation a b (fieldY (shortCurve a b)) =
      (3*(fieldX (shortCurve a b))^2 + constants (shortCurve a b) a) /
        (2*fieldY (shortCurve a b)) := by
  change (2*fieldY (shortCurve a b))⁻¹ * fieldDerivation a b (fieldY (shortCurve a b)) = _
  rw [fieldDerivation_Y, div_eq_mul_inv, mul_comm]

theorem normalizedDerivation_constants (a b c : K) :
    normalizedDerivation a b (constants (shortCurve a b) c) = 0 := by
  change (2*fieldY (shortCurve a b))⁻¹ * fieldDerivation a b (constants (shortCurve a b) c) = 0
  rw [fieldDerivation_constants, mul_zero]

theorem normalizedDerivation_ne_zero (a b : K) (h2 : (2 : K) ≠ 0) :
    normalizedDerivation a b ≠ 0 := by
  intro h
  have hx := normalizedDerivation_X a b h2
  simp [h] at hx

/-- Concrete existence with exact coordinate values; no constant-field or height conclusion. -/
theorem exists_normalizedDerivation (a b : K) (h2 : (2 : K) ≠ 0) :
    ∃ D : Derivation K (shortCurve a b).FunctionField (shortCurve a b).FunctionField,
      D (fieldX (shortCurve a b)) = 1 ∧
      D (fieldY (shortCurve a b)) =
        (3*(fieldX (shortCurve a b))^2 + constants (shortCurve a b) a) /
          (2*fieldY (shortCurve a b)) ∧
      ∀ c : K, D (constants (shortCurve a b) c) = 0 :=
  ⟨normalizedDerivation a b, normalizedDerivation_X a b h2,
    normalizedDerivation_Y a b, normalizedDerivation_constants a b⟩

end Curve

end ICFallDegrees.GrowthEllipticDerivation

#print axioms ICFallDegrees.GrowthEllipticDerivation.fractionJet_fst
#print axioms ICFallDegrees.GrowthEllipticDerivation.extendToFractionField_algebraMap
#print axioms ICFallDegrees.GrowthEllipticDerivation.polynomialDerivation_relation
#print axioms ICFallDegrees.GrowthEllipticDerivation.coordinateDerivation_X
#print axioms ICFallDegrees.GrowthEllipticDerivation.coordinateDerivation_Y
#print axioms ICFallDegrees.GrowthEllipticDerivation.fieldDerivation_X
#print axioms ICFallDegrees.GrowthEllipticDerivation.fieldDerivation_Y
#print axioms ICFallDegrees.GrowthEllipticDerivation.normalizedDerivation_X
#print axioms ICFallDegrees.GrowthEllipticDerivation.normalizedDerivation_Y
#print axioms ICFallDegrees.GrowthEllipticDerivation.normalizedDerivation_constants
#print axioms ICFallDegrees.GrowthEllipticDerivation.normalizedDerivation_ne_zero
#print axioms ICFallDegrees.GrowthEllipticDerivation.exists_normalizedDerivation
