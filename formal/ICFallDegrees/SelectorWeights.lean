import ICFallDegrees.CarryAllM

/-!
# Digit weights under the addition of a power of two

The one-block lemma of the selector bound (`SelectorOneBlock`) tracks the binary digit
weight `CarryAllM.weight k x` (the number of digits of `x` below `k`) of the exponents of
its rows. Adding `2^j` to an exponent raises the weight by at most one, and does not raise
it when digit `j` is already set (a carry, or an overflow past `2^k`, only lowers it). This
is the "weights" paragraph of the proof of Lemma `lem:oneblock` in
`paper/curve-lfd-bounds.tex`.
-/

namespace ICFallDegrees.SelectorWeights

open CarryAllM

/-- The weight below `k+1` is the lowest digit plus the weight of the half below `k`. -/
theorem weight_succ (k x : ℕ) :
    weight (k+1) x = (if x.testBit 0 then 1 else 0) + weight k (x/2) := by
  unfold weight
  rw [Fin.sum_univ_succ]
  congr 1
  apply Finset.sum_congr rfl
  intro j _
  rw [Fin.val_succ, Nat.testBit_succ]

theorem weight_zero (x : ℕ) : weight 0 x = 0 := by simp [weight]

/-- Adding `2^j` raises the digit weight by at most one, and not at all when digit `j` is
set. -/
theorem weight_add_two_pow_le :
    ∀ (k j i : ℕ), j ≤ k →
      weight k (i + 2^j) ≤ weight k i + (if i.testBit j then 0 else 1) := by
  intro k
  induction k with
  | zero =>
      intro j i _
      rw [weight_zero, weight_zero]
      omega
  | succ k ih =>
      intro j i hj
      rw [weight_succ, weight_succ]
      cases j with
      | zero =>
          rw [pow_zero]
          rcases Nat.mod_two_eq_zero_or_one i with he | ho
          · have b0 : i.testBit 0 = false := by rw [Nat.testBit_zero]; simp [he]
            have b1 : (i+1).testBit 0 = true := by rw [Nat.testBit_zero]; simp; omega
            have half : (i+1)/2 = i/2 := by omega
            rw [b0, b1, half]
            simp only [Bool.false_eq_true, ↓reduceIte]
            omega
          · have b0 : i.testBit 0 = true := by rw [Nat.testBit_zero]; simp [ho]
            have b1 : (i+1).testBit 0 = false := by rw [Nat.testBit_zero]; simp; omega
            have half : (i+1)/2 = i/2 + 1 := by omega
            have h := ih 0 (i/2) (Nat.zero_le k)
            rw [pow_zero] at h
            rw [b0, b1, half]
            split_ifs at h <;> simp <;> omega
      | succ j =>
          have hj' : j ≤ k := by omega
          have b0 : (i + 2^(j+1)).testBit 0 = i.testBit 0 := by
            rw [Nat.testBit_zero, Nat.testBit_zero, pow_succ]
            congr 2
            omega
          have half : (i + 2^(j+1))/2 = i/2 + 2^j := by rw [pow_succ]; omega
          have bj : i.testBit (j+1) = (i/2).testBit j := Nat.testBit_succ i j
          rw [b0, half, bj]
          have h := ih j (i/2) hj'
          omega

/-- An exponent at most `2^d` has weight at most `d` (for `d ≥ 1`). -/
theorem weight_le_of_le_two_pow {d k e : ℕ} (hd : 1 ≤ d) (hdk : d ≤ k) (he : e ≤ 2^d) :
    weight k e ≤ d := by
  rcases Nat.lt_or_ge e (2^d) with hlt | hge
  · rw [weight_eq_low hlt hdk]
    calc ∑ j ∈ Finset.range d, (if e.testBit j then 1 else 0)
        ≤ ∑ _j ∈ Finset.range d, 1 := Finset.sum_le_sum (fun j _ => by split_ifs <;> omega)
      _ = d := by simp
  · have heq : e = 2^d := le_antisymm he hge
    subst heq
    unfold weight
    have each : ∀ j : Fin k, (if (2^d).testBit (j : ℕ) then 1 else 0) =
        if (j : ℕ) = d then 1 else 0 := by
      intro j
      by_cases h : (j : ℕ) = d
      · rw [h, Nat.testBit_two_pow_self]; simp
      · rw [Nat.testBit_two_pow_of_ne (Ne.symm h)]; simp [h]
    rw [Finset.sum_congr rfl (fun j _ => each j)]
    by_cases hdk' : d < k
    · rw [Finset.sum_eq_single ⟨d, hdk'⟩]
      · simp; exact hd
      · intro j _ hne
        rw [if_neg]
        intro h
        exact hne (Fin.ext h)
      · intro h
        exact absurd (Finset.mem_univ _) h
    · rw [Finset.sum_eq_zero]
      · exact Nat.zero_le _
      · intro j _
        rw [if_neg]
        have := j.isLt
        omega

/-- Below `2^d`, adding `2^j` keeps the weight at most `d` except for the exponent
`2^d - 1` at a digit `j ≥ d`. -/
theorem weight_add_two_pow_le_of_lt {d k i j : ℕ} (hd : 1 ≤ d) (hdk : d ≤ k) (hi : i < 2^d)
    (hj : j ≤ k) (hex : ¬ (i = 2^d - 1 ∧ d ≤ j)) : weight k (i + 2^j) ≤ d := by
  have h := weight_add_two_pow_le k j i hj
  by_cases hne : i = 2^d - 1
  · have hjd : j < d := by
      by_contra hge
      exact hex ⟨hne, not_lt.mp hge⟩
    have bit : i.testBit j = true := by
      rw [hne, Nat.testBit_two_pow_sub_one]
      simp [hjd]
    rw [bit, hne, weight_two_pow_sub_one hdk] at h
    rw [hne]
    simpa using h
  · have hle := weight_le_pred hi hne hdk
    split_ifs at h <;> omega

end ICFallDegrees.SelectorWeights

/-
Like `ChainMonomialDegree`, this module is deliberately not in the root import or
`Audit.lean`: adding it would change the digest pinned in
`experiments/ic-lean/verification.json`. The `#print axioms` lines are kept here instead.
-/
#print axioms ICFallDegrees.SelectorWeights.weight_add_two_pow_le
#print axioms ICFallDegrees.SelectorWeights.weight_le_of_le_two_pow
#print axioms ICFallDegrees.SelectorWeights.weight_add_two_pow_le_of_lt
