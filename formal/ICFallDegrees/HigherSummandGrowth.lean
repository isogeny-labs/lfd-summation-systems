import ICFallDegrees.HigherSummandUnit
import ICFallDegrees.GrowthEllipticSpread
import ICFallDegrees.ChainQuotient

/-!
# Growth of the actual normalized higher-summand source

The literal stage-j source has j+2 summand variables. Actual prime and
target witnesses supply its unit ideal. The proved elliptic FEI and the
exact parity slices give the lower bound, while reduced chain normal
forms give the unconditional dimension upper bound. No analytic model,
FEI or unit-ideal premise remains in the final existence theorem.
-/

noncomputable section

namespace ICFallDegrees.HigherSummandGrowth

open MvPolynomial FiniteQuotient ChainQuotient ChainClosureBridge
open GrowthSecant GrowthNonTorsionInfinitySecant HigherSummandFunctionField

/-- The standard E0 discriminant, with its prime factors explicit. -/
theorem e0_discriminant {K : Type*} [Field K] :
    (shortCurve (0 : K) (-1)).Δ = -((2 : K)^4 * 3^3) := by
  norm_num [shortCurve, WeierstrassCurve.Δ, WeierstrassCurve.b₂,
    WeierstrassCurve.b₄, WeierstrassCurve.b₆, WeierstrassCurve.b₈]

theorem e0_good_characteristic (p : ℕ) [Fact p.Prime] (hp : 5 < p) :
    (2 : ZMod p) ≠ 0 ∧ (shortCurve (0 : ZMod p) (-1)).Δ ≠ 0 := by
  have h2 : (2 : ZMod p) ≠ 0 := by
    intro hz
    exact (Nat.not_dvd_of_pos_of_lt (by decide : 0 < 2) (by omega : 2 < p))
      ((ZMod.natCast_zmod_eq_zero_iff_dvd 2 p).mp hz)
  have h3 : (3 : ZMod p) ≠ 0 := by
    intro hz
    exact (Nat.not_dvd_of_pos_of_lt (by decide : 0 < 3) (by omega : 3 < p))
      ((ZMod.natCast_zmod_eq_zero_iff_dvd 3 p).mp hz)
  refine ⟨h2, ?_⟩
  rw [e0_discriminant]
  exact neg_ne_zero.mpr (mul_ne_zero (pow_ne_zero 4 h2) (pow_ne_zero 3 h3))

/-- The actual source normal form gives the existing dimension upper bound directly. -/
theorem inputs_lfd_bound {K : Type*} [Field K] (two_ne : (2 : K) ≠ 0)
    (j k : ℕ) (hk : 0 < k) (a b t : K) :
    HasLFDBound (HigherSummandRaw.inputs j k hk a b t) ((j+2)*k+1) := by
  apply reduced_inputs_lfd_bound (j+2) k two_ne
    {HigherSummandRaw.normalized j k hk a b t}
  intro f hf
  rcases Set.mem_singleton_iff.mp hf with rfl
  exact normalForm_reduced _ _ _

/-- Both exact parity slices consume actual elliptic FEI at their respective targets. -/
theorem e0_inputs_lfd_gt (p j k D : ℕ) [Fact p.Prime] (hp : 5 < p)
    (hk : 0 < k) (depth : j+2 ≤ k) (hD : 1 ≤ D)
    (hlarge : 2*2^k+1 ≤ p) (hlinear : 14*D+10 ≤ k)
    (t Y : ZMod p) (hcurve : Y^2 = t^3-1) (hY : Y ≠ 0)
    (ht0 : t ≠ 0) (ht1 : t ≠ 1) (htm2 : t ≠ -2)
    (unit : (1 : P ((j+2)*k) (ZMod p)) ∈
      Ideal.span (HigherSummandRaw.inputs j k hk 0 (-1) t)) :
    ¬ HasLFDBound (HigherSummandRaw.inputs j k hk 0 (-1) t) D := by
  obtain ⟨h2, hΔ⟩ := e0_good_characteristic p hp
  have hp2 : 2 < p := by omega
  rcases Nat.even_or_odd j with ⟨r, hr⟩ | ⟨r, hr⟩
  · have hj : j = 2*r := by omega
    rcases hj with rfl
    obtain ⟨hX, hS⟩ := e0_even_kernel_data t Y hcurve ht0
    have hR : Y^2 = cubic (0 : ZMod p) (-1) t := by
      simpa only [cubic, zero_mul, add_zero, sub_eq_add_neg] using hcurve
    have hfei := GrowthEllipticSpread.actual_fei_linear p hp2 0 (-1) t Y hΔ hR hY ht0
      k D hD hlarge hlinear
    simpa only [sub_zero] using
      HigherSummandRaw.inputs_even_lfd_gt h2 r k hk depth (0 : ZMod p) t
        (sourceKernel 0 (-1) t Y) hX (by simpa only [sub_zero] using hS) D hfei
        (by simpa only [sub_zero] using unit)
  · have hj : j = 2*r+1 := by omega
    rcases hj with rfl
    obtain ⟨hcurve', ht0', _, hY'⟩ :=
      HigherSummandTargetTransport.e0_target_transport_zmod p hp t Y hcurve hY ht1 htm2
    obtain ⟨hX, hS⟩ := e0_odd_kernel_data p hp t Y hcurve hY ht1 htm2
    have hR' : (-3*Y/(t-1)^2)^2 = cubic (0 : ZMod p) (-1) ((t+2)/(t-1)) := by
      simpa only [cubic, zero_mul, add_zero, sub_eq_add_neg] using hcurve'
    have hfei := GrowthEllipticSpread.actual_fei_linear p hp2 0 (-1)
      ((t+2)/(t-1)) (-3*Y/(t-1)^2) hΔ hR' hY' ht0' k D hD hlarge hlinear
    simpa only [sub_zero] using
      HigherSummandRaw.inputs_odd_lfd_gt h2 r k hk depth (0 : ZMod p) t ht1
        (sourceKernel 0 (-1) ((t+2)/(t-1)) (-3*Y/(t-1)^2)) hX
        (by simpa only [add_zero, sub_zero] using hS) D hfei
        (by simpa only [sub_zero] using unit)

/-- Arbitrarily large primes carry the exact E0 source with unit, lower and upper bounds. -/
theorem exists_prime_growth (j k D L : ℕ) (depth : j+2 ≤ k)
    (hD : 1 ≤ D) (hlinear : 14*D+10 ≤ k) :
    ∃ (p : ℕ) (hp : p.Prime),
      letI : Fact p.Prime := ⟨hp⟩
      L < p ∧ 2*2^k < p ∧ 2^k ∣ p-1 ∧ p % 3 = 2 ∧
      (2*2^k)^(j+2)+5 < p ∧
      ∃ t Y : ZMod p, Y^2 = t^3-1 ∧ Y ≠ 0 ∧ t ≠ 0 ∧ t ≠ 1 ∧ t ≠ -2 ∧
        (1 : P ((j+2)*k) (ZMod p)) ∈
          Ideal.span (HigherSummandRaw.inputs j k (by omega) 0 (-1) t) ∧
        ¬ HasLFDBound (HigherSummandRaw.inputs j k (by omega) 0 (-1) t) D ∧
        HasLFDBound (HigherSummandRaw.inputs j k (by omega) 0 (-1) t) ((j+2)*k+1) := by
  have hk : 0 < k := by omega
  obtain ⟨p, hp, hrest⟩ := HigherSummandUnit.exists_prime_root_grid_unit j k L hk
  letI : Fact p.Prime := ⟨hp⟩
  rcases hrest with ⟨hL, hN, hdiv, hmod, hsize, t, Y, hcurve, hY, ht0, ht1, htm2, _, unit⟩
  have hp5 : 5 < p := by omega
  have hlarge : 2*2^k+1 ≤ p := by omega
  have h2 := (e0_good_characteristic p hp5).1
  refine ⟨p, hp, hL, hN, hdiv, hmod, hsize, t, Y, hcurve, hY, ht0, ht1, htm2, unit, ?_, ?_⟩
  · exact e0_inputs_lfd_gt p j k D hp5 hk depth hD hlarge hlinear t Y hcurve hY ht0 ht1 htm2 unit
  · exact inputs_lfd_bound h2 j k hk 0 (-1) t

/-- An established finite upper bound supplies a genuine least last-fall-degree. -/
theorem exists_lastFallDegree_of_bounds {σ K : Type*} [CommRing K]
    (F : Set (MvPolynomial σ K)) (D U : ℕ)
    (hlower : ¬ HasLFDBound F D) (hupper : HasLFDBound F U) :
    ∃ d : ℕ, IsLastFallDegree F d ∧ D < d ∧ d ≤ U := by
  classical
  have hex : ∃ n : ℕ, HasLFDBound F n := ⟨U, hupper⟩
  let d : ℕ := Nat.find hex
  have hd : IsLastFallDegree F d := by
    constructor
    · exact Nat.find_spec hex
    · intro e he hb
      exact (Nat.find_min hex he) hb
  have hlo : D < d := by
    by_contra hn
    have he : d ≤ D := by omega
    apply hlower
    intro f hf
    exact (hd.1 f hf).mono (max_le_max he le_rfl)
  have hhi : d ≤ U := Nat.find_min' hex hupper
  exact ⟨d, hd, hlo, hhi⟩

/-- At each admissible depth, actual E0 sources have a linear least-degree window. -/
theorem exists_prime_lfd_window (j k L : ℕ) (hk : max 24 (j+2) ≤ k) :
    ∃ (p : ℕ) (hp : p.Prime),
      letI : Fact p.Prime := ⟨hp⟩
      L < p ∧ 2*2^k < p ∧ 2^k ∣ p-1 ∧ p % 3 = 2 ∧
      (2*2^k)^(j+2)+5 < p ∧
      ∃ t Y : ZMod p, Y^2 = t^3-1 ∧ Y ≠ 0 ∧ t ≠ 0 ∧ t ≠ 1 ∧ t ≠ -2 ∧
        (1 : P ((j+2)*k) (ZMod p)) ∈
          Ideal.span (HigherSummandRaw.inputs j k (by omega) 0 (-1) t) ∧
        ∃ d : ℕ,
          IsLastFallDegree (HigherSummandRaw.inputs j k (by omega) 0 (-1) t) d ∧
          (k-10)/14 < d ∧ d ≤ (j+2)*k+1 := by
  have depth : j+2 ≤ k := (le_max_right _ _).trans hk
  have hk24 : 24 ≤ k := (le_max_left _ _).trans hk
  have hD : 1 ≤ (k-10)/14 := by omega
  have hlinear : 14*((k-10)/14)+10 ≤ k := by omega
  obtain ⟨p, hp, hrest⟩ := exists_prime_growth j k ((k-10)/14) L depth hD hlinear
  letI : Fact p.Prime := ⟨hp⟩
  rcases hrest with
    ⟨hL, hN, hdiv, hmod, hsize, t, Y, hcurve, hY, ht0, ht1, htm2, unit, lower, upper⟩
  refine ⟨p, hp, hL, hN, hdiv, hmod, hsize, t, Y, hcurve, hY, ht0, ht1, htm2, unit, ?_⟩
  exact exists_lastFallDegree_of_bounds _ ((k-10)/14) ((j+2)*k+1) lower upper

end ICFallDegrees.HigherSummandGrowth

#print axioms ICFallDegrees.HigherSummandGrowth.e0_discriminant
#print axioms ICFallDegrees.HigherSummandGrowth.e0_good_characteristic
#print axioms ICFallDegrees.HigherSummandGrowth.inputs_lfd_bound
#print axioms ICFallDegrees.HigherSummandGrowth.e0_inputs_lfd_gt
#print axioms ICFallDegrees.HigherSummandGrowth.exists_prime_growth
#print axioms ICFallDegrees.HigherSummandGrowth.exists_lastFallDegree_of_bounds
#print axioms ICFallDegrees.HigherSummandGrowth.exists_prime_lfd_window
