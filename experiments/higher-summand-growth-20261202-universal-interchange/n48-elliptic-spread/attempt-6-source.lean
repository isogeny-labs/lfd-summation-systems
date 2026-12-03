import ICFallDegrees.GrowthEllipticBaseChange
import ICFallDegrees.GrowthEllipticCofactorHeight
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

The coefficient and curve transport adapters feed the actual replacement
height theorem, then the existing circuit and spread-to-FEI laws.
-/

noncomputable section

namespace ICFallDegrees.GrowthEllipticSpread

open GrowthSecant GrowthSpread HigherSummandFunctionField
open GrowthNonTorsionInfinitySecant
open GrowthEllipticDerivation GrowthEllipticFrobenius GrowthEllipticBaseChange
open GrowthEllipticPlaces GrowthEllipticProductFormula GrowthEllipticCofactorHeight
open GrowthCircuitErasedBasis GrowthCircuitReplacementFin
open GrowthReduction GrowthCounting
open scoped BigOperators Multiplicative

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

/-- Every valuation exponent of an actual mapped Frobenius coefficient is a multiple of p. -/
theorem mapped_frobenius_exponent {F L : Type*} [Field F] [Field L]
    [Algebra (ZMod p) F] (φ : F →+* L) (c : frobeniusField p F) (hc : c ≠ 0)
    (v : Valuation L ℤₘ₀) :
    ∃ z : ℤ, valuationExponent v (φ (c : F)) = (p : ℤ) * z := by
  have hcF : (c : F) ≠ 0 := fun h => hc (Subtype.ext h)
  have hcL : φ (c : F) ≠ 0 := by simpa only [map_zero] using φ.injective.ne hcF
  obtain ⟨u, hpow⟩ := mapped_frobenius_exists_pow p φ c
  have hu : u ≠ 0 := by
    intro hz
    apply hcL
    rw [← hpow, hz, zero_pow (Fact.out : p.Prime).ne_zero]
  refine ⟨valuationExponent v u, ?_⟩
  rw [← hpow, valuationExponent_pow v u hu p]

end FrobeniusCoefficients

section ActualExponents

variable {K : Type*} [Field K]

/-- N27's exact infinity value, expressed in the actual integer-exponent convention. -/
theorem infinity_monomial_ratio_exponent (a b t Y : K) (h2 : (2 : K) ≠ 0)
    (ht : t ≠ 0) (e e' : Fin 2 →₀ ℕ) :
    valueExponent a b h2 0
      (mono (coordinates a b t Y) e / mono (coordinates a b t Y) e') =
      2 * ((e 0 : ℤ) - e' 0) := by
  apply (valueExponent_eq_iff a b h2 0 _
    (div_ne_zero (monomial_ne_zero a b t Y ht e)
      (monomial_ne_zero a b t Y ht e')) _).mpr
  exact infinityValue_mono_ratio a b t Y ht e e'

/-- N27's exact target value uses the same actual nonsingular-point valuation. -/
theorem target_monomial_ratio_exponent (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (t Y : K) (hR : Y^2 = cubic a b t)
    (hY : Y ≠ 0) (ht : t ≠ 0) (e e' : Fin 2 →₀ ℕ) :
    valueExponent a b h2 (pointOfSquare a b hΔ t Y hR)
      (mono (coordinates a b t Y) e / mono (coordinates a b t Y) e') =
      2 * ((e 1 : ℤ) - e' 1) := by
  apply (valueExponent_eq_iff a b h2 (pointOfSquare a b hΔ t Y hR) _
    (div_ne_zero (monomial_ne_zero a b t Y ht e)
      (monomial_ne_zero a b t Y ht e')) _).mpr
  change GrowthEllipticConjugationValuation.finitePointValuation a b t Y
    (nonsingularOfSquare a b hΔ t Y hR) h2 _ = _
  rw [GrowthEllipticConjugationValuation.finitePointValuation_eq_target a b t Y _ h2
    (GrowthNonTorsionTargetSecant.target_not_neg a b t Y h2 hY)]
  exact targetValue_mono_ratio a b t Y hR h2 hY ht e e'

end ActualExponents

section PrimeFieldSpread

variable (p : ℕ) [Fact p.Prime] (hp : 2 < p)

include hp

private theorem two_ne_zero : (2 : ZMod p) ≠ 0 := by
  intro hz
  exact (Nat.not_dvd_of_pos_of_lt (by decide) hp)
    ((ZMod.natCast_zmod_eq_zero_iff_dvd 2 p).mp hz)

/-- Original Frobenius independence and a genuine replacement relation give the sharp p-distance bound. -/
theorem replacement_modular_bound {L : Type*} [Field L] [IsAlgClosed L]
    (f : ZMod p →+* L) (a b t Y : ZMod p) (hΔ : (shortCurve a b).Δ ≠ 0)
    (hR : Y^2 = cubic a b t) (hY : Y ≠ 0) (ht : t ≠ 0) {n : ℕ}
    (e : Fin n → (Fin 2 →₀ ℕ)) (enew : Fin 2 →₀ ℕ)
    (c : Fin n → frobeniusField p (shortCurve a b).FunctionField) (i : Fin n)
    (hci : c i ≠ 0)
    (hind : LinearIndependent (frobeniusField p (shortCurve a b).FunctionField)
      (fun j => mono (coordinates a b t Y) (e j)))
    (hrel : mono (coordinates a b t Y) enew =
      ∑ j, (c j : (shortCurve a b).FunctionField) * mono (coordinates a b t Y) (e j)) :
    ∃ z₁ z₂ : ℤ,
      |2 * ((enew 0 : ℤ) - e i 0) - (p : ℤ) * z₁| +
        |2 * ((enew 1 : ℤ) - e i 1) - (p : ℤ) * z₂| ≤
        6 * (n : ℤ) * ((n : ℤ) - 1) := by
  let φ := fieldMap f a b
  let c' : Fin n → (shortCurve (f a) (f b)).FunctionField :=
    fun j => φ (c j : (shortCurve a b).FunctionField)
  have h2' : (2 : L) ≠ 0 := by
    simpa only [map_ofNat, map_zero] using f.injective.ne (two_ne_zero p hp)
  have hΔ' := shortCurve_map_discriminant_ne_zero f a b hΔ
  have hR' := map_point_equation f a b t Y hR
  have hY' : f Y ≠ 0 := by simpa only [map_zero] using f.injective.ne hY
  have ht' : f t ≠ 0 := by simpa only [map_zero] using f.injective.ne ht
  have hc' : ∀ j, fieldDerivation (f a) (f b) (c' j) = 0 :=
    fun j => fieldDerivation_map_frobenius p f a b (c j)
  have hciF : (c i : (shortCurve a b).FunctionField) ≠ 0 :=
    fun h => hci (Subtype.ext h)
  have hci' : c' i ≠ 0 := by
    simpa only [map_zero] using φ.injective.ne hciF
  have hrel' := fieldMap_monomial_relation f a b t Y e enew
    (fun j => (c j : (shortCurve a b).FunctionField)) hrel
  have hW := GrowthEllipticBaseChange.monomial_det_ne_zero p hp f a b t Y e hind
  have hheight := replacement_two_point_bound_quadratic (f a) (f b) hΔ' h2'
    (f t) (f Y) hR' hY' ht' e enew c' i hc' hci' hrel' hW
  let R := pointOfSquare (f a) (f b) hΔ' (f t) (f Y) hR'
  obtain ⟨z₀, hz₀⟩ := mapped_frobenius_exponent p φ (c i) hci
    (pointValuation (f a) (f b) h2' 0)
  obtain ⟨zR, hzR⟩ := mapped_frobenius_exponent p φ (c i) hci
    (pointValuation (f a) (f b) h2' R)
  change valueExponent (f a) (f b) h2' 0 (c' i) = (p : ℤ) * z₀ at hz₀
  change valueExponent (f a) (f b) h2' R (c' i) = (p : ℤ) * zR at hzR
  let u := mono (coordinates (f a) (f b) (f t) (f Y)) (e i)
  let g := mono (coordinates (f a) (f b) (f t) (f Y)) enew
  have hu : u ≠ 0 := monomial_ne_zero (f a) (f b) (f t) (f Y) ht' (e i)
  have hg : g ≠ 0 := monomial_ne_zero (f a) (f b) (f t) (f Y) ht' enew
  have hO : valueExponent (f a) (f b) h2' 0 (c' i * u / g) =
      -2 * ((enew 0 : ℤ) - e i 0) + (p : ℤ) * z₀ := by
    rw [mul_div_assoc, valueExponent_mul (f a) (f b) h2' 0 (c' i) (u/g)
      hci' (div_ne_zero hu hg), hz₀]
    change (p : ℤ) * z₀ + valueExponent (f a) (f b) h2' 0
      (mono (coordinates (f a) (f b) (f t) (f Y)) (e i) /
        mono (coordinates (f a) (f b) (f t) (f Y)) enew) = _
    rw [infinity_monomial_ratio_exponent (f a) (f b) (f t) (f Y) h2' ht']
    ring
  have hT : valueExponent (f a) (f b) h2' R (c' i * u / g) =
      -2 * ((enew 1 : ℤ) - e i 1) + (p : ℤ) * zR := by
    rw [mul_div_assoc, valueExponent_mul (f a) (f b) h2' R (c' i) (u/g)
      hci' (div_ne_zero hu hg), hzR]
    change (p : ℤ) * zR + valueExponent (f a) (f b) h2'
      (pointOfSquare (f a) (f b) hΔ' (f t) (f Y) hR')
      (mono (coordinates (f a) (f b) (f t) (f Y)) (e i) /
        mono (coordinates (f a) (f b) (f t) (f Y)) enew) = _
    rw [target_monomial_ratio_exponent (f a) (f b) hΔ' h2'
      (f t) (f Y) hR' hY' ht']
    ring
  exact GrowthPoleArithmetic.spread_from_two_pole_orders p
    (enew 0) (e i 0) (enew 1) (e i 1) (6 * (n : ℤ) * ((n : ℤ) - 1))
    _ _ z₀ zR hO hT hheight

/-- Every distinct pair in an actual Frobenius circuit inherits the proved replacement bound. -/
theorem distinct_circuit_pair_bound (a b t Y : ZMod p)
    (hΔ : (shortCurve a b).Δ ≠ 0) (hR : Y^2 = cubic a b t)
    (hY : Y ≠ 0) (ht : t ≠ 0)
    (J : Finset (Fin 2 →₀ ℕ))
    (hcirc : Circuit (frobeniusField p (shortCurve a b).FunctionField)
      (mono (coordinates a b t Y)) J)
    (x y : Fin 2 →₀ ℕ) (hx : x ∈ J) (hy : y ∈ J) (hyx : y ≠ x) :
    ∃ z₁ z₂ : ℤ,
      |2 * ((x 0 : ℤ) - y 0) - (p : ℤ) * z₁| +
        |2 * ((x 1 : ℤ) - y 1) - (p : ℤ) * z₂| ≤
        6 * ((J.card : ℤ) - 1) * ((J.card : ℤ) - 2) := by
  classical
  let e : Fin (J.erase x).card → (Fin 2 →₀ ℕ) :=
    fun j => (((Finset.equivFin (J.erase x)).symm j).1)
  have hind := erase_reindex_linearIndependent (mono (coordinates a b t Y)) J hcirc x hx
  obtain ⟨c, hc, hrel⟩ := exists_replacement_fin (mono (coordinates a b t Y)) J hcirc x hx
  have hrel' : mono (coordinates a b t Y) x =
      ∑ j, (c j : (shortCurve a b).FunctionField) * mono (coordinates a b t Y) (e j) := by
    simpa only [Algebra.smul_def] using hrel
  obtain ⟨i, hi⟩ := erase_reindex_contains J x y hx hy hyx
  obtain ⟨z₁, z₂, hb⟩ := replacement_modular_bound p hp
    (algebraMap (ZMod p) (AlgebraicClosure (ZMod p))) a b t Y hΔ hR hY ht
    e x c i (hc i) hind hrel'
  refine ⟨z₁, z₂, ?_⟩
  have hcard : 1 ≤ J.card := Finset.card_pos.mpr ⟨x, hx⟩
  have hrnat := Finset.card_erase_of_mem hx
  have hr : ((J.erase x).card : ℤ) = (J.card : ℤ) - 1 := by omega
  have hbudget : 6 * ((J.erase x).card : ℤ) * (((J.erase x).card : ℤ) - 1) =
      6 * ((J.card : ℤ) - 1) * ((J.card : ℤ) - 2) := by rw [hr]; ring
  have hb' : |2 * ((x 0 : ℤ) - y 0) - (p : ℤ) * z₁| +
      |2 * ((x 1 : ℤ) - y 1) - (p : ℤ) * z₂| ≤
      6 * ((J.erase x).card : ℤ) * (((J.erase x).card : ℤ) - 1) := by
    simpa only [e, hi] using hb
  exact hb'.trans_eq hbudget

/-- The actual prime-field, non-two-torsion standard function field satisfies circuit spread. -/
theorem actual_spread_bound (a b t Y : ZMod p) (hΔ : (shortCurve a b).Δ ≠ 0)
    (hR : Y^2 = cubic a b t) (hY : Y ≠ 0) (ht : t ≠ 0) :
    SpreadBound (frobeniusField p (shortCurve a b).FunctionField)
      (coordinates a b t Y) p := by
  intro J hcirc x hx y hy
  by_cases hyx : y = x
  · subst y
    refine ⟨0, 0, ?_⟩
    simp only [sub_self, mul_zero, sub_zero, abs_zero, zero_add]
    have hcard : 1 ≤ J.card := Finset.card_pos.mpr ⟨x, hx⟩
    by_cases hone : J.card = 1
    · simp only [hone, Nat.cast_one, sub_self, mul_zero, zero_mul, le_refl]
    · have htwo : (2 : ℤ) ≤ (J.card : ℤ) := by omega
      have hnonneg := mul_nonneg (show 0 ≤ (J.card : ℤ) - 1 by omega)
        (show 0 ≤ (J.card : ℤ) - 2 by omega)
      nlinarith
  · exact distinct_circuit_pair_bound p hp a b t Y hΔ hR hY ht J hcirc x y hx hy hyx

/-- Actual spread discharges the existing FEI theorem for the literal source kernel. -/
theorem actual_fei (a b t Y : ZMod p) (hΔ : (shortCurve a b).Δ ≠ 0)
    (hR : Y^2 = cubic a b t) (hY : Y ≠ 0) (ht : t ≠ 0)
    (k w lam : ℕ) (hlarge : 2 * 2^k + 1 ≤ p)
    (hlam : LambdaBound w lam) (h1 : 1 ≤ lam) (hk : w + lam + 1 ≤ k) :
    FEI (sourceKernel a b t Y) k w :=
  GrowthSpread.fei_of_spread
    (F₀ := frobeniusField p (shortCurve a b).FunctionField)
    (coordinates a b t Y) p k w lam (Or.inr hlarge)
    (actual_spread_bound p hp a b t Y hΔ hR hY ht) hlam h1 hk

/-- The existing explicit linear depth threshold gives actual FEI at weight D-1. -/
theorem actual_fei_linear (a b t Y : ZMod p) (hΔ : (shortCurve a b).Δ ≠ 0)
    (hR : Y^2 = cubic a b t) (hY : Y ≠ 0) (ht : t ≠ 0)
    (k D : ℕ) (hD : 1 ≤ D) (hlarge : 2 * 2^k + 1 ≤ p) (hk : 14*D+10 ≤ k) :
    FEI (sourceKernel a b t Y) k (D-1) :=
  actual_fei p hp a b t Y hΔ hR hY ht k (D-1) (13*(D-1)+23)
    hlarge (lambdaBound_linear _) (by omega) (by omega)

end PrimeFieldSpread

end ICFallDegrees.GrowthEllipticSpread

#print axioms ICFallDegrees.GrowthEllipticSpread.shortCurve_map_discriminant
#print axioms ICFallDegrees.GrowthEllipticSpread.shortCurve_map_discriminant_ne_zero
#print axioms ICFallDegrees.GrowthEllipticSpread.map_point_equation
#print axioms ICFallDegrees.GrowthEllipticSpread.fieldMap_monomial_relation
#print axioms ICFallDegrees.GrowthEllipticSpread.mapped_frobenius_exists_pow
#print axioms ICFallDegrees.GrowthEllipticSpread.fieldDerivation_map_frobenius
#print axioms ICFallDegrees.GrowthEllipticSpread.mapped_frobenius_exponent
#print axioms ICFallDegrees.GrowthEllipticSpread.infinity_monomial_ratio_exponent
#print axioms ICFallDegrees.GrowthEllipticSpread.target_monomial_ratio_exponent
#print axioms ICFallDegrees.GrowthEllipticSpread.replacement_modular_bound
#print axioms ICFallDegrees.GrowthEllipticSpread.distinct_circuit_pair_bound
#print axioms ICFallDegrees.GrowthEllipticSpread.actual_spread_bound
#print axioms ICFallDegrees.GrowthEllipticSpread.actual_fei
#print axioms ICFallDegrees.GrowthEllipticSpread.actual_fei_linear
