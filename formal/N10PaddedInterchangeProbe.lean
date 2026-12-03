import N9PaddedRootProduct
import Mathlib.GroupTheory.Perm.Fin

/-!
# Split-root, oriented elimination interchange (qualification candidate)

LFD-HIGHER-SUMMAND-GROWTH, PR #352, successor to #201/#331/#349.
This is a standalone probe, not a registered proof library or a qualified
theorem. N9's first-polynomial split-root formula is the only resultant
product formula used. Reorient the two eliminations so that the split
polynomial is first in each; this isolates all row-permutation signs in
a separate, still-open adapter. The final generic descent through the
universal coefficient ring is also open.

For arbitrary commutative R, roots alpha (d roots) and beta (two roots),
and arbitrary coefficient arrays F,L,Q, with P and L split in R[X],
the new candidate proves

 R_(2,2d)(L, coeff R_(d,2)(P,Q(z,w)))
   = R_(d,4)(P, coeff R_(2,2)(L,Q(z,w))).

Here Q is truncated to bidegree (2,2) by definition, not by a hypothesis
on its evaluations. This orientation is deliberately different from
the canonical interchange in #201: two even-block swaps are needed to
recover that statement. Intermediate coefficients are reconstructed at
the PRESCRIBED degree, even for zero/lower-degree polynomials.
-/

namespace HigherSummandPaddedProbe

open scoped BigOperators
open Polynomial

variable {R : Type*} [CommRing R]

noncomputable section

theorem paddedPolynomial_natDegree_bound (n : ℕ) (F : ℕ → R) :
    (paddedPolynomial n F).natDegree ≤ n := by
  unfold paddedPolynomial
  apply Polynomial.natDegree_sum_le_of_forall_le
  intro k hk
  exact (Polynomial.natDegree_C_mul_X_pow_le (F k) k).trans
    (by have := Finset.mem_range.mp hk; omega)

theorem paddedPolynomial_reconstruct_of_natDegree (P : R[X]) (n : ℕ)
    (h : P.natDegree ≤ n) :
    paddedPolynomial n P.coeff = P := by
  ext k
  rw [coeff_paddedPolynomial]
  by_cases hk : k ≤ n
  · simp only [if_pos hk]
  · rw [if_neg hk]
    symm
    exact (Polynomial.degree_le_iff_coeff_zero P (n : WithBot ℕ)).mp
      (Polynomial.degree_le_of_natDegree_le h) k
      (by exact_mod_cast (Nat.lt_of_not_ge hk))

theorem eval_paddedResultant (d e : ℕ) (F G : ℕ → R[X]) (x : R) :
    (paddedResultant d e F G).eval x =
      paddedResultant d e (fun k => (F k).eval x) (fun k => (G k).eval x) := by
  exact map_paddedResultant (Polynomial.evalRingHom x) d e F G

def interchangeQw (Q : ℕ → ℕ → R) (i : ℕ) : R[X] :=
  paddedPolynomial 2 (Q i)

def interchangeQz (Q : ℕ → ℕ → R) (j : ℕ) : R[X] :=
  paddedPolynomial 2 (fun i => Q i j)

def interchangeLeftInner (d : ℕ) (F : ℕ → R) (Q : ℕ → ℕ → R) : R[X] :=
  paddedResultant d 2 (fun i => Polynomial.C (F i)) (interchangeQw Q)

def interchangeRightInner (L : ℕ → R) (Q : ℕ → ℕ → R) : R[X] :=
  paddedResultant 2 2 (fun j => Polynomial.C (L j)) (interchangeQz Q)

theorem interchangeLeftInner_degree (d : ℕ) (F : ℕ → R)
    (Q : ℕ → ℕ → R) :
    (interchangeLeftInner d F Q).natDegree ≤ 2*d := by
  unfold interchangeLeftInner
  have h := natDegree_paddedResultant_le d 2 0 2
    (fun i => Polynomial.C (F i)) (interchangeQw Q)
    (by intro i; simp)
    (fun i => paddedPolynomial_natDegree_bound 2 (Q i))
  simpa only [mul_zero, zero_add, Nat.mul_comm] using h

theorem interchangeRightInner_degree (L : ℕ → R) (Q : ℕ → ℕ → R) :
    (interchangeRightInner L Q).natDegree ≤ 4 := by
  unfold interchangeRightInner
  exact natDegree_paddedResultant_le 2 2 0 2
    (fun j => Polynomial.C (L j)) (interchangeQz Q)
    (by intro j; simp)
    (fun j => paddedPolynomial_natDegree_bound 2 (fun i => Q i j))

/-- Two evaluations of one finite coefficient table, not equality
inferred from evaluations over a finite field. -/
theorem interchange_eval_comm (Q : ℕ → ℕ → R) (x y : R) :
    (paddedPolynomial 2 (fun i => (interchangeQw Q i).eval y)).eval x =
      (paddedPolynomial 2 (fun j => (interchangeQz Q j).eval x)).eval y := by
  simp only [interchangeQw, interchangeQz, paddedPolynomial,
    Polynomial.eval_finset_sum, Polynomial.eval_mul, Polynomial.eval_C,
    Polynomial.eval_pow, Polynomial.eval_X, Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro j _
  apply Finset.sum_congr rfl
  intro i _
  ring

def interchangeValue (Q : ℕ → ℕ → R) (x y : R) : R :=
  (paddedPolynomial 2 (fun i => (interchangeQw Q i).eval y)).eval x

theorem interchangeLeftInner_eval (d : ℕ) (F : ℕ → R)
    (Q : ℕ → ℕ → R) (a : R) (alpha : ℕ → R)
    (hF : paddedPolynomial d F = Polynomial.C a * newtonPrefix alpha d)
    (y : R) :
    (interchangeLeftInner d F Q).eval y =
      a^2 * ∏ i : Fin d, interchangeValue Q (alpha i.val) y := by
  unfold interchangeLeftInner
  rw [eval_paddedResultant]
  simp only [Polynomial.eval_C]
  exact paddedResultant_split_root_product alpha F
    (fun i => (interchangeQw Q i).eval y) a d 2 hF

theorem interchangeRightInner_eval (L : ℕ → R)
    (Q : ℕ → ℕ → R) (b : R) (beta : ℕ → R)
    (hL : paddedPolynomial 2 L = Polynomial.C b * newtonPrefix beta 2)
    (x : R) :
    (interchangeRightInner L Q).eval x =
      b^2 * ∏ j : Fin 2, interchangeValue Q x (beta j.val) := by
  unfold interchangeRightInner
  rw [eval_paddedResultant]
  simp only [Polynomial.eval_C]
  rw [paddedResultant_split_root_product beta L
    (fun j => (interchangeQz Q j).eval x) b 2 2 hL]
  unfold interchangeValue
  simp_rw [interchange_eval_comm Q x]

/-- Scalar factors and the finite rectangular product can be exchanged
without any division or nonzero assumptions. -/
theorem interchange_scalar_product (d : ℕ) (a b : R)
    (V : Fin d → Fin 2 → R) :
    b^(2*d) * (∏ j : Fin 2, a^2 * ∏ i : Fin d, V i j) =
      a^4 * (∏ i : Fin d, b^2 * ∏ j : Fin 2, V i j) := by
  have hswap : (∏ j : Fin 2, ∏ i : Fin d, V i j) =
      ∏ i : Fin d, ∏ j : Fin 2, V i j := Finset.prod_comm
  rw [Finset.prod_mul_distrib, Finset.prod_mul_distrib, hswap]
  simp only [Finset.prod_const, Finset.card_univ, Fintype.card_fin, ← pow_mul]
  change b^(2*d) * (a^4 * (∏ i : Fin d, ∏ j : Fin 2, V i j)) =
    a^4 * (b^(2*d) * (∏ i : Fin d, ∏ j : Fin 2, V i j))
  ring

/-- Oriented split interchange. This is not yet the generic canonical
interchange: the two even-block swap identities and universal descent
are separate obligations, with no assumptions silently removed. -/
theorem interchange_oriented_split (d : ℕ) (F L : ℕ → R)
    (Q : ℕ → ℕ → R) (a b : R) (alpha beta : ℕ → R)
    (hF : paddedPolynomial d F = Polynomial.C a * newtonPrefix alpha d)
    (hL : paddedPolynomial 2 L = Polynomial.C b * newtonPrefix beta 2) :
    paddedResultant 2 (2*d) L (interchangeLeftInner d F Q).coeff =
      paddedResultant d 4 F (interchangeRightInner L Q).coeff := by
  rw [paddedResultant_split_root_product beta L
    (interchangeLeftInner d F Q).coeff b 2 (2*d) hL,
    paddedResultant_split_root_product alpha F
      (interchangeRightInner L Q).coeff a d 4 hF,
    paddedPolynomial_reconstruct_of_natDegree _ _ (interchangeLeftInner_degree d F Q),
    paddedPolynomial_reconstruct_of_natDegree _ _ (interchangeRightInner_degree L Q)]
  simp_rw [interchangeLeftInner_eval d F Q a alpha hF,
    interchangeRightInner_eval L Q b beta hL]
  exact interchange_scalar_product d a b
    (fun i j => interchangeValue Q (alpha i.val) (beta j.val))

end

end HigherSummandPaddedProbe

#print axioms HigherSummandPaddedProbe.paddedPolynomial_natDegree_bound
#print axioms HigherSummandPaddedProbe.paddedPolynomial_reconstruct_of_natDegree
#print axioms HigherSummandPaddedProbe.eval_paddedResultant
#print axioms HigherSummandPaddedProbe.interchangeLeftInner_degree
#print axioms HigherSummandPaddedProbe.interchangeRightInner_degree
#print axioms HigherSummandPaddedProbe.interchange_eval_comm
#print axioms HigherSummandPaddedProbe.interchangeLeftInner_eval
#print axioms HigherSummandPaddedProbe.interchangeRightInner_eval
#print axioms HigherSummandPaddedProbe.interchange_scalar_product
#print axioms HigherSummandPaddedProbe.interchange_oriented_split


/-!
## Canonical even-block swap adapter (2026-12-02)

Uncompiled extension of the qualified oriented split endpoint. The pinned
Mathlib permutation API provides finRotate_succ_apply, sign_finRotate,
Matrix.det_permute and Matrix.det_submatrix_equiv_self. Instead of counting
inversions in Lean, rotate the rows by the size of the old first block.
An even power of any permutation has sign one, including empty blocks.
The row/column cast preserves values; no actual-degree stripping.

Scope: prove only the even-right-block swap needed twice in canonical
interchange. The general (-1)^(d*e) identity remains a written argument.
No generic descent, native recursion, arbitrary-m growth or target-existence
claim. No local Lean toolchain, no independent review; all new declarations
require pinned hosted qualification.
-/

namespace HigherSummandPaddedProbe

open Polynomial
variable {R : Type*} [CommRing R]

noncomputable section

/-- Iteration of the standard cyclic row permutation, at positive size. -/
theorem padded_rotate_pow_val (n k : ℕ) (r : Fin (n+1)) :
    (((finRotate (n+1))^k) r).val = (r.val+k) % (n+1) := by
  induction k with
  | zero =>
    simp [Nat.mod_eq_of_lt r.isLt]
  | succ k ih =>
    rw [pow_succ', Equiv.Perm.mul_apply, finRotate_succ_apply]
    rw [Fin.val_add, Fin.val_one' (n+1), ih]
    calc
      ((r.val+k) % (n+1) + 1 % (n+1)) % (n+1) =
          (r.val+k+1) % (n+1) := (Nat.add_mod (r.val+k) 1 (n+1)).symm
      _ = _ := by rw [Nat.add_assoc]

/-- Pullback row index for the block swap; empty index sets are vacuous. -/
theorem padded_rotate_block_val (d e : ℕ) (r : Fin (d+e)) :
    (((finRotate (d+e))^e) r).val =
      if r.val < d then e+r.val else r.val-d := by
  have hmod : (((finRotate (d+e))^e) r).val = (r.val+e) % (d+e) := by
    generalize h : d+e = n at r ⊢
    cases n with
    | zero => exact Fin.elim0 r
    | succ n => exact padded_rotate_pow_val n e r
  rw [hmod]
  have hr := r.isLt
  by_cases h : r.val < d
  · rw [if_pos h, Nat.mod_eq_of_lt (by omega : r.val+e < d+e)]
    omega
  · rw [if_neg h, show r.val+e = (r.val-d)+(d+e) by omega]
    rw [Nat.add_mod_right, Nat.mod_eq_of_lt (by omega : r.val-d < d+e)]

/-- Exact entry identity, with the dimension cast applied to both indices. -/
theorem padded_swap_matrix (d e : ℕ) (F G : ℕ → R) :
    (paddedMatrix e d G F).submatrix (finCongr (Nat.add_comm d e))
      (finCongr (Nat.add_comm d e)) =
      (paddedMatrix d e F G).submatrix ((finRotate (d+e))^e) id := by
  ext r c
  have hr := r.isLt
  have hcr : (finCongr (Nat.add_comm d e) r).val = r.val := rfl
  have hcc : (finCongr (Nat.add_comm d e) c).val = c.val := rfl
  simp only [Matrix.submatrix_apply, paddedMatrix, hcr, hcc, id_eq,
    padded_rotate_block_val]
  by_cases h : r.val < d
  · simp only [if_pos h, Nat.add_comm e r.val]
    simp only [if_neg (by omega : ¬ r.val+e < e),
      show r.val+e-e = r.val by omega]
  · simp only [if_neg h, if_pos (by omega : r.val-d < e),
      show r.val-d+d = r.val by omega]

/-- Even rotation power is sign one, without a nonempty-size assumption. -/
theorem padded_rotate_even_sign (n k : ℕ) :
    Equiv.Perm.sign ((finRotate n)^(2*k)) = 1 := by
  rw [map_pow, pow_mul]
  rcases Int.units_eq_one_or (Equiv.Perm.sign (finRotate n)) with h | h
  · simp [h]
  · simp [h]

theorem paddedResultant_swap_even_right (d k : ℕ) (F G : ℕ → R) :
    paddedResultant (2*k) d G F = paddedResultant d (2*k) F G := by
  unfold paddedResultant
  rw [← Matrix.det_submatrix_equiv_self (finCongr (Nat.add_comm d (2*k)))
      (paddedMatrix (2*k) d G F), padded_swap_matrix,
    Matrix.det_permute, padded_rotate_even_sign]
  simp

/-- Canonical split interchange; both swaps have even block size.
The generic statement without hF and hL is intentionally not asserted. -/
theorem interchange_canonical_split (d : ℕ) (F L : ℕ → R)
    (Q : ℕ → ℕ → R) (a b : R) (alpha beta : ℕ → R)
    (hF : paddedPolynomial d F = Polynomial.C a * newtonPrefix alpha d)
    (hL : paddedPolynomial 2 L = Polynomial.C b * newtonPrefix beta 2) :
    paddedResultant (2*d) 2 (interchangeLeftInner d F Q).coeff L =
      paddedResultant d 4 F
        (paddedResultant 2 2 (interchangeQz Q)
          (fun j => Polynomial.C (L j))).coeff := by
  have houter := paddedResultant_swap_even_right 2 d L
    (interchangeLeftInner d F Q).coeff
  have hinner : paddedResultant 2 2 (interchangeQz Q)
      (fun j => Polynomial.C (L j)) = interchangeRightInner L Q := by
    unfold interchangeRightInner
    exact paddedResultant_swap_even_right 2 1
      (fun j => Polynomial.C (L j)) (interchangeQz Q)
  rw [houter, hinner]
  exact interchange_oriented_split d F L Q a b alpha beta hF hL

/-- Odd-block negative regression over integers: an unconditional
signless swap would identify -2 and +2. -/
theorem padded_odd_swap_negative :
    paddedResultant 1 1 (fun i => if i = 0 then (-1 : ℤ) else 1)
      (fun i => if i = 0 then (-3 : ℤ) else 1) ≠
    paddedResultant 1 1 (fun i => if i = 0 then (-3 : ℤ) else 1)
      (fun i => if i = 0 then (-1 : ℤ) else 1) := by
  have h₁ : paddedMatrix 1 1 (fun i => if i = 0 then (-1 : ℤ) else 1)
      (fun i => if i = 0 then (-3 : ℤ) else 1) =
      (!![1, -1; 1, -3] : Matrix (Fin 2) (Fin 2) ℤ) := by
    ext i j
    fin_cases i <;> fin_cases j <;> rfl
  have h₂ : paddedMatrix 1 1 (fun i => if i = 0 then (-3 : ℤ) else 1)
      (fun i => if i = 0 then (-1 : ℤ) else 1) =
      (!![1, -3; 1, -1] : Matrix (Fin 2) (Fin 2) ℤ) := by
    ext i j
    fin_cases i <;> fin_cases j <;> rfl
  unfold paddedResultant
  rw [h₁, h₂]
  change (Matrix.det (!![1, -1; 1, -3] : Matrix (Fin 2) (Fin 2) ℤ)) ≠
    Matrix.det (!![1, -3; 1, -1] : Matrix (Fin 2) (Fin 2) ℤ)
  rw [Matrix.det_fin_two_of, Matrix.det_fin_two_of]
  norm_num

end
end HigherSummandPaddedProbe

#print axioms HigherSummandPaddedProbe.padded_rotate_pow_val
#print axioms HigherSummandPaddedProbe.padded_rotate_block_val
#print axioms HigherSummandPaddedProbe.padded_swap_matrix
#print axioms HigherSummandPaddedProbe.padded_rotate_even_sign
#print axioms HigherSummandPaddedProbe.paddedResultant_swap_even_right
#print axioms HigherSummandPaddedProbe.interchange_canonical_split
#print axioms HigherSummandPaddedProbe.padded_odd_swap_negative
