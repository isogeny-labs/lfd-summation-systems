import Mathlib.NumberTheory.LSeries.PrimesInAP
import Mathlib.Data.Nat.ModEq

/-!
# Prime supply for the higher-summand target construction

The existing Dirichlet theorem is instantiated at the unit residue
`1 + (2^k)^2` modulo `3 * 2^k`. The resulting primes satisfy both required
congruences and exceed any prescribed natural bound. No search or curve
construction is part of this endpoint.
-/

namespace HigherSummandPrimeSupply

/-- The chosen residue is two modulo three, at every natural depth. -/
theorem progression_residue_mod_three (k : ℕ) :
    (1 + (2^k)^2) % 3 = 2 := by
  have hsquare : (2^k)^2 = (4 : ℕ)^k := by
    rw [← pow_mul, Nat.mul_comm k 2, pow_mul]
    norm_num
  rw [hsquare]
  norm_num [Nat.add_mod, Nat.pow_mod]

/-- The progression residue is a unit modulo the full modulus. -/
theorem progression_residue_isUnit (k : ℕ) :
    IsUnit ((1 + (2^k)^2 : ℕ) : ZMod (3 * 2^k)) := by
  have hthree : (1 + (2^k)^2).Coprime 3 := by
    apply Nat.coprime_iff_gcd_eq_one.mpr
    calc
      Nat.gcd (1 + (2^k)^2) 3 = Nat.gcd 3 (1 + (2^k)^2) := Nat.gcd_comm _ _
      _ = Nat.gcd ((1 + (2^k)^2) % 3) 3 := Nat.gcd_rec _ _
      _ = 1 := by rw [progression_residue_mod_three]; decide
  have htwo : (1 + (2^k)^2).Coprime (2^k) := by
    simp [pow_two]
  exact (ZMod.isUnit_iff_coprime _ _).mpr (hthree.mul_right htwo)

/-- Arbitrarily large primes in the simultaneous subgroup and cube-root class. -/
theorem exists_prime_gt_two_pow_dvd_sub_one_mod_three (k L : ℕ) :
    ∃ p > L, p.Prime ∧ 2^k ∣ p - 1 ∧ p % 3 = 2 := by
  letI : NeZero (3 * 2^k) := ⟨by positivity⟩
  obtain ⟨p, hpL, hp, hcast⟩ :=
    Nat.forall_exists_prime_gt_and_eq_mod (progression_residue_isUnit k) L
  have hfull : p ≡ 1 + (2^k)^2 [MOD 3 * 2^k] :=
    (ZMod.natCast_eq_natCast_iff _ _ _).mp hcast
  have htwo : p ≡ 1 [MOD 2^k] := by
    calc
      p ≡ 1 + (2^k)^2 [MOD 2^k] := hfull.of_dvd (dvd_mul_left _ _)
      _ ≡ 1 [MOD 2^k] := by simp [Nat.ModEq, pow_two, Nat.add_mod, Nat.mul_mod]
  have hthree : p ≡ 1 + (2^k)^2 [MOD 3] :=
    hfull.of_dvd (dvd_mul_right _ _)
  have hpmod : p % 3 = 2 := by
    calc
      p % 3 = (1 + (2^k)^2) % 3 := hthree
      _ = 2 := progression_residue_mod_three k
  exact ⟨p, hpL, hp, (Nat.modEq_iff_dvd' hp.one_lt.le).mp htwo.symm, hpmod⟩

end HigherSummandPrimeSupply

#print axioms HigherSummandPrimeSupply.progression_residue_mod_three
#print axioms HigherSummandPrimeSupply.progression_residue_isUnit
#print axioms HigherSummandPrimeSupply.exists_prime_gt_two_pow_dvd_sub_one_mod_three
