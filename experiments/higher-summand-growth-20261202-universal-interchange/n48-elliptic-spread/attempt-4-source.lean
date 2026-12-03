import ICFallDegrees.GrowthEllipticBaseChange
import ICFallDegrees.GrowthCircuitReplacementFin
import ICFallDegrees.GrowthCircuitErasedBasis
import ICFallDegrees.GrowthPoleArithmetic
import ICFallDegrees.GrowthBoxSpread
import Mathlib.FieldTheory.IsAlgClosed.AlgebraicClosure

/-!
# Actual prime-field elliptic circuit spread

The coefficient field and monomials are the existing original standard
function-field objects. Base change transports the already nonzero
Wronskian and the actual replacement relation. It does not assume that
linear independence survives enlargement of the coefficient field.

This module is under construction. The currently present declarations
are the coefficient and curve transport adapters; the actual height,
circuit spread and FEI endpoints are subsequent consumers.
-/

noncomputable section

namespace ICFallDegrees.GrowthEllipticSpread

open GrowthSecant GrowthSpread HigherSummandFunctionField
open GrowthNonTorsionInfinitySecant
open GrowthEllipticDerivation GrowthEllipticFrobenius GrowthEllipticBaseChange
open scoped BigOperators

section Transport

variable {K L : Type*} [Field K] [Field L]

private theorem map_finite_linear_relation {A B ι : Type*}
    [CommSemiring A] [CommSemiring B] [Fintype ι]
    (φ : A →+* B) (g : A) (c u : ι → A)
    (h : g = ∑ j, c j * u j) : φ g = ∑ j, φ (c j) * φ (u j) := by
  rw [h, map_sum]
  simp only [map_mul]

/-- The actual short-curve discriminant is preserved by the existing coefficient map. -/
theorem shortCurve_map_discriminant (f : K →+* L) (a b : K) :
    (shortCurve (f a) (f b)).Δ = f (shortCurve a b).Δ := by
  rw [← shortCurve_map f a b]
  exact (shortCurve a b).map_Δ f

/-- Injectivity preserves the actual nonsingularity guard. -/
theorem shortCurve_map_discriminant_ne_zero (f : K →+* L) (a b : K)
    (hΔ : (shortCurve a b).Δ ≠ 0) : (shortCurve (f a) (f b)).Δ ≠ 0 := by
  rw [shortCurve_map_discriminant]
  simpa only [map_zero] using f.injective.ne hΔ

/-- The target remains on the literal mapped short curve. -/
theorem map_point_equation (f : K →+* L) (a b t Y : K)
    (hR : Y^2 = cubic a b t) : (f Y)^2 = cubic (f a) (f b) (f t) := by
  simpa only [cubic, map_pow, map_add, map_mul] using congrArg f hR

/-- A genuine monomial replacement relation maps to the same literal family. -/
theorem fieldMap_monomial_relation (f : K →+* L) (a b t Y : K)
    {n : ℕ} (e : Fin n → (Fin 2 →₀ ℕ)) (enew : Fin 2 →₀ ℕ)
    (c : Fin n → (shortCurve a b).FunctionField)
    (hrel : mono (coordinates a b t Y) enew =
      ∑ j, c j * mono (coordinates a b t Y) (e j)) :
    mono (coordinates (f a) (f b) (f t) (f Y)) enew =
      ∑ j, fieldMap f a b (c j) *
        mono (coordinates (f a) (f b) (f t) (f Y)) (e j) := by
  have h := map_finite_linear_relation (fieldMap f a b)
    (mono (coordinates a b t Y) enew) c
    (fun j => mono (coordinates a b t Y) (e j)) hrel
  simpa only [fieldMap_mono] using h

end Transport

section FrobeniusCoefficients

variable (p : ℕ) [Fact p.Prime]

/-- A mapped original Frobenius coefficient has an actual p-th-power witness. -/
theorem mapped_frobenius_exists_pow {F L : Type*} [Field F] [Field L]
    [Algebra (ZMod p) F] (φ : F →+* L) (c : frobeniusField p F) :
    ∃ u : L, u^p = φ (c : F) := by
  obtain ⟨u, hu⟩ := (mem_frobeniusField_iff p F (c : F)).mp c.property
  exact ⟨φ u, by rw [← map_pow, hu]⟩

/-- Original Frobenius coefficients stay differential constants after actual field transport. -/
theorem fieldDerivation_map_frobenius {L : Type*} [Field L]
    (f : ZMod p →+* L) (a b : ZMod p)
    (c : frobeniusField p (shortCurve a b).FunctionField) :
    fieldDerivation (f a) (f b)
      (fieldMap f a b (c : (shortCurve a b).FunctionField)) = 0 := by
  rw [fieldDerivation_map,
    derivation_eq_zero_of_mem p (shortCurve a b).FunctionField
      (fieldDerivation a b) (c : (shortCurve a b).FunctionField) c.property,
    map_zero]

end FrobeniusCoefficients

end ICFallDegrees.GrowthEllipticSpread

#print axioms ICFallDegrees.GrowthEllipticSpread.shortCurve_map_discriminant
#print axioms ICFallDegrees.GrowthEllipticSpread.shortCurve_map_discriminant_ne_zero
#print axioms ICFallDegrees.GrowthEllipticSpread.map_point_equation
#print axioms ICFallDegrees.GrowthEllipticSpread.fieldMap_monomial_relation
#print axioms ICFallDegrees.GrowthEllipticSpread.mapped_frobenius_exists_pow
#print axioms ICFallDegrees.GrowthEllipticSpread.fieldDerivation_map_frobenius
