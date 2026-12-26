import ICFallDegrees.GrowthEllipticSpread
import ICFallDegrees.GrowthReduction

/-!
Candidate proof, not locally elaborated (Lean unavailable).
Uniform counting improvement and prime-field witness consequences.
-/
noncomputable section
namespace ICFallDegrees.GrowthCountingRefinement
open GrowthCounting
theorem Csum_chernoff_23 : ∀ (n w : ℕ), Csum n w * 23 ^ n ≤ 24 ^ n * 23 ^ w := by
  intro n
  induction n with
  | zero =>
    intro w
    rw [Csum_zero_left]
    simpa using Nat.one_le_pow w 23 (by norm_num)
  | succ n ih =>
    intro w
    cases w with
    | zero =>
      rw [Csum_zero_right]
      simpa using Nat.pow_le_pow_left (by norm_num : 23 ≤ 24) (n + 1)
    | succ w =>
      rw [Csum_succ_succ]
      have h1 := ih (w + 1)
      have h2 := ih w
      calc (Csum n (w + 1) + Csum n w) * 23 ^ (n + 1)
          = 23 * (Csum n (w + 1) * 23 ^ n) + 23 * (Csum n w * 23 ^ n) := by ring
        _ ≤ 23 * (24 ^ n * 23 ^ (w + 1)) + 23 * (24 ^ n * 23 ^ w) := by gcongr
        _ = 24 ^ (n + 1) * 23 ^ (w + 1) := by ring

theorem numeric_base_23 : ∀ w : ℕ,
    15552 * 24 ^ (4 * (12 * w + 19)) * 23 ^ (2 * w) ≤ 2 ^ (12 * w + 19) * 23 ^ (4 * (12 * w + 19)) := by
  intro w
  induction w with
  | zero => norm_num
  | succ w ih =>
    have hA : (24 : ℕ) ^ (4 * (12 * (w + 1) + 19)) = 24 ^ (4 * (12 * w + 19)) * 24 ^ 48 := by
      rw [← pow_add]; congr 1
    have hB : (23 : ℕ) ^ (2 * (w + 1)) = 23 ^ (2 * w) * 23 ^ 2 := by
      rw [← pow_add]; congr 1
    have hC : (2 : ℕ) ^ (12 * (w + 1) + 19) = 2 ^ (12 * w + 19) * 2 ^ 12 := by
      rw [← pow_add]; congr 1
    have hD : (23 : ℕ) ^ (4 * (12 * (w + 1) + 19)) = 23 ^ (4 * (12 * w + 19)) * 23 ^ 48 := by
      rw [← pow_add]; congr 1
    have step : (24 : ℕ) ^ 48 * 23 ^ 2 ≤ 2 ^ 12 * 23 ^ 48 := by norm_num
    rw [hA, hB, hC, hD]
    exact mul_step _ _ _ _ _ _ _ _ _ ih step

theorem numeric_all_23 (w j : ℕ) :
    15552 * 24 ^ (4 * (12 * w + 19 + j)) * 23 ^ (2 * w) ≤
      2 ^ (12 * w + 19 + j) * 23 ^ (4 * (12 * w + 19 + j)) := by
  induction j with
  | zero => simpa using numeric_base_23 w
  | succ j ih =>
    have hA : (24 : ℕ) ^ (4 * (12 * w + 19 + (j + 1))) = 24 ^ (4 * (12 * w + 19 + j)) * 24 ^ 4 := by
      rw [← pow_add]; congr 1
    have hC : (2 : ℕ) ^ (12 * w + 19 + (j + 1)) = 2 ^ (12 * w + 19 + j) * 2 ^ 1 := by
      rw [← pow_add]; congr 1
    have hD : (23 : ℕ) ^ (4 * (12 * w + 19 + (j + 1))) = 23 ^ (4 * (12 * w + 19 + j)) * 23 ^ 4 := by
      rw [← pow_add]; congr 1
    have step : (24 : ℕ) ^ 4 * 1 ≤ 2 ^ 1 * 23 ^ 4 := by norm_num
    have := mul_step _ _ _ _ _ _ _ _ _ ih step
    rw [hA, hC, hD]
    simpa using this

/-- **Lemma 4.1, linear bound**: the inequality `2^(ℓ-1) < 7776·C(2ℓ, ≤w)^2` fails for every
`ℓ > 12w + 18`. -/
theorem lambdaBound_12 (w : ℕ) : LambdaBound w (12 * w + 18) := by
  intro ℓ hℓ
  obtain ⟨j, rfl⟩ : ∃ j, ℓ = 12 * w + 19 + j := ⟨ℓ - (12 * w + 19), by omega⟩
  set ℓ := 12 * w + 19 + j with hdef
  have ch := Csum_chernoff_23 (2 * ℓ) w
  have sq : (Csum (2 * ℓ) w * 23 ^ (2 * ℓ)) ^ 2 ≤ (24 ^ (2 * ℓ) * 23 ^ w) ^ 2 :=
    Nat.pow_le_pow_left ch 2
  have num := numeric_all_23 w j
  rw [← hdef] at num
  have pos : 0 < 23 ^ (4 * ℓ) := by positivity
  have hsplit : 2 ^ ℓ = 2 * 2 ^ (ℓ - 1) := by
    rw [← pow_succ']
    congr 1
    omega
  have key : 2 * (7776 * Csum (2 * ℓ) w ^ 2) * 23 ^ (4 * ℓ) ≤ 2 * 2 ^ (ℓ - 1) * 23 ^ (4 * ℓ) := by
    calc 2 * (7776 * Csum (2 * ℓ) w ^ 2) * 23 ^ (4 * ℓ)
        = 15552 * (Csum (2 * ℓ) w * 23 ^ (2 * ℓ)) ^ 2 := by
          rw [show 4 * ℓ = 2 * ℓ + 2 * ℓ by ring, pow_add]; ring
      _ ≤ 15552 * (24 ^ (2 * ℓ) * 23 ^ w) ^ 2 := Nat.mul_le_mul_left _ sq
      _ = 15552 * 24 ^ (4 * ℓ) * 23 ^ (2 * w) := by
          rw [show 4 * ℓ = 2 * ℓ + 2 * ℓ by ring, show 2 * w = w + w by ring, pow_add, pow_add]
          ring
      _ ≤ 2 ^ ℓ * 23 ^ (4 * ℓ) := num
      _ = 2 * 2 ^ (ℓ - 1) * 23 ^ (4 * ℓ) := by rw [hsplit]
  have := Nat.le_of_mul_le_mul_right key pos
  omega


open GrowthReduction GrowthSecant HigherSummandFunctionField
open GrowthNonTorsionInfinitySecant ChainClosureBridge ChainQuotient
open MvPolynomial FiniteQuotient
open PrimeM2General (inputs)

theorem actual_fei_13 (p : ℕ) [Fact p.Prime] (hp : 2 < p)
    (a b t Y : ZMod p) (hΔ : (shortCurve a b).Δ ≠ 0)
    (hR : Y^2 = cubic a b t) (hY : Y ≠ 0) (ht : t ≠ 0)
    (k D : ℕ) (hD : 1 ≤ D) (hlarge : 2*2^k+1 ≤ p) (hk : 13*D+6 ≤ k) :
    FEI (sourceKernel a b t Y) k (D-1) :=
  GrowthEllipticSpread.actual_fei p hp a b t Y hΔ hR hY ht k (D-1)
    (12*(D-1)+18) hlarge (lambdaBound_12 _) (by omega) (by omega)

private theorem two_ne_prime (p : ℕ) [Fact p.Prime] (hp : 2 < p) :
    (2 : ZMod p) ≠ 0 := by
  intro hz
  exact (Nat.not_dvd_of_pos_of_lt (by decide) hp)
    ((ZMod.natCast_zmod_eq_zero_iff_dvd 2 p).mp hz)

/-- Pointwise exclusion, independent of the unit-ideal premise. -/
theorem actual_not_one_13 (p : ℕ) [Fact p.Prime] (hp : 2 < p)
    (a b t Y : ZMod p) (hΔ : (shortCurve a b).Δ ≠ 0)
    (hR : Y^2 = cubic a b t) (hY : Y ≠ 0) (ht : t ≠ 0)
    (k D : ℕ) (depth : 2 ≤ k) (hD : 1 ≤ D)
    (hlarge : 2*2^k+1 ≤ p) (hk : 13*D+6 ≤ k) :
    ¬ InClosure (Set.range (inputs k depth a b t)) D (1 : P (2*k) (ZMod p)) :=
  GrowthReduction.not_one_of_fei (two_ne_prime p hp) k depth a b t
    (sourceKernel a b t Y) (X_not_mem_sourceKernel a b t Y ht)
    (S3poly_mem_sourceKernel a b t Y hR) D
    (actual_fei_13 p hp a b t Y hΔ hR hY ht k D hD hlarge hk)

/-- A low-degree ideal witness outside the lifted kernel rules out a degree bound,
    including on proper ideals. The projection witness construction is separate. -/
theorem actual_lfd_gt_of_witness_13 (p : ℕ) [Fact p.Prime] (hp : 2 < p)
    (a b t Y : ZMod p) (hΔ : (shortCurve a b).Δ ≠ 0)
    (hR : Y^2 = cubic a b t) (hY : Y ≠ 0) (ht : t ≠ 0)
    (k D : ℕ) (depth : 2 ≤ k) (hD : 1 ≤ D)
    (hlarge : 2*2^k+1 ≤ p) (hk : 13*D+6 ≤ k)
    (f : P (2*k) (ZMod p))
    (hmem : f ∈ Ideal.span (Set.range (inputs k depth a b t)))
    (hdeg : f.totalDegree ≤ D)
    (hout : expand (ZMod p) 2 k
      (normalForm (chainInputs (ZMod p) 2 k) (chainInputs_nonzero 2 k) f)
      ∉ sourceKernel a b t Y) :
    ¬ HasLFDBound (Set.range (inputs k depth a b t)) D := by
  intro h
  have hf : InClosure (Set.range (inputs k depth a b t)) D f :=
    (h f hmem).mono (max_le le_rfl hdeg)
  have hspace := GrowthReduction.closure_normalForm_mem_idealSpace
    (two_ne_prime p hp) k depth a b t (sourceKernel a b t Y)
    (X_not_mem_sourceKernel a b t Y ht) (S3poly_mem_sourceKernel a b t Y hR)
    D (actual_fei_13 p hp a b t Y hΔ hR hY ht k D hD hlarge hk) hf
  exact hout ((GrowthReduction.mem_idealSpace.mp hspace).2.2)

end ICFallDegrees.GrowthCountingRefinement

#print axioms ICFallDegrees.GrowthCountingRefinement.lambdaBound_12
#print axioms ICFallDegrees.GrowthCountingRefinement.actual_fei_13
#print axioms ICFallDegrees.GrowthCountingRefinement.actual_not_one_13
#print axioms ICFallDegrees.GrowthCountingRefinement.actual_lfd_gt_of_witness_13
