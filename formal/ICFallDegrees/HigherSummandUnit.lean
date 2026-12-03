import N22FiniteFieldTarget
import N24PrimeProgression
import ICFallDegrees.HigherSummandRaw
import ICFallDegrees.GrowthSliceGridUnit

/-!
# Full root-grid targets and the actual normalized higher-summand unit ideal

The finite prefix set is the complete roots-of-unity grid. Its target
nonvanishing is N22's theorem for the actual N12 recursion, and N23's exact
evaluation identity binds it to the normalized multivariate source. The unit
ideal follows from N15. N24 supplies primes beyond every requested bound.
-/

noncomputable section

namespace ICFallDegrees.HigherSummandUnit

open MvPolynomial FiniteQuotient ChainQuotient ChainClosureBridge
open HigherSummandRecursion HigherSummandFiniteTarget HigherSummandPrimeSupply
open HigherSummandRaw

section Grid

variable {K : Type*} [Field K]

/-- Every prefix of the required arity whose coordinates are roots of one. -/
def rootGrid (j k : ℕ) : Finset (Fin (j+2) → K) := by
  classical
  exact Fintype.piFinset fun _ => Polynomial.nthRootsFinset (2^k) (1 : K)

theorem mem_rootGrid (j k : ℕ) (u : Fin (j+2) → K) :
    u ∈ rootGrid j k ↔ ∀ i, u i ^ (2^k) = 1 := by
  classical
  have hpos : 0 < (2 : ℕ)^k := by positivity
  simp only [rootGrid, Fintype.mem_piFinset,
    Polynomial.mem_nthRootsFinset hpos (1 : K)]

/-- The cardinality is inherited from the existing primitive-root theorem. -/
theorem card_rootGrid (j k : ℕ) {ζ : K} (hroot : IsPrimitiveRoot ζ (2^k)) :
    (rootGrid (K := K) j k).card = (2^k)^(j+2) := by
  classical
  rw [rootGrid, Fintype.card_piFinset_const, hroot.card_nthRootsFinset]

end Grid

/-- N22 on the complete root grid, with the exact written strict +5 bound. -/
theorem exists_root_grid_target (p j k : ℕ) [Fact p.Prime]
    (divides : 2^k ∣ p-1) (hmod : p % 3 = 2)
    (hsize : (2*2^k)^(j+2) + 5 < p) :
    ∃ t y : ZMod p, y^2 = t^3 - 1 ∧ y ≠ 0 ∧ t ≠ 0 ∧ t ≠ 1 ∧ t ≠ -2 ∧
      ∀ u : Fin (j+2) → ZMod p, (∀ i, u i ^ (2^k) = 1) →
        (summationPolynomial 0 (-1) (sequenceOfFin u) j).eval t ≠ 0 := by
  obtain ⟨ζ, hroot⟩ := UnitInstance.exists_primitiveRoot_zmod p (2^k) divides
  have hcard := card_rootGrid j k hroot
  have hpow : 2*((2^k)^(j+2) * 2^(j+1)) = (2*2^k)^(j+2) := by
    have hp : 2^(j+2) = 2^(j+1)*2 := pow_succ 2 (j+1)
    rw [mul_pow, hp]
    ring
  have hbound : 5 + 2*((rootGrid (K := ZMod p) j k).card * 2^(j+1)) < p := by
    rw [hcard, hpow, Nat.add_comm]
    exact hsize
  obtain ⟨t, y, hcurve, hy, ht0, ht1, htm2, hvals⟩ :=
    exists_summation_target p j hmod (rootGrid j k) hbound
  refine ⟨t, y, hcurve, hy, ht0, ht1, htm2, ?_⟩
  intro u hu
  exact hvals u ((mem_rootGrid j k u).mpr hu)

/-- Exact raw evaluation discharges N15's source-grid premise. -/
theorem unit_of_summation_grid_nonzero (p j k : ℕ) [Fact p.Prime]
    (hk : 0 < k) (divides : 2^k ∣ p-1) (a b t : ZMod p)
    (nonzero : ∀ u : Fin (j+2) → ZMod p, (∀ i, u i ^ (2^k) = 1) →
      (summationPolynomial a b (sequenceOfFin u) j).eval t ≠ 0) :
    (1 : P ((j+2)*k) (ZMod p)) ∈ Ideal.span (inputs j k hk a b t) := by
  apply GrowthSliceGridUnit.unit_of_raw_grid_nonzero p (j+2) k hk divides (raw j a b t)
  intro u hu
  rw [eval_raw]
  exact nonzero u hu

/-- The actual normalized source is a unit ideal at the selected E0 target. -/
theorem exists_root_grid_unit (p j k : ℕ) [Fact p.Prime]
    (hk : 0 < k) (divides : 2^k ∣ p-1) (hmod : p % 3 = 2)
    (hsize : (2*2^k)^(j+2) + 5 < p) :
    ∃ t y : ZMod p, y^2 = t^3 - 1 ∧ y ≠ 0 ∧ t ≠ 0 ∧ t ≠ 1 ∧ t ≠ -2 ∧
      (∀ u : Fin (j+2) → ZMod p, (∀ i, u i ^ (2^k) = 1) →
        (summationPolynomial 0 (-1) (sequenceOfFin u) j).eval t ≠ 0) ∧
      (1 : P ((j+2)*k) (ZMod p)) ∈ Ideal.span (inputs j k hk 0 (-1) t) := by
  obtain ⟨t, y, hcurve, hy, ht0, ht1, htm2, hvals⟩ :=
    exists_root_grid_target p j k divides hmod hsize
  exact ⟨t, y, hcurve, hy, ht0, ht1, htm2, hvals,
    unit_of_summation_grid_nonzero p j k hk divides 0 (-1) t hvals⟩

/-- Arbitrarily large admissible primes carry a target for the exact source unit ideal. -/
theorem exists_prime_root_grid_unit (j k L : ℕ) (hk : 0 < k) :
    ∃ (p : ℕ) (hp : p.Prime),
      letI : Fact p.Prime := ⟨hp⟩
      L < p ∧ 2*2^k < p ∧ 2^k ∣ p-1 ∧ p % 3 = 2 ∧
      (2*2^k)^(j+2) + 5 < p ∧
      ∃ t y : ZMod p, y^2 = t^3 - 1 ∧ y ≠ 0 ∧ t ≠ 0 ∧ t ≠ 1 ∧ t ≠ -2 ∧
        (∀ u : Fin (j+2) → ZMod p, (∀ i, u i ^ (2^k) = 1) →
          (summationPolynomial 0 (-1) (sequenceOfFin u) j).eval t ≠ 0) ∧
        (1 : P ((j+2)*k) (ZMod p)) ∈ Ideal.span (inputs j k hk 0 (-1) t) := by
  let B := max L (max (2*2^k) ((2*2^k)^(j+2)+5))
  obtain ⟨p, hpB, hp, hdiv, hmod⟩ :=
    exists_prime_gt_two_pow_dvd_sub_one_mod_three k B
  letI : Fact p.Prime := ⟨hp⟩
  have hL : L < p := (le_max_left L _).trans_lt hpB
  have hN : 2*2^k < p :=
    ((le_max_left _ _).trans (le_max_right L _)).trans_lt hpB
  have hsize : (2*2^k)^(j+2)+5 < p :=
    ((le_max_right _ _).trans (le_max_right L _)).trans_lt hpB
  exact ⟨p, hp, hL, hN, hdiv, hmod, hsize,
    exists_root_grid_unit p j k hk hdiv hmod hsize⟩

end ICFallDegrees.HigherSummandUnit

#print axioms ICFallDegrees.HigherSummandUnit.mem_rootGrid
#print axioms ICFallDegrees.HigherSummandUnit.card_rootGrid
#print axioms ICFallDegrees.HigherSummandUnit.exists_root_grid_target
#print axioms ICFallDegrees.HigherSummandUnit.unit_of_summation_grid_nonzero
#print axioms ICFallDegrees.HigherSummandUnit.exists_root_grid_unit
#print axioms ICFallDegrees.HigherSummandUnit.exists_prime_root_grid_unit
