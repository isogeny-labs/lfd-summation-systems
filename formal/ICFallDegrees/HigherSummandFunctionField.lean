import N26OrderTwoTargetTransport
import ICFallDegrees.GrowthNonTorsionTargetSecant
import ICFallDegrees.GrowthMain

/-!
# Concrete function-field and prime-kernel data for both parity targets

All coordinates and valuations live in the already-constructed standard
function field of the short Weierstrass curve. The evaluation kernel is an
actual ideal. Circuit spread and FEI are not included as fields or premises
of the data constructed here, and are not asserted by this module.
-/

noncomputable section

namespace ICFallDegrees.HigherSummandFunctionField

open GrowthReduction GrowthSpread GrowthSecant
open GrowthNonTorsionInfinity GrowthNonTorsionInfinitySecant
open GrowthNonTorsionTargetSecant
open scoped Multiplicative

section Field

variable {K : Type*} [Field K]

/-- The older explicit constant map is the standard scalar-tower algebra map. -/
theorem constants_eq_algebraMap (W : WeierstrassCurve.Affine K) :
    constants W = algebraMap K W.FunctionField := by
  ext c
  simp only [constants, RingHom.comp_apply, ← IsScalarTower.algebraMap_apply]
  change (algebraMap (Polynomial K) W.FunctionField)
    ((algebraMap K (Polynomial K)) c) = _
  exact (IsScalarTower.algebraMap_apply K (Polynomial K) W.FunctionField c).symm

/-- The exact two coordinates in the existing standard function field. -/
def coordinates (a b t Y : K) : Fin 2 → (shortCurve a b).FunctionField :=
  fun i => if i = 0 then fieldX (shortCurve a b)
    else companionX (shortCurve a b) a b t Y

theorem coordinates_ne_zero (a b t Y : K) (ht : t ≠ 0) :
    ∀ i, coordinates a b t Y i ≠ 0 := by
  intro i
  fin_cases i
  · simpa [coordinates] using fieldX_ne_constant (shortCurve a b) (0 : K)
  · simpa [coordinates] using companion_ne_zero (shortCurve a b) a b t Y ht

/-- The exact S3at equation used in GrowthMain, with the standard K-algebra map. -/
theorem coordinates_on_curve (a b t Y : K) (hR : Y^2 = cubic a b t) :
    S3at a b t (coordinates a b t Y) = 0 := by
  simpa [S3at, coordinates, GrowthSecant.s3, constants_eq_algebraMap, _root_.map_ofNat] using
    shortCurve_s3 a b t Y hR

/-- The actual polynomial evaluation kernel for the concrete coordinate vector. -/
def sourceKernel (a b t Y : K) : Ideal (Q K) :=
  RingHom.ker (MvPolynomial.aeval (coordinates a b t Y) :
    Q K →ₐ[K] (shortCurve a b).FunctionField)

instance sourceKernel_isPrime (a b t Y : K) : (sourceKernel a b t Y).IsPrime :=
  GrowthMain.ker_isPrime (coordinates a b t Y)

theorem X_not_mem_sourceKernel (a b t Y : K) (ht : t ≠ 0) (i : Fin 2) :
    (MvPolynomial.X i : Q K) ∉ sourceKernel a b t Y :=
  GrowthMain.X_not_mem_ker (coordinates_ne_zero a b t Y ht) i

theorem S3poly_mem_sourceKernel (a b t Y : K) (hR : Y^2 = cubic a b t) :
    S3poly a b t ∈ sourceKernel a b t Y :=
  GrowthMain.S3poly_mem_ker (coordinates_on_curve a b t Y hR)

/-- GrowthSpread's monomial is the existing standard-field monomial, exactly. -/
theorem mono_eq_monomial (a b t Y : K) (e : Fin 2 →₀ ℕ) :
    mono (coordinates a b t Y) e =
      GrowthNonTorsionInfinitySecant.monomial (shortCurve a b) a b t Y (e 0) (e 1) := by
  simp [mono, coordinates, GrowthNonTorsionInfinitySecant.monomial]

/-- The first exact exponent difference, inherited from the actual infinity valuation. -/
theorem infinityValue_mono_ratio (a b t Y : K) (ht : t ≠ 0)
    (e e' : Fin 2 →₀ ℕ) :
    infinityValuation (shortCurve a b)
      (mono (coordinates a b t Y) e / mono (coordinates a b t Y) e') =
      ↑(Multiplicative.ofAdd (2*((e 0 : ℤ) - e' 0))) := by
  rw [mono_eq_monomial, mono_eq_monomial]
  exact infinityValuation_monomial_ratio (shortCurve a b) a b t Y ht
    (e 0) (e 1) (e' 0) (e' 1)

/-- The second exact exponent difference, inherited from the actual target valuation. -/
theorem targetValue_mono_ratio (a b t Y : K) (hR : Y^2 = cubic a b t)
    (h2 : (2 : K) ≠ 0) (hY : Y ≠ 0) (ht : t ≠ 0) (e e' : Fin 2 →₀ ℕ) :
    secantTargetValuation a b t Y hR h2 hY
      (mono (coordinates a b t Y) e / mono (coordinates a b t Y) e') =
      ↑(Multiplicative.ofAdd (2*((e 1 : ℤ) - e' 1))) := by
  rw [mono_eq_monomial, mono_eq_monomial]
  exact targetValuation_monomial_ratio a b t Y hR h2 hY ht
    (e 0) (e 1) (e' 0) (e' 1)

/-- The original E0 target gives the exact ideal data for N23's even slice. -/
theorem e0_even_kernel_data (t Y : K) (hR : Y^2 = t^3 - 1) (ht : t ≠ 0) :
    (∀ i : Fin 2, (MvPolynomial.X i : Q K) ∉ sourceKernel 0 (-1) t Y) ∧
      S3poly 0 (-1) t ∈ sourceKernel 0 (-1) t Y := by
  refine ⟨fun i => X_not_mem_sourceKernel 0 (-1) t Y ht i, ?_⟩
  apply S3poly_mem_sourceKernel
  simpa [cubic, sub_eq_add_neg] using hR

end Field

/-- N26 supplies the exact ideal data for N23's odd translated target. -/
theorem e0_odd_kernel_data (p : ℕ) [Fact p.Prime] (hp : 5 < p)
    (t Y : ZMod p) (hR : Y^2 = t^3 - 1) (hY : Y ≠ 0)
    (ht1 : t ≠ 1) (htm2 : t ≠ -2) :
    (∀ i : Fin 2, (MvPolynomial.X i : Q (ZMod p)) ∉
      sourceKernel 0 (-1) ((t+2)/(t-1)) (-3*Y/(t-1)^2)) ∧
      S3poly 0 (-1) ((t+2)/(t-1)) ∈
        sourceKernel 0 (-1) ((t+2)/(t-1)) (-3*Y/(t-1)^2) := by
  obtain ⟨hcurve, hzero, _, _⟩ :=
    HigherSummandTargetTransport.e0_target_transport_zmod p hp t Y hR hY ht1 htm2
  exact e0_even_kernel_data _ _ hcurve hzero

end ICFallDegrees.HigherSummandFunctionField

#print axioms ICFallDegrees.HigherSummandFunctionField.constants_eq_algebraMap
#print axioms ICFallDegrees.HigherSummandFunctionField.coordinates_ne_zero
#print axioms ICFallDegrees.HigherSummandFunctionField.coordinates_on_curve
#print axioms ICFallDegrees.HigherSummandFunctionField.sourceKernel_isPrime
#print axioms ICFallDegrees.HigherSummandFunctionField.X_not_mem_sourceKernel
#print axioms ICFallDegrees.HigherSummandFunctionField.S3poly_mem_sourceKernel
#print axioms ICFallDegrees.HigherSummandFunctionField.mono_eq_monomial
#print axioms ICFallDegrees.HigherSummandFunctionField.infinityValue_mono_ratio
#print axioms ICFallDegrees.HigherSummandFunctionField.targetValue_mono_ratio
#print axioms ICFallDegrees.HigherSummandFunctionField.e0_even_kernel_data
#print axioms ICFallDegrees.HigherSummandFunctionField.e0_odd_kernel_data
