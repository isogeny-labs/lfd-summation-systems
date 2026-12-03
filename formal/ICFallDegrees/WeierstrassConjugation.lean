import ICFallDegrees.GrowthNonTorsionTargetLocal
import Mathlib.Tactic.Ring

/-!
# Conjugation in the actual Weierstrass coordinate ring and function field

The existing negation polynomial gives an involution fixing K[X]. The
product with its image is the existing coordinate-ring norm, by Mathlib's
basis norm theorem. No local or global valuation formula is assumed.
-/

noncomputable section

namespace ICFallDegrees.WeierstrassConjugation

open Polynomial WeierstrassCurve.Affine
open GrowthNonTorsionInfinity GrowthNonTorsionTargetLocal

/-- Evaluation at a polynomial representative is composition before quotienting. -/
theorem aeval_mk_eq_mk_comp {R : Type*} [CommRing R] (f p q : R[X]) :
    aeval (AdjoinRoot.mk f q) p = AdjoinRoot.mk f (p.comp q) := by
  rw [← AdjoinRoot.aeval_eq q, ← Polynomial.aeval_comp, AdjoinRoot.aeval_eq]

variable {K : Type*} [Field K] (W : WeierstrassCurve.Affine K)

/-- The existing affine negation polynomial preserves the defining relation. -/
theorem polynomial_comp_negPolynomial :
    W.polynomial.comp W.negPolynomial = W.polynomial := by
  simp only [WeierstrassCurve.Affine.polynomial, WeierstrassCurve.Affine.negPolynomial,
    Polynomial.sub_comp, Polynomial.add_comp, Polynomial.mul_comp,
    Polynomial.pow_comp, Polynomial.C_comp, Polynomial.X_comp]
  ring

/-- Substituting the existing affine negation polynomial twice fixes Y. -/
theorem negPolynomial_comp_negPolynomial :
    W.negPolynomial.comp W.negPolynomial = (X : K[X][X]) := by
  simp only [WeierstrassCurve.Affine.negPolynomial, Polynomial.sub_comp,
    Polynomial.neg_comp, Polynomial.X_comp, Polynomial.C_comp]
  ring

/-- Conjugation on the actual coordinate quotient, fixing its coefficient ring. -/
def coordinateConjugation : W.CoordinateRing →ₐ[K[X]] W.CoordinateRing :=
  AdjoinRoot.liftHom W.polynomial (CoordinateRing.mk W W.negPolynomial) (by
    rw [aeval_mk_eq_mk_comp, polynomial_comp_negPolynomial, AdjoinRoot.mk_self])

/-- Conjugation is substitution by the existing negation polynomial on representatives. -/
theorem coordinateConjugation_mk (p : K[X][X]) :
    coordinateConjugation W (CoordinateRing.mk W p) =
      CoordinateRing.mk W (p.comp W.negPolynomial) := by
  rw [coordinateConjugation, AdjoinRoot.liftHom_mk, aeval_mk_eq_mk_comp]

/-- The coordinate generator has exactly its prescribed conjugate. -/
theorem coordinateConjugation_Y :
    coordinateConjugation W (CoordinateRing.mk W (X : K[X][X])) =
      CoordinateRing.mk W W.negPolynomial := by
  rw [coordinateConjugation_mk, Polynomial.X_comp]

/-- Conjugation is an actual involution, including zero and singular-curve rings. -/
theorem coordinateConjugation_involutive : Function.Involutive (coordinateConjugation W) := by
  intro u
  obtain ⟨p, rfl⟩ := AdjoinRoot.mk_surjective u
  rw [coordinateConjugation_mk, coordinateConjugation_mk, Polynomial.comp_assoc,
    negPolynomial_comp_negPolynomial, Polynomial.comp_X]

/-- Injectivity is inherited from the proved involution. -/
theorem coordinateConjugation_injective : Function.Injective (coordinateConjugation W) :=
  (coordinateConjugation_involutive W).injective

/-- The same standard basis is retained under conjugation. -/
theorem coordinateConjugation_basis (p q : K[X]) :
    coordinateConjugation W
        (p • (1 : W.CoordinateRing) + q • CoordinateRing.mk W (X : K[X][X])) =
      p • (1 : W.CoordinateRing) + q • CoordinateRing.mk W W.negPolynomial := by
  rw [map_add, map_smul, map_one, map_smul, coordinateConjugation_Y]

/-- The product with the actual conjugate is Mathlib's existing coordinate norm. -/
theorem mul_coordinateConjugation (u : W.CoordinateRing) :
    u * coordinateConjugation W u =
      algebraMap K[X] W.CoordinateRing (Algebra.norm K[X] u) := by
  obtain ⟨p, q, rfl⟩ := CoordinateRing.exists_smul_basis_eq u
  calc
    (p • (1 : W.CoordinateRing) + q • CoordinateRing.mk W (X : K[X][X])) *
        coordinateConjugation W
          (p • (1 : W.CoordinateRing) + q • CoordinateRing.mk W (X : K[X][X])) =
        CoordinateRing.mk W
          ((C p + C q * X) * (C p + C q * W.negPolynomial)) := by
      rw [coordinateConjugation_basis]
      simp only [CoordinateRing.smul, map_mul, map_add, mul_one]
    _ = algebraMap K[X] W.CoordinateRing
        (Algebra.norm K[X]
          (p • (1 : W.CoordinateRing) + q • CoordinateRing.mk W (X : K[X][X]))) :=
      (CoordinateRing.coe_norm_smul_basis W p q).symm

/-- Evaluating a conjugate at a point equals evaluating the original at the opposite point. -/
theorem pointEval_coordinateConjugation (t Y : K) (hR : W.Equation t Y)
    (u : W.CoordinateRing) :
    pointEval W t Y hR (coordinateConjugation W u) =
      pointEval W t (W.negY t Y) ((W.equation_neg t Y).mpr hR) u := by
  obtain ⟨p, q, rfl⟩ := CoordinateRing.exists_smul_basis_eq u
  rw [coordinateConjugation_basis]
  simp [CoordinateRing.smul, pointEval, AdjoinRoot.lift_mk,
    WeierstrassCurve.Affine.negPolynomial, WeierstrassCurve.Affine.negY]
  left
  ring

/-- Extend the actual injective coordinate conjugation to its existing fraction field. -/
def fieldConjugation : W.FunctionField →+* W.FunctionField :=
  IsFractionRing.lift
    (g := (algebraMap W.CoordinateRing W.FunctionField).comp
      (coordinateConjugation W).toRingHom)
    ((IsFractionRing.injective W.CoordinateRing W.FunctionField).comp
      (coordinateConjugation_injective W))

/-- The fraction-field extension agrees exactly with its coordinate-ring source. -/
theorem fieldConjugation_map (u : W.CoordinateRing) :
    fieldConjugation W (algebraMap W.CoordinateRing W.FunctionField u) =
      algebraMap W.CoordinateRing W.FunctionField (coordinateConjugation W u) :=
  IsFractionRing.lift_algebraMap _ u

/-- The extended map is an actual involution on the original standard function field. -/
theorem fieldConjugation_involutive : Function.Involutive (fieldConjugation W) := by
  intro f
  obtain ⟨u, v, hv, rfl⟩ := IsFractionRing.div_surjective (A := W.CoordinateRing) f
  simp only [map_div₀, fieldConjugation_map]
  rw [coordinateConjugation_involutive W u, coordinateConjugation_involutive W v]

/-- Polynomial coefficients, including x and the base field, are fixed by conjugation. -/
theorem fieldConjugation_polynomial (p : K[X]) :
    fieldConjugation W (algebraMap W.CoordinateRing W.FunctionField
      (algebraMap K[X] W.CoordinateRing p)) =
      algebraMap W.CoordinateRing W.FunctionField (algebraMap K[X] W.CoordinateRing p) := by
  rw [fieldConjugation_map, (coordinateConjugation W).commutes]

/-- The existing x-coordinate is fixed. -/
theorem fieldConjugation_X : fieldConjugation W (fieldX W) = fieldX W :=
  fieldConjugation_polynomial W X

/-- The y-coordinate maps to the existing negation-polynomial class. -/
theorem fieldConjugation_Y :
    fieldConjugation W (fieldY W) =
      algebraMap W.CoordinateRing W.FunctionField
        (CoordinateRing.mk W W.negPolynomial) := by
  rw [fieldY, fieldConjugation_map]
  exact congrArg (algebraMap W.CoordinateRing W.FunctionField) (coordinateConjugation_Y W)

/-- Exact norm-product identity for a fraction of actual coordinate-ring elements. -/
theorem fraction_mul_fieldConjugation (u v : W.CoordinateRing) :
    (algebraMap W.CoordinateRing W.FunctionField u /
      algebraMap W.CoordinateRing W.FunctionField v) *
        fieldConjugation W (algebraMap W.CoordinateRing W.FunctionField u /
          algebraMap W.CoordinateRing W.FunctionField v) =
      algebraMap W.CoordinateRing W.FunctionField
          (algebraMap K[X] W.CoordinateRing (Algebra.norm K[X] u)) /
        algebraMap W.CoordinateRing W.FunctionField
          (algebraMap K[X] W.CoordinateRing (Algebra.norm K[X] v)) := by
  rw [map_div₀, fieldConjugation_map, fieldConjugation_map, div_mul_div_comm,
    ← map_mul, ← map_mul, mul_coordinateConjugation, mul_coordinateConjugation]

end ICFallDegrees.WeierstrassConjugation

#print axioms ICFallDegrees.WeierstrassConjugation.aeval_mk_eq_mk_comp
#print axioms ICFallDegrees.WeierstrassConjugation.polynomial_comp_negPolynomial
#print axioms ICFallDegrees.WeierstrassConjugation.negPolynomial_comp_negPolynomial
#print axioms ICFallDegrees.WeierstrassConjugation.coordinateConjugation_mk
#print axioms ICFallDegrees.WeierstrassConjugation.coordinateConjugation_Y
#print axioms ICFallDegrees.WeierstrassConjugation.coordinateConjugation_involutive
#print axioms ICFallDegrees.WeierstrassConjugation.coordinateConjugation_injective
#print axioms ICFallDegrees.WeierstrassConjugation.coordinateConjugation_basis
#print axioms ICFallDegrees.WeierstrassConjugation.mul_coordinateConjugation
#print axioms ICFallDegrees.WeierstrassConjugation.pointEval_coordinateConjugation
#print axioms ICFallDegrees.WeierstrassConjugation.fieldConjugation_map
#print axioms ICFallDegrees.WeierstrassConjugation.fieldConjugation_involutive
#print axioms ICFallDegrees.WeierstrassConjugation.fieldConjugation_polynomial
#print axioms ICFallDegrees.WeierstrassConjugation.fieldConjugation_X
#print axioms ICFallDegrees.WeierstrassConjugation.fieldConjugation_Y
#print axioms ICFallDegrees.WeierstrassConjugation.fraction_mul_fieldConjugation
