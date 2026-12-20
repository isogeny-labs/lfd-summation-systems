import ICFallDegrees.SelectorFibre
import Mathlib.Data.Nat.Bitwise

noncomputable section

/-!
# The degree of a chain monomial

The selector bound for two summands (`SelectorBound`) interpolates on a fibre of at most
two points, so its interpolant is a polynomial of ordinary degree below `2` and its chain
image `C d₀ + C d₁ * w 0` has total degree at most `1` (`SelectorBound.lin_totalDegree_le`).

For `m` summands the fibre of the generator over the first `m - 1` blocks has at most
`2 ^ (m - 1)` points, so the interpolant has ordinary degree below `2 ^ (m - 1)` and its
chain image is a combination of the chain monomials of the exponents `e < 2 ^ (m - 1)`.

This file proves the degree bound those monomials satisfy. Modulo the chain equations a
power `x ^ e` of a summand coordinate is the squarefree monomial in the chain variables of
that block picked out by the binary digits of `e`, so its total degree is the number of
digits of `e` below `k`. An exponent below `2 ^ d` has no digit at or above `d`, which
gives the bound `min k d`.

With `d = 1` this is the `≤ 1` used by the two-summand bound, and with `d = m - 1` it is
the `min (k, m - 1)` of the selector bound for every number of summands
(`thm:selectorm` of `paper/curve-lfd-bounds.tex`, written proof).
-/

namespace ICFallDegrees.ChainMonomialDegree

open MvPolynomial ChainQuotient

variable {K : Type*} [Field K]

/-- The chain monomial of the exponent `e` in block `i`: the product of the chain variables
of that block whose index is a binary digit of `e`. -/
def chainMonomial (m k : ℕ) (i : Fin m) (e : ℕ) : MvPolynomial (Fin (m*k)) K :=
  ∏ j : Fin k, if e.testBit (j : ℕ) then X (var m k i j) else 1

/-- A digit of an exponent below `2 ^ d` sits below `d`. -/
theorem testBit_eq_false_of_lt_two_pow {e d j : ℕ} (h : e < 2^d) (hj : d ≤ j) :
    e.testBit j = false := by
  have : e < 2^j := lt_of_lt_of_le h (Nat.pow_le_pow_right (by norm_num) hj)
  exact Nat.testBit_eq_false_of_lt this

/-- The number of binary digits of `e` below `k` is at most `min k d` when `e < 2 ^ d`. -/
theorem card_digits_le {e d k : ℕ} (h : e < 2^d) :
    ∑ j : Fin k, (if e.testBit (j : ℕ) then 1 else 0) ≤ min k d := by
  refine le_min ?_ ?_
  · calc ∑ j : Fin k, (if e.testBit (j : ℕ) then 1 else 0)
        ≤ ∑ _j : Fin k, 1 := Finset.sum_le_sum (fun j _ => by split_ifs <;> simp)
      _ = k := by simp
  · have zero_above : ∀ j : Fin k, d ≤ (j : ℕ) →
        (if e.testBit (j : ℕ) then 1 else 0) = 0 := by
      intro j hj
      rw [testBit_eq_false_of_lt_two_pow h hj]
      simp
    calc ∑ j : Fin k, (if e.testBit (j : ℕ) then 1 else 0)
        = ∑ j ∈ Finset.univ.filter (fun j : Fin k => (j : ℕ) < d),
            (if e.testBit (j : ℕ) then 1 else 0) := by
          refine (Finset.sum_filter_of_ne ?_).symm
          intro j _ hne
          by_contra hlt
          exact hne (zero_above j (not_lt.mp hlt))
      _ ≤ ∑ _j ∈ Finset.univ.filter (fun j : Fin k => (j : ℕ) < d), 1 :=
          Finset.sum_le_sum (fun j _ => by split_ifs <;> simp)
      _ = (Finset.univ.filter (fun j : Fin k => (j : ℕ) < d)).card := by simp
      _ ≤ d := by
          classical
          have inj : ∀ j ∈ Finset.univ.filter (fun j : Fin k => (j : ℕ) < d),
              (j : ℕ) ∈ Finset.range d := by
            intro j hj
            exact Finset.mem_range.mpr (Finset.mem_filter.mp hj).2
          calc (Finset.univ.filter (fun j : Fin k => (j : ℕ) < d)).card
              ≤ (Finset.range d).card :=
                Finset.card_le_card_of_injOn (fun j => (j : ℕ)) inj
                  (fun a _ b _ hab => Fin.ext hab)
            _ = d := Finset.card_range d

/-- **The chain monomial of an exponent below `2 ^ d` has total degree at most `min k d`.**
This is the degree input of the selector bound for every number of summands: with `d = 1`
it is the two-summand case already used in `SelectorBound`. -/
theorem chainMonomial_totalDegree_le (m k : ℕ) (i : Fin m) {e d : ℕ} (h : e < 2^d) :
    (chainMonomial m k i e : MvPolynomial (Fin (m*k)) K).totalDegree ≤ min k d := by
  refine (totalDegree_finset_prod _ _).trans ?_
  refine le_trans (Finset.sum_le_sum (fun j (_ : j ∈ Finset.univ) => ?_)) (card_digits_le h)
  by_cases hb : e.testBit (j : ℕ)
  · simp [hb]
  · simp [hb]

/-- The two-summand case: an interpolant of ordinary degree below two has chain degree at
most one, which is `SelectorBound.lin_totalDegree_le` in the shape used there. -/
theorem chainMonomial_totalDegree_le_one (m k : ℕ) (i : Fin m) {e : ℕ} (h : e < 2) :
    (chainMonomial m k i e : MvPolynomial (Fin (m*k)) K).totalDegree ≤ 1 := by
  have := chainMonomial_totalDegree_le (K := K) m k i (d := 1) (by simpa using h)
  exact this.trans (min_le_right _ _)

end ICFallDegrees.ChainMonomialDegree

/-
Like `FallCharacterization` and `GroebnerFall`, this module is deliberately not in the root
import or `Audit.lean`: adding it would change the digest pinned in
`experiments/ic-lean/verification.json` and move the manuscript's audited-declaration count.
The axiom print is kept here instead.
-/
#print axioms ICFallDegrees.ChainMonomialDegree.testBit_eq_false_of_lt_two_pow
#print axioms ICFallDegrees.ChainMonomialDegree.card_digits_le
#print axioms ICFallDegrees.ChainMonomialDegree.chainMonomial_totalDegree_le
#print axioms ICFallDegrees.ChainMonomialDegree.chainMonomial_totalDegree_le_one
