import ICFallDegrees.SelectorCoset
import ICFallDegrees.ChainMonomialDegree

/-!
# Chain degree of the normalized summation polynomial (`lem:degree`)

The paper's Lemma on the chain degree states that the normalized generator
`NF(S_{m+1}(x_1, …, x_m, t))` of the direct presentation has chain degree at most
`m · min(k, m-1)`, hence at most `mk`. Its input is the exponent bound `2^(m-1)` of the
fibre lemma, which `Summation.degreeOf_S_le` now supplies, so the lemma becomes a
kernel-checked statement about the summation polynomial itself.

The digit count is already in `ChainMonomialDegree.card_digits_le`: an exponent below `2^d`
has at most `min(k, d)` binary digits below `k`, and that count is `CarryAllM.weight k` by
definition. What the written proof treats in a parenthesis, the boundary value `e_i = 2^(m-1)`,
is `weight_two_pow_le_one` here: a power of two has at most one digit.

The statement is given for the generator (`gen_chainDegree_le`) and for the scaled generator
of a coset base (`coset_chainDegree_le`).
-/

noncomputable section

open MvPolynomial

namespace ICFallDegrees.ChainDegree

variable {K : Type*} [Field K]

/-- An exponent below `2^d` has at most `min(k, d)` binary digits below `k`. -/
theorem weight_le_min {k d x : ℕ} (h : x < 2 ^ d) : CarryAllM.weight k x ≤ min k d :=
  ChainMonomialDegree.card_digits_le h

/-- A power of two has at most one binary digit. -/
theorem weight_two_pow_le_one (k d : ℕ) : CarryAllM.weight k (2 ^ d) ≤ 1 := by
  rw [CarryAllM.weight_eq_range]
  have step : ∀ j ∈ Finset.range k,
      (if (2 ^ d).testBit j then 1 else 0) = if d = j then 1 else 0 := by
    intro j _
    by_cases hj : d = j <;> simp [Nat.testBit_two_pow, hj]
  rw [Finset.sum_congr rfl step, Finset.sum_ite_eq]
  split <;> simp

/-- An exponent at most `2^d`, with `d ≥ 1`, has at most `min(k, d)` binary digits below `k`:
the written proof's parenthesis about the value `2^d` itself. -/
theorem weight_le_min_of_le {k d x : ℕ} (hd : 1 ≤ d) (h : x ≤ 2 ^ d) :
    CarryAllM.weight k x ≤ min k d := by
  rcases lt_or_eq_of_le h with hlt | rfl
  · exact weight_le_min hlt
  · rcases Nat.eq_zero_or_pos k with rfl | hk
    · simp [CarryAllM.weight]
    · exact (weight_two_pow_le_one k d).trans (le_min hk hd)

/-- The chain degree of a lift whose exponents are at most `2^d`. -/
theorem lift_totalDegree_le_min (m k d : ℕ) (hd : 1 ≤ d) (S : MvPolynomial (Fin m) K)
    (hS : ∀ s ∈ S.support, ∀ i, s i ≤ 2 ^ d) :
    (CarryAllM.lift m k S).totalDegree ≤ m * min k d :=
  CarryAllM.lift_totalDegree_le m k (min k d) S fun s hs i => weight_le_min_of_le hd (hS s hs i)

variable (a b t : K)

/-- **`lem:degree`**: with `m = n+2` summands the normalized generator
`NF(S_{m+1}(x_1, …, x_m, t))` has chain degree at most `m · min(k, m-1)`. -/
theorem gen_chainDegree_le (n k : ℕ) :
    (CarryAllM.lift (n+2) k (Summation.gen a b t n)).totalDegree ≤ (n+2) * min k (n+1) :=
  lift_totalDegree_le_min (n+2) k (n+1) (Nat.succ_pos n) _ fun s hs i =>
    Summation.gen_exponent_le a b t n s hs i

/-- The same bound at most `mk`, the form used in the unconditional dimension bound. -/
theorem gen_chainDegree_le_mul (n k : ℕ) :
    (CarryAllM.lift (n+2) k (Summation.gen a b t n)).totalDegree ≤ (n+2) * k :=
  (gen_chainDegree_le a b t n k).trans (Nat.mul_le_mul_left _ (min_le_left _ _))

/-- `lem:degree` for a coset base: scaling the generator cannot raise the chain degree. -/
theorem coset_chainDegree_le (n k : ℕ) (c : Fin (n+2) → K) :
    (CarryAllM.lift (n+2) k (Coset.scale c (Summation.gen a b t n))).totalDegree
      ≤ (n+2) * min k (n+1) :=
  lift_totalDegree_le_min (n+2) k (n+1) (Nat.succ_pos n) _ fun s hs i =>
    Summation.gen_exponent_le a b t n s (Coset.support_scale_subset c _ hs) i

end ICFallDegrees.ChainDegree

end

/-! Audit: the chain-degree lemma rests on no axiom beyond the three of classical logic.
The `#print axioms` lines are kept here instead. -/
#print axioms ICFallDegrees.ChainDegree.weight_two_pow_le_one
#print axioms ICFallDegrees.ChainDegree.weight_le_min_of_le
#print axioms ICFallDegrees.ChainDegree.gen_chainDegree_le
#print axioms ICFallDegrees.ChainDegree.gen_chainDegree_le_mul
#print axioms ICFallDegrees.ChainDegree.coset_chainDegree_le
