import N20SummationNonvanishing
import N16SummationSymmetry
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.GroupTheory.OrderOfElement

/-!
# Finite-field targets avoiding the actual summation family

The known forbidden root at one is removed before the ordinate product is
formed. This gives the strict `5 + 2*card*degree` bound. The final theorem
instantiates the nonzero polynomials and their bounds from N20 and N12.
-/

open Polynomial
open scoped BigOperators

namespace HigherSummandFiniteTarget

section FiniteField

variable {K : Type*} [Field K] [Fintype K]

/-- The finite-group coprime-power theorem supplies cube roots, including zero. -/
theorem cube_surjective_of_coprime_card
    (hcop : (Fintype.card K - 1).Coprime 3) :
    Function.Surjective (fun x : K => x^3) := by
  intro x
  by_cases hx : x = 0
  · exact ⟨0, by simp [hx]⟩
  have hu : (Nat.card Kˣ).Coprime 3 := by
    simpa only [Nat.card_units, Nat.card_eq_fintype_card] using hcop
  obtain ⟨u, heq⟩ := (Nat.Coprime.pow_left_bijective hu).surjective (Units.mk0 x hx)
  exact ⟨(u : K), by simpa using congrArg (fun v : Kˣ => (v : K)) heq⟩

/-- Removing the known root one saves a degree in the ordinate exclusion polynomial. -/
theorem exists_curve_point_avoiding_polynomial (A : K[X])
    (hA : A ≠ 0) (hA1 : A.eval 1 = 0)
    (hcube : Function.Surjective (fun x : K => x^3))
    (hsize : 2*A.natDegree - 1 < Fintype.card K) :
    ∃ t y : K, y^2 = t^3 - 1 ∧ y ≠ 0 ∧ A.eval t ≠ 0 := by
  classical
  let Z := A.roots.toFinset.erase 1
  have hone : (1 : K) ∈ A.roots.toFinset := by
    simpa only [Multiset.mem_toFinset, mem_roots hA, IsRoot] using hA1
  have hzcard : Z.card + 1 ≤ A.natDegree := by
    calc
      Z.card + 1 = A.roots.toFinset.card := Finset.card_erase_add_one hone
      _ ≤ A.roots.card := Multiset.toFinset_card_le _
      _ ≤ A.natDegree := card_roots' A
  let B : K[X] := X * ∏ s ∈ Z, (X^2 + C (1-s^3))
  have hB : B ≠ 0 := by
    apply mul_ne_zero X_ne_zero
    exact Finset.prod_ne_zero_iff.mpr fun s _ =>
      (monic_X_pow_add_C (1-s^3) (by decide : 2 ≠ 0)).ne_zero
  have hproddeg : (∏ s ∈ Z, (X^2 + C (1-s^3))).natDegree ≤ 2*Z.card := by
    calc
      _ ≤ ∑ s ∈ Z, (X^2 + C (1-s^3)).natDegree := natDegree_prod_le _ _
      _ = 2*Z.card := by
        simp only [natDegree_X_pow_add_C, Finset.sum_const, nsmul_eq_mul, Nat.cast_id,
          Nat.mul_comm]
  have hBdeg : B.natDegree ≤ 2*A.natDegree - 1 := by
    have hmul : B.natDegree ≤ 1 + (∏ s ∈ Z, (X^2 + C (1-s^3))).natDegree := by
      simpa only [B, natDegree_X] using
        (natDegree_mul_le (p := (X : K[X])) (q := ∏ s ∈ Z, (X^2 + C (1-s^3))))
    omega
  obtain ⟨y, hy⟩ := exists_eval_ne_zero_of_natDegree_lt_card B hB
    (by simpa only [Cardinal.mk_fintype, Nat.cast_lt] using lt_of_le_of_lt hBdeg hsize)
  have hy0 : y ≠ 0 := by
    intro hz
    apply hy
    simp only [B, eval_mul, eval_X, hz, zero_mul]
  obtain ⟨t, ht⟩ := hcube (y^2 + 1)
  have ht1 : t ≠ 1 := by
    intro hz
    subst t
    apply pow_ne_zero 2 hy0
    linear_combination -ht
  have hAt : A.eval t ≠ 0 := by
    intro hz
    have htZ : t ∈ Z := by
      apply Finset.mem_erase.mpr
      refine ⟨ht1, ?_⟩
      rw [Multiset.mem_toFinset]
      exact (mem_roots hA).mpr hz
    have hfactor : (X^2 + C (1-t^3) : K[X]).eval y = 0 := by
      simp only [eval_add, eval_pow, eval_X, eval_C]
      linear_combination -ht
    have hprod : ∏ s ∈ Z, (X^2 + C (1-s^3) : K[X]).eval y = 0 :=
      Finset.prod_eq_zero htZ hfactor
    apply hy
    simp only [B, eval_mul, eval_prod, hprod, mul_zero]
  exact ⟨t, y, by linear_combination -ht, hy0, hAt⟩

/-- A finite family is avoided together with the three exceptional abscissas. -/
theorem exists_curve_point_avoiding_family {ι : Type*} (s : Finset ι)
    (P : ι → K[X]) (D : ℕ)
    (hne : ∀ i ∈ s, P i ≠ 0) (hdeg : ∀ i ∈ s, (P i).natDegree ≤ D)
    (hcube : Function.Surjective (fun x : K => x^3))
    (hsize : 5 + 2*(s.card*D) < Fintype.card K) :
    ∃ t y : K, y^2 = t^3 - 1 ∧ y ≠ 0 ∧ t ≠ 0 ∧ t ≠ 1 ∧ t ≠ -2 ∧
      ∀ i ∈ s, (P i).eval t ≠ 0 := by
  classical
  let E : K[X] := X * (X-C 1) * (X+C 2)
  let A : K[X] := E * ∏ i ∈ s, P i
  have hE : E ≠ 0 :=
    mul_ne_zero (mul_ne_zero X_ne_zero (monic_X_sub_C 1).ne_zero)
      (monic_X_add_C 2).ne_zero
  have hA : A ≠ 0 := mul_ne_zero hE (Finset.prod_ne_zero_iff.mpr hne)
  have hEdeg : E.natDegree ≤ 3 := by
    calc
      E.natDegree ≤ (X * (X-C 1) : K[X]).natDegree + (X+C 2 : K[X]).natDegree :=
        natDegree_mul_le
      _ ≤ ((X : K[X]).natDegree + (X-C 1 : K[X]).natDegree) +
          (X+C 2 : K[X]).natDegree := Nat.add_le_add_right natDegree_mul_le _
      _ = 3 := by simp only [natDegree_X, natDegree_X_sub_C, natDegree_X_add_C]
  have hproddeg : (∏ i ∈ s, P i).natDegree ≤ s.card*D := by
    calc
      _ ≤ ∑ i ∈ s, (P i).natDegree := natDegree_prod_le _ _
      _ ≤ ∑ _i ∈ s, D := Finset.sum_le_sum hdeg
      _ = s.card*D := by simp
  have hAdeg : A.natDegree ≤ 3+s.card*D :=
    natDegree_mul_le.trans (Nat.add_le_add hEdeg hproddeg)
  have hA1 : A.eval 1 = 0 := by simp [A, E]
  obtain ⟨t, y, hcurve, hy, hAt⟩ := exists_curve_point_avoiding_polynomial A hA hA1 hcube
    (by omega)
  refine ⟨t, y, hcurve, hy, ?_, ?_, ?_, ?_⟩
  · intro hz
    subst t
    exact hAt (by simp [A, E])
  · intro hz
    subst t
    exact hAt hA1
  · intro hz
    subst t
    exact hAt (by simp [A, E])
  · intro i hi hz
    have hp : ∏ i ∈ s, (P i).eval t = 0 := Finset.prod_eq_zero hi hz
    exact hAt (by simp only [A, eval_mul, eval_prod, hp, mul_zero])

end FiniteField

open HigherSummandRecursion

/-- The actual fixed-degree summation family admits a simultaneous E0 target. -/
theorem exists_summation_target (p j : ℕ) [Fact p.Prime]
    (hmod : p % 3 = 2) (prefixes : Finset (Fin (j+2) → ZMod p))
    (hsize : 5 + 2*(prefixes.card * 2^(j+1)) < p) :
    ∃ t y : ZMod p, y^2 = t^3 - 1 ∧ y ≠ 0 ∧ t ≠ 0 ∧ t ≠ 1 ∧ t ≠ -2 ∧
      ∀ u ∈ prefixes,
        (summationPolynomial 0 (-1) (sequenceOfFin u) j).eval t ≠ 0 := by
  have hp5 : 5 < p := by omega
  have hcast : ∀ n : ℕ, 0 < n → n < p → (n : ZMod p) ≠ 0 := by
    intro n hn hnp hz
    have hd := (ZMod.natCast_zmod_eq_zero_iff_dvd n p).mp hz
    exact (not_le_of_gt hnp) (Nat.le_of_dvd hn hd)
  have htwo : (2 : ZMod p) ≠ 0 := hcast 2 (by decide) (by omega)
  have hthree : (3 : ZMod p) ≠ 0 := hcast 3 (by decide) (by omega)
  have hdisc : 4*(0 : ZMod p)^3 + 27*(-1 : ZMod p)^2 ≠ 0 := by
    have heq : 4*(0 : ZMod p)^3 + 27*(-1 : ZMod p)^2 = (3 : ZMod p)^3 := by ring
    rw [heq]
    exact pow_ne_zero 3 hthree
  have hcop : (p-1).Coprime 3 := by
    apply Nat.Coprime.symm
    apply Nat.prime_three.coprime_iff_not_dvd.mpr
    intro hd
    have hzero := Nat.mod_eq_zero_of_dvd hd
    omega
  apply exists_curve_point_avoiding_family prefixes
    (fun u => summationPolynomial 0 (-1) (sequenceOfFin u) j) (2^(j+1))
  · intro u _
    exact summationPolynomial_ne_zero 0 (-1) (sequenceOfFin u) j htwo hdisc
  · intro u _
    exact summationPolynomial_degree 0 (-1) (sequenceOfFin u) j
  · apply cube_surjective_of_coprime_card
    simpa only [ZMod.card] using hcop
  · simpa only [ZMod.card] using hsize

/-- The strict bound cannot be relaxed to five, even for an empty family. -/
theorem characteristic_five_no_exceptional_target :
    ¬ ∃ t y : ZMod 5, y^2 = t^3 - 1 ∧ t ≠ 0 ∧ t ≠ 1 ∧ t ≠ -2 := by
  decide

end HigherSummandFiniteTarget

#print axioms HigherSummandFiniteTarget.cube_surjective_of_coprime_card
#print axioms HigherSummandFiniteTarget.exists_curve_point_avoiding_polynomial
#print axioms HigherSummandFiniteTarget.exists_curve_point_avoiding_family
#print axioms HigherSummandFiniteTarget.exists_summation_target
#print axioms HigherSummandFiniteTarget.characteristic_five_no_exceptional_target
