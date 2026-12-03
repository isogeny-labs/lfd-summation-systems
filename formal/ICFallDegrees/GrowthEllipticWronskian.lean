import ICFallDegrees.GrowthEllipticFrobenius
import ICFallDegrees.DifferentialWronskian

/-!
# Wronskians on the actual standard function field

The generic Wronskian criterion is instantiated using the proved p-th-power
constant field. Both the unscaled tangent derivation and its normalized
version are retained. Linear independence is an explicit input; no local
valuation, global height, circuit-spread or FEI conclusion is asserted.
-/

noncomputable section

namespace ICFallDegrees.GrowthEllipticWronskian

open GrowthNonTorsionInfinitySecant GrowthEllipticDerivation GrowthEllipticFrobenius
open HigherSummandFunctionField

/-- The unscaled field derivation is nonzero because its normalized multiple is. -/
theorem fieldDerivation_ne_zero {K : Type*} [Field K] (a b : K) (h2 : (2 : K) ≠ 0) :
    fieldDerivation a b ≠ 0 := by
  intro h
  apply normalizedDerivation_ne_zero a b h2
  simp only [normalizedDerivation, h, smul_zero]

section PrimeField

variable (p : ℕ) [Fact p.Prime] (hp : 2 < p) (a b : ZMod p)

include hp

/-- The exact standard-field instance of the generic differential Wronskian criterion. -/
theorem det_ne_zero_of_linearIndependent
    (D : Derivation (ZMod p) (shortCurve a b).FunctionField (shortCurve a b).FunctionField)
    (hD : D ≠ 0) {n : ℕ} (f : Fin n → (shortCurve a b).FunctionField)
    (hf : LinearIndependent (frobeniusField p (shortCurve a b).FunctionField) f) :
    (DifferentialWronskian.matrix D f).det ≠ 0 := by
  apply DifferentialWronskian.det_ne_zero_of_linearIndependent D ?_ f hf
  intro z hz
  exact ⟨⟨z, (standard_derivation_eq_zero_iff_mem p hp a b D hD z).mp hz⟩, rfl⟩

private theorem two_ne_zero : (2 : ZMod p) ≠ 0 := by
  intro hz
  exact (Nat.not_dvd_of_pos_of_lt (by decide) hp)
    ((ZMod.natCast_zmod_eq_zero_iff_dvd 2 p).mp hz)

theorem fieldDerivation_det_ne_zero {n : ℕ} (f : Fin n → (shortCurve a b).FunctionField)
    (hf : LinearIndependent (frobeniusField p (shortCurve a b).FunctionField) f) :
    (DifferentialWronskian.matrix (fieldDerivation a b) f).det ≠ 0 :=
  det_ne_zero_of_linearIndependent p hp a b (fieldDerivation a b)
    (fieldDerivation_ne_zero a b (two_ne_zero p hp)) f hf

theorem normalizedDerivation_det_ne_zero {n : ℕ}
    (f : Fin n → (shortCurve a b).FunctionField)
    (hf : LinearIndependent (frobeniusField p (shortCurve a b).FunctionField) f) :
    (DifferentialWronskian.matrix (normalizedDerivation a b) f).det ≠ 0 :=
  det_ne_zero_of_linearIndependent p hp a b (normalizedDerivation a b)
    (normalizedDerivation_ne_zero a b (two_ne_zero p hp)) f hf

/-- The unscaled-derivation Wronskian for the exact source-coordinate monomials. -/
theorem monomial_det_ne_zero (t Y : ZMod p) {n : ℕ} (e : Fin n → (Fin 2 →₀ ℕ))
    (he : LinearIndependent (frobeniusField p (shortCurve a b).FunctionField)
      (fun i => GrowthSpread.mono (coordinates a b t Y) (e i))) :
    (DifferentialWronskian.matrix (fieldDerivation a b)
      (fun i => GrowthSpread.mono (coordinates a b t Y) (e i))).det ≠ 0 :=
  fieldDerivation_det_ne_zero p hp a b _ he

end PrimeField

end ICFallDegrees.GrowthEllipticWronskian

#print axioms ICFallDegrees.GrowthEllipticWronskian.fieldDerivation_ne_zero
#print axioms ICFallDegrees.GrowthEllipticWronskian.det_ne_zero_of_linearIndependent
#print axioms ICFallDegrees.GrowthEllipticWronskian.fieldDerivation_det_ne_zero
#print axioms ICFallDegrees.GrowthEllipticWronskian.normalizedDerivation_det_ne_zero
#print axioms ICFallDegrees.GrowthEllipticWronskian.monomial_det_ne_zero
