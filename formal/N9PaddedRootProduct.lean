import N8PaddedResultantProbe
import Mathlib.Algebra.Polynomial.Degree.Support

/-!
# Corrected Newton factorization and the padded root product

This module supplies the matrix identity left conditional in
`N8PaddedResultantProbe`.  The explicit hypothesis is a polynomial equality
`paddedPolynomial d F = C a * newtonPrefix α d`; no division, distinct-root,
domain, or nonzero-leading-coefficient assumption is introduced.

The coefficient reconstruction uses Mathlib's polynomial finite-sum law.
The two matrix row identities then use the already qualified Newton expansion.
The final determinant is the prescribed-degree resultant, including zero
polynomials and empty blocks.  This is a component of the higher-summand
program, not the source specialization or the full growth theorem.
-/

namespace HigherSummandPaddedProbe

open scoped BigOperators
open Polynomial

variable {R : Type*} [CommRing R]

/-- Coefficient reconstruction in descending order, from Mathlib's `sum_fin`.
The support condition includes the zero polynomial and `n = 0`. -/
theorem polynomial_descending_reconstruction (P : R[X]) (n : ℕ)
    (hP : ∀ k, n ≤ k → P.coeff k = 0) :
    (∑ i : Fin n, Polynomial.C (P.coeff (n-1-i.val)) *
      Polynomial.X^(n-1-i.val)) = P := by
  rw [Fin.sum_univ_eq_sum_range
    (fun k => Polynomial.C (P.coeff (n-1-k)) * Polynomial.X^(n-1-k)) n]
  rw [Finset.sum_range_reflect (fun k => Polynomial.C (P.coeff k) * Polynomial.X^k) n]
  rw [← Fin.sum_univ_eq_sum_range
    (fun k => Polynomial.C (P.coeff k) * Polynomial.X^k) n]
  simp only [Polynomial.C_mul_X_pow_eq_monomial]
  exact (Polynomial.sum_fin (fun k c => Polynomial.monomial k c)
    (by intro k; exact Polynomial.monomial_zero_right k)
    ((Polynomial.degree_lt_iff_coeff_zero P n).mpr hP)).trans P.sum_monomial_eq

/-- Multiply the reconstructed polynomial before taking a coefficient.
This is linearity of polynomial multiplication and coefficient extraction. -/
theorem descending_product_coeff (P Q : R[X]) (n L : ℕ)
    (hP : ∀ k, n ≤ k → P.coeff k = 0) :
    (∑ i : Fin n, P.coeff (n-1-i.val) *
      ((Polynomial.X^(n-1-i.val)) * Q).coeff L) = (P * Q).coeff L := by
  have h := congrArg (fun A : R[X] => (A * Q).coeff L)
    (polynomial_descending_reconstruction P n hP)
  simpa only [Finset.sum_mul, Polynomial.finset_sum_coeff, mul_assoc,
    Polynomial.coeff_C_mul] using h

/-- Top rows of the corrected left product are coefficients of a shifted
Newton prefix times the prescribed polynomial. -/
theorem shiftedNewton_mul_top_coeff (α : ℕ → R) (F G : ℕ → R)
    (d e : ℕ) (i c : Fin (d+e)) (hi : i.val < e) :
    (shiftedNewtonRowMatrix α d e * paddedMatrix d e F G) i c =
      (newtonPrefix (fun n => α (d+n)) (e-1-i.val) *
        paddedPolynomial d F).coeff (d+e-1-c.val) := by
  let P := newtonPrefix (fun n => α (d+n)) (e-1-i.val)
  let f : ℕ → R := fun k => P.coeff (e-1-k) *
    ((Polynomial.X^(e-1-k)) * paddedPolynomial d F).coeff (d+e-1-c.val)
  calc
    _ = ∑ k : Fin (d+e), if k.val < e then f k.val else 0 := by
      rw [Matrix.mul_apply]
      apply Finset.sum_congr rfl
      intro k _
      by_cases hk : k.val < e
      · simp only [shiftedNewtonRowMatrix, if_pos hi, if_pos hk,
          paddedMatrix_top_coeff d e F G k c hk]
        rfl
      · simp only [shiftedNewtonRowMatrix, if_pos hi, if_neg hk, zero_mul]
    _ = ∑ k ∈ Finset.range e, f k := by
      rw [Fin.sum_univ_eq_sum_range (fun k => if k < e then f k else 0) (d+e)]
      calc
        _ = ∑ k ∈ Finset.range e, if k < e then f k else 0 := by
          symm
          apply Finset.sum_subset (Finset.range_mono (by omega : e ≤ d+e))
          intro k _ hk
          rw [if_neg (by simpa only [Finset.mem_range] using hk)]
        _ = _ := by
          apply Finset.sum_congr rfl
          intro k hk
          rw [if_pos (Finset.mem_range.mp hk)]
    _ = (P * paddedPolynomial d F).coeff (d+e-1-c.val) := by
      rw [← Fin.sum_univ_eq_sum_range]
      exact descending_product_coeff P _ e _ (by
        intro k hk
        exact newtonPrefix_coeff_above _ _ k (by omega))

/-- Bottom rows of the corrected left product are coefficients of `B_j Q`.
The omitted top-block coefficients vanish by the degree of `B_j`. -/
theorem shiftedNewton_mul_bottom_coeff (α : ℕ → R) (F G : ℕ → R)
    (d e : ℕ) (i c : Fin (d+e)) (hi : ¬ i.val < e) :
    (shiftedNewtonRowMatrix α d e * paddedMatrix d e F G) i c =
      (newtonPrefix α (d+e-1-i.val) * paddedPolynomial e G).coeff
        (d+e-1-c.val) := by
  have hir := i.isLt
  calc
    _ = ∑ k : Fin (d+e),
      (newtonPrefix α (d+e-1-i.val)).coeff (d+e-1-k.val) *
        ((Polynomial.X^(d+e-1-k.val)) * paddedPolynomial e G).coeff
          (d+e-1-c.val) := by
      rw [Matrix.mul_apply]
      apply Finset.sum_congr rfl
      intro k _
      have hkr := k.isLt
      by_cases hk : k.val < e
      · rw [newtonPrefix_coeff_above α _ _ (by omega)]
        simp only [shiftedNewtonRowMatrix, if_neg hi, if_pos hk, zero_mul]
      · have he : d-1-(k.val-e) = d+e-1-k.val := by omega
        simp only [shiftedNewtonRowMatrix, if_neg hi, if_neg hk,
          newtonBasisMatrix, paddedMatrix_bottom_coeff d e F G k c hk, he]
    _ = _ := descending_product_coeff _ _ (d+e) _ (by
      intro k hk
      exact newtonPrefix_coeff_above α _ k (by omega))

/-- Top rows of the right product multiply the matching Newton row by `a`. -/
theorem newtonProduct_mul_top_coeff (α : ℕ → R) (G : ℕ → R)
    (a : R) (d e : ℕ) (i c : Fin (d+e)) (hi : i.val < e) :
    (newtonProductMatrix α G a d e * newtonBasisMatrix α (d+e)) i c =
      (Polynomial.C a * newtonPrefix α (d+e-1-i.val)).coeff
        (d+e-1-c.val) := by
  simp [Matrix.mul_apply, newtonProductMatrix, hi, newtonBasisMatrix,
    Polynomial.coeff_C_mul]

/-- Bottom rows of the right product are the qualified Newton expansion
of `Q B_j`, with the guarded index `t = i-k` reindexed explicitly. -/
theorem newtonProduct_mul_bottom_coeff (α : ℕ → R) (G : ℕ → R)
    (a : R) (d e : ℕ) (i c : Fin (d+e)) (hi : ¬ i.val < e) :
    (newtonProductMatrix α G a d e * newtonBasisMatrix α (d+e)) i c =
      (paddedPolynomial e G * newtonPrefix α (d+e-1-i.val)).coeff
        (d+e-1-c.val) := by
  have hir := i.isLt
  calc
    _ = ∑ k ∈ (Finset.univ : Finset (Fin (d+e))).filter
        (fun k => k.val ≤ i.val ∧ i.val-k.val ≤ e),
      weightedNewtonCoeff α G e (d+e-1-i.val) (i.val-k.val) *
        (newtonPrefix α (d+e-1-k.val)).coeff (d+e-1-c.val) := by
      simp only [Matrix.mul_apply, newtonProductMatrix, if_neg hi,
        newtonBasisMatrix, ite_mul, zero_mul, Finset.sum_filter]
    _ = ∑ t ∈ Finset.range (e+1),
      weightedNewtonCoeff α G e (d+e-1-i.val) t *
        (newtonPrefix α (d+e-1-i.val+t)).coeff (d+e-1-c.val) := by
      apply Finset.sum_bij (fun k _ => i.val-k.val)
      · intro k hk
        have hg := (Finset.mem_filter.mp hk).2
        exact Finset.mem_range.mpr (by omega)
      · intro k hk l hl hkl
        have hkg := (Finset.mem_filter.mp hk).2
        have hlg := (Finset.mem_filter.mp hl).2
        apply Fin.ext
        omega
      · intro t ht
        have htr := Finset.mem_range.mp ht
        let k : Fin (d+e) := ⟨i.val-t, by omega⟩
        have hk : k ∈ (Finset.univ : Finset (Fin (d+e))).filter
            (fun k => k.val ≤ i.val ∧ i.val-k.val ≤ e) := by
          apply Finset.mem_filter.mpr
          constructor
          · exact Finset.mem_univ _
          · change i.val-t ≤ i.val ∧ i.val-(i.val-t) ≤ e
            omega
        exact ⟨k, hk, by change i.val-(i.val-t) = t; omega⟩
      · intro k hk
        have hkg := (Finset.mem_filter.mp hk).2
        have hkr := k.isLt
        have he : d+e-1-k.val = d+e-1-i.val+(i.val-k.val) := by omega
        rw [he]
    _ = _ := by
      symm
      have h := congrArg (fun P : R[X] => P.coeff (d+e-1-c.val))
        (paddedPolynomial_mul_newtonPrefix α G e (d+e-1-i.val))
      simpa only [Polynomial.finset_sum_coeff, Polynomial.coeff_C_mul] using h

/-- Corrected matrix identity.  The factorization hypothesis is about the
actual padded polynomial; no matrix identity is assumed. -/
theorem shifted_newton_factorization (α : ℕ → R) (F G : ℕ → R)
    (a : R) (d e : ℕ)
    (hF : paddedPolynomial d F = Polynomial.C a * newtonPrefix α d) :
    shiftedNewtonRowMatrix α d e * paddedMatrix d e F G =
      newtonProductMatrix α G a d e * newtonBasisMatrix α (d+e) := by
  ext i c
  by_cases hi : i.val < e
  · rw [shiftedNewton_mul_top_coeff α F G d e i c hi,
      newtonProduct_mul_top_coeff α G a d e i c hi, hF]
    have he : d+(e-1-i.val) = d+e-1-i.val := by omega
    have hp : newtonPrefix (fun n => α (d+n)) (e-1-i.val) *
        (Polynomial.C a * newtonPrefix α d) =
        Polynomial.C a * newtonPrefix α (d+e-1-i.val) := by
      calc
        _ = Polynomial.C a * (newtonPrefix α d *
          newtonPrefix (fun n => α (d+n)) (e-1-i.val)) := by ring
        _ = _ := by rw [newtonPrefix_append, he]
    rw [hp]
  · rw [shiftedNewton_mul_bottom_coeff α F G d e i c hi,
      newtonProduct_mul_bottom_coeff α G a d e i c hi, mul_comm]

/-- The qualified determinant consequence now has its matrix hypothesis
discharged by the actual split-polynomial hypothesis. -/
theorem paddedResultant_split_indexed (α : ℕ → R) (F G : ℕ → R)
    (a : R) (d e : ℕ)
    (hF : paddedPolynomial d F = Polynomial.C a * newtonPrefix α d) :
    paddedResultant d e F G =
      ∏ i : Fin (d+e), if i.val < e then a
      else (paddedPolynomial e G).eval (α (d+e-1-i.val)) := by
  exact paddedResultant_of_shifted_newton_factorization α F G a d e
    (shifted_newton_factorization α F G a d e hF)

/-- Prescribed-degree split-root formula, valid over every commutative ring.
Repeated roots, zero `a`, zero `Q`, and degree-zero blocks are included. -/
theorem paddedResultant_split_root_product (α : ℕ → R) (F G : ℕ → R)
    (a : R) (d e : ℕ)
    (hF : paddedPolynomial d F = Polynomial.C a * newtonPrefix α d) :
    paddedResultant d e F G =
      a^e * ∏ j : Fin d, (paddedPolynomial e G).eval (α j.val) := by
  rw [paddedResultant_split_indexed α F G a d e hF]
  rw [Fin.prod_univ_eq_prod_range
    (fun k => if k < e then a else (paddedPolynomial e G).eval (α (d+e-1-k)))
    (d+e)]
  let f : ℕ → R := fun k => if k < e then a
    else (paddedPolynomial e G).eval (α (d+e-1-k))
  change (∏ k ∈ Finset.range (d+e), f k) = _
  rw [Nat.add_comm d e, Finset.prod_range_add]
  have htop : (∏ k ∈ Finset.range e, f k) = a^e := by
    calc
      _ = ∏ _k ∈ Finset.range e, a := by
        apply Finset.prod_congr rfl
        intro k hk
        exact if_pos (Finset.mem_range.mp hk)
      _ = _ := by simp
  have hbottom : (∏ k ∈ Finset.range d, f (e+k)) =
      ∏ j : Fin d, (paddedPolynomial e G).eval (α j.val) := by
    calc
      _ = ∏ k ∈ Finset.range d,
        (paddedPolynomial e G).eval (α (d-1-k)) := by
          apply Finset.prod_congr rfl
          intro k hk
          have hkr := Finset.mem_range.mp hk
          have he : d+e-1-(e+k) = d-1-k := by omega
          dsimp only [f]
          rw [if_neg (by omega), he]
      _ = ∏ k ∈ Finset.range d,
        (paddedPolynomial e G).eval (α k) :=
          Finset.prod_range_reflect (fun k => (paddedPolynomial e G).eval (α k)) d
      _ = _ := Finset.prod_range _
  rw [htop, hbottom]

end HigherSummandPaddedProbe

#print axioms HigherSummandPaddedProbe.polynomial_descending_reconstruction
#print axioms HigherSummandPaddedProbe.descending_product_coeff
#print axioms HigherSummandPaddedProbe.shiftedNewton_mul_top_coeff
#print axioms HigherSummandPaddedProbe.shiftedNewton_mul_bottom_coeff
#print axioms HigherSummandPaddedProbe.newtonProduct_mul_top_coeff
#print axioms HigherSummandPaddedProbe.newtonProduct_mul_bottom_coeff
#print axioms HigherSummandPaddedProbe.shifted_newton_factorization
#print axioms HigherSummandPaddedProbe.paddedResultant_split_indexed
#print axioms HigherSummandPaddedProbe.paddedResultant_split_root_product
