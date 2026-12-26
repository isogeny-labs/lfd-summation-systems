import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.FieldTheory.IsAlgClosed.Basic
import Mathlib.RingTheory.EuclideanDomain

/-!
# The Sylvester matrix and a nonvanishing criterion for its determinant

The pinned Mathlib has no resultant. This module defines the Sylvester matrix of two
polynomials with prescribed formal degrees, proves that it commutes with ring maps, and proves
the one fact about its determinant that the fibre lemma of the m-summand selector bound needs:
over a field, if `q` has exact degree `b`, `p` has degree at most `a` and `p, q` are coprime,
the determinant is nonzero. The proof goes through the kernel: a kernel vector encodes
polynomials `u, w` with `u p + w q = 0`, `deg u < b`, and coprimality forces `q ∣ u`, hence
`u = 0`, hence `w = 0`.

The second half specializes to an algebraically closed field `F` and a second polynomial with
coefficients in `F[X]`: if the coefficient of `Y^b` is nonzero and `q` does not vanish at the
roots of `p`, the determinant is a nonzero element of `F[X]`. It is proved by evaluating `X` at
a point avoiding the finitely many bad values, which exist because `F` is infinite.
-/

noncomputable section

namespace ICFallDegrees.Sylvester

open Polynomial Matrix

variable {R : Type*} [CommRing R]

/-- Row index of the Sylvester matrix as a natural number below `b + a`. -/
def rowIdx {a b : ℕ} (r : Fin b ⊕ Fin a) : ℕ := (finSumFinEquiv r).val

theorem rowIdx_lt {a b : ℕ} (r : Fin b ⊕ Fin a) : rowIdx r < b + a := (finSumFinEquiv r).isLt

/-- The Sylvester matrix of `p` (formal degree `a`) and `q` (formal degree `b`). Column
`inl i` holds the coefficients of `X^i * p`, column `inr j` those of `X^j * q`; row `r` is the
coefficient of `X^(rowIdx r)`. -/
def sylvester (a b : ℕ) (p q : R[X]) : Matrix (Fin b ⊕ Fin a) (Fin b ⊕ Fin a) R :=
  fun r c => Sum.elim (fun i : Fin b => (X ^ (i : ℕ) * p).coeff (rowIdx r))
    (fun j : Fin a => (X ^ (j : ℕ) * q).coeff (rowIdx r)) c

theorem sylvester_inl {a b : ℕ} (p q : R[X]) (r : Fin b ⊕ Fin a) (i : Fin b) :
    sylvester a b p q r (Sum.inl i) = (X ^ (i : ℕ) * p).coeff (rowIdx r) := rfl

theorem sylvester_inr {a b : ℕ} (p q : R[X]) (r : Fin b ⊕ Fin a) (j : Fin a) :
    sylvester a b p q r (Sum.inr j) = (X ^ (j : ℕ) * q).coeff (rowIdx r) := rfl

/-- The Sylvester matrix commutes with ring maps. -/
theorem sylvester_map {S : Type*} [CommRing S] (f : R →+* S) (a b : ℕ) (p q : R[X]) :
    (sylvester a b p q).map f = sylvester a b (p.map f) (q.map f) := by
  ext r c
  rcases c with i | j
  · rw [Matrix.map_apply, sylvester_inl, sylvester_inl, ← Polynomial.coeff_map,
      Polynomial.map_mul, Polynomial.map_pow, Polynomial.map_X]
  · rw [Matrix.map_apply, sylvester_inr, sylvester_inr, ← Polynomial.coeff_map,
      Polynomial.map_mul, Polynomial.map_pow, Polynomial.map_X]

/-- The resultant of formal degrees `(a, b)`: the determinant of the Sylvester matrix. -/
def res (a b : ℕ) (p q : R[X]) : R := (sylvester a b p q).det

theorem res_map {S : Type*} [CommRing S] (f : R →+* S) (a b : ℕ) (p q : R[X]) :
    f (res a b p q) = res a b (p.map f) (q.map f) := by
  unfold res
  rw [RingHom.map_det, RingHom.mapMatrix_apply, sylvester_map]

/-! ## Kernel vectors as pairs of polynomials -/

/-- The polynomial `∑ v (inl i) X^i` of a vector. -/
def polyL {a b : ℕ} (v : Fin b ⊕ Fin a → R) : R[X] := ∑ i : Fin b, C (v (Sum.inl i)) * X ^ (i : ℕ)

/-- The polynomial `∑ v (inr j) X^j` of a vector. -/
def polyR {a b : ℕ} (v : Fin b ⊕ Fin a → R) : R[X] := ∑ j : Fin a, C (v (Sum.inr j)) * X ^ (j : ℕ)

theorem coeff_finSum {n : ℕ} (c : Fin n → R) (i : Fin n) :
    (∑ j : Fin n, C (c j) * X ^ (j : ℕ)).coeff i = c i := by
  rw [finset_sum_coeff]
  simp only [coeff_C_mul_X_pow]
  rw [Finset.sum_eq_single i]
  · simp
  · intro j _ hj
    rw [if_neg]
    intro h
    exact hj (Fin.ext h).symm
  · intro h
    exact absurd (Finset.mem_univ i) h

theorem coeff_finSum_of_le {n : ℕ} (c : Fin n → R) {i : ℕ} (hi : n ≤ i) :
    (∑ j : Fin n, C (c j) * X ^ (j : ℕ)).coeff i = 0 := by
  rw [finset_sum_coeff]
  apply Finset.sum_eq_zero
  intro j _
  rw [coeff_C_mul_X_pow, if_neg]
  have := j.isLt
  omega

theorem degree_finSum_lt {n : ℕ} (c : Fin n → R) :
    (∑ j : Fin n, C (c j) * X ^ (j : ℕ)).degree < (n : WithBot ℕ) := degree_sum_fin_lt c

theorem coeff_polyL {a b : ℕ} (v : Fin b ⊕ Fin a → R) (i : Fin b) :
    (polyL v).coeff i = v (Sum.inl i) := coeff_finSum _ i

theorem coeff_polyR {a b : ℕ} (v : Fin b ⊕ Fin a → R) (j : Fin a) :
    (polyR v).coeff j = v (Sum.inr j) := coeff_finSum _ j

/-- Row `r` of `M v` is the coefficient of `X^(rowIdx r)` in `polyL v * p + polyR v * q`. -/
theorem mulVec_apply {a b : ℕ} (p q : R[X]) (v : Fin b ⊕ Fin a → R) (r : Fin b ⊕ Fin a) :
    (sylvester a b p q *ᵥ v) r = (polyL v * p + polyR v * q).coeff (rowIdx r) := by
  simp only [Matrix.mulVec, dotProduct]
  rw [Fintype.sum_sum_type, coeff_add, polyL, polyR, Finset.sum_mul, Finset.sum_mul,
    finset_sum_coeff, finset_sum_coeff]
  congr 1
  · apply Finset.sum_congr rfl
    intro i _
    rw [sylvester_inl, mul_assoc, coeff_C_mul, mul_comm]
  · apply Finset.sum_congr rfl
    intro j _
    rw [sylvester_inr, mul_assoc, coeff_C_mul, mul_comm]

/-- A product `u * p` with `deg u < n` and `deg p ≤ m` has no coefficient at or above `n + m`. -/
theorem coeff_mul_finSum_eq_zero {n m : ℕ} (c : Fin n → R) {p : R[X]} (hp : p.natDegree ≤ m)
    {r : ℕ} (hr : n + m ≤ r) : ((∑ j : Fin n, C (c j) * X ^ (j : ℕ)) * p).coeff r = 0 := by
  rw [coeff_mul]
  apply Finset.sum_eq_zero
  intro x hx
  rw [Finset.mem_antidiagonal] at hx
  by_cases h : n ≤ x.1
  · rw [coeff_finSum_of_le c h, zero_mul]
  · rw [coeff_eq_zero_of_natDegree_lt (p := p) (by omega), mul_zero]

/-- A kernel vector gives a relation `polyL v * p + polyR v * q = 0`. -/
theorem relation_of_mulVec_eq_zero {a b : ℕ} {p q : R[X]} (hp : p.natDegree ≤ a)
    (hq : q.natDegree ≤ b) {v : Fin b ⊕ Fin a → R} (h : sylvester a b p q *ᵥ v = 0) :
    polyL v * p + polyR v * q = 0 := by
  ext r
  rw [coeff_zero]
  by_cases hr : r < b + a
  · have := congrFun h (finSumFinEquiv.symm ⟨r, hr⟩)
    rw [mulVec_apply, Pi.zero_apply, rowIdx, Equiv.apply_symm_apply] at this
    exact this
  · rw [coeff_add, polyL, polyR, coeff_mul_finSum_eq_zero _ hp (by omega),
      coeff_mul_finSum_eq_zero _ hq (by omega), add_zero]

/-! ## Nonvanishing over a field -/

section Field

variable {F : Type*} [Field F]

/-- Over a field: if `q` has exact degree `b`, `p` has degree at most `a` and `p, q` are
coprime, the Sylvester determinant is nonzero. -/
theorem det_ne_zero_of_isCoprime {a b : ℕ} {p q : F[X]} (hp : p.natDegree ≤ a)
    (hq : q.natDegree ≤ b) (hqb : q.coeff b ≠ 0) (hcop : IsCoprime p q) :
    (sylvester a b p q).det ≠ 0 := by
  intro hdet
  obtain ⟨v, hv, hMv⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr hdet
  have hrel := relation_of_mulVec_eq_zero hp hq hMv
  have hq0 : q ≠ 0 := by
    rintro rfl
    exact hqb (coeff_zero b)
  have hqdeg : q.degree = b :=
    le_antisymm (natDegree_le_iff_degree_le.mp hq) (le_degree_of_ne_zero hqb)
  have hdvd : q ∣ polyL v * p := by
    refine ⟨-polyR v, ?_⟩
    linear_combination hrel
  have hu : polyL v = 0 := by
    have hqu : q ∣ polyL v := hcop.symm.dvd_of_dvd_mul_right hdvd
    by_contra hne
    have hle := degree_le_of_dvd hqu hne
    have hlt : (polyL v).degree < b := degree_finSum_lt _
    rw [hqdeg] at hle
    exact absurd (lt_of_le_of_lt hle hlt) (lt_irrefl _)
  have hw : polyR v = 0 := by
    rw [hu, zero_mul, zero_add] at hrel
    exact (mul_eq_zero.mp hrel).resolve_right hq0
  apply hv
  funext c
  rcases c with i | j
  · rw [← coeff_polyL v i, hu, coeff_zero, Pi.zero_apply]
  · rw [← coeff_polyR v j, hw, coeff_zero, Pi.zero_apply]

/-- Over an algebraically closed field, polynomials without a common root are coprime. -/
theorem isCoprime_of_no_common_root [IsAlgClosed F] {p q : F[X]} (hp : p ≠ 0)
    (h : ∀ x, p.IsRoot x → ¬ q.IsRoot x) : IsCoprime p q := by
  classical
  rw [← EuclideanDomain.gcd_isUnit_iff]
  by_contra hunit
  have hg0 : EuclideanDomain.gcd p q ≠ 0 := fun h0 =>
    hp (EuclideanDomain.gcd_eq_zero_iff.mp h0).1
  have hdeg : (EuclideanDomain.gcd p q).degree ≠ 0 := fun h0 =>
    hunit (isUnit_iff_degree_eq_zero.mpr h0)
  obtain ⟨x, hx⟩ := IsAlgClosed.exists_root _ hdeg
  exact h x (eval_eq_zero_of_dvd_of_eval_eq_zero (EuclideanDomain.gcd_dvd_left p q) hx)
    (eval_eq_zero_of_dvd_of_eval_eq_zero (EuclideanDomain.gcd_dvd_right p q) hx)

/-- Evaluation at `z` of a polynomial in `Y` over `F[X]`, applied at `Y = C ρ`. -/
theorem eval_map_evalRingHom (B : (F[X])[X]) (z ρ : F) :
    (B.map (evalRingHom z)).eval ρ = (B.eval (C ρ)).eval z := by
  rw [eval_map, ← coe_evalRingHom, ← eval₂_at_apply, coe_evalRingHom, eval_C]

/-- The main criterion. Let `F` be algebraically closed, `p ∈ F[Y]` nonzero of degree at most
`a`, and `B ∈ F[X][Y]` of degree at most `b` whose coefficient of `Y^b` is nonzero and which
does not vanish at `Y = ρ` for any root `ρ` of `p`. Then the Sylvester determinant of
`(p, B)`, an element of `F[X]`, is nonzero. -/
theorem det_ne_zero_of_roots [IsAlgClosed F] {a b : ℕ} {p : F[X]} {B : (F[X])[X]}
    (hp : p ≠ 0) (hpa : p.natDegree ≤ a) (hB : B.natDegree ≤ b) (hBb : B.coeff b ≠ 0)
    (hroot : ∀ ρ, p.IsRoot ρ → B.eval (C ρ) ≠ 0) :
    (sylvester a b (p.map C) B).det ≠ 0 := by
  classical
  set G : F[X] := B.coeff b * (p.roots.map (fun ρ => B.eval (C ρ))).prod with hG
  have hG0 : G ≠ 0 := by
    refine mul_ne_zero hBb (Multiset.prod_ne_zero ?_)
    intro h0
    obtain ⟨ρ, hρ, hρ0⟩ := Multiset.mem_map.mp h0
    exact hroot ρ ((mem_roots hp).mp hρ) hρ0
  obtain ⟨z, hz⟩ : ∃ z : F, G.eval z ≠ 0 := by
    by_contra hall
    push_neg at hall
    exact hG0 (Polynomial.funext (fun z => by rw [hall z, eval_zero]))
  rw [hG, eval_mul, eval_multiset_prod] at hz
  have hcoeff : (B.coeff b).eval z ≠ 0 := left_ne_zero_of_mul hz
  have hprod := right_ne_zero_of_mul hz
  set B0 : F[X] := B.map (evalRingHom z) with hB0
  have hB0deg : B0.natDegree ≤ b := natDegree_map_le.trans hB
  have hB0b : B0.coeff b ≠ 0 := by
    rw [hB0, coeff_map, coe_evalRingHom]
    exact hcoeff
  have hB0root : ∀ ρ, p.IsRoot ρ → ¬ B0.IsRoot ρ := by
    intro ρ hρ hB0ρ
    apply hprod
    apply Multiset.prod_eq_zero
    rw [Multiset.map_map, Multiset.mem_map]
    refine ⟨ρ, (mem_roots hp).mpr hρ, ?_⟩
    rw [Function.comp_apply, ← eval_map_evalRingHom]
    exact hB0ρ
  have hdet0 := det_ne_zero_of_isCoprime hpa hB0deg hB0b
    (isCoprime_of_no_common_root hp hB0root)
  intro hdet
  apply hdet0
  have key := res_map (evalRingHom z) a b (p.map C) B
  have hid : (evalRingHom z).comp C = RingHom.id F := RingHom.ext (fun x => by simp)
  rw [Polynomial.map_map, hid, Polynomial.map_id] at key
  unfold res at key
  rw [hdet, map_zero] at key
  exact key.symm

end Field

end ICFallDegrees.Sylvester

end

/-! Audit: the determinant criterion rests on no axiom beyond the three of classical logic.
The `#print axioms` lines are kept here instead. -/
#print axioms ICFallDegrees.Sylvester.det_ne_zero_of_isCoprime
#print axioms ICFallDegrees.Sylvester.det_ne_zero_of_roots
