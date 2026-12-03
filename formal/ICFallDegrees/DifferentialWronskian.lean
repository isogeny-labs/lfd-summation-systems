import Mathlib.Algebra.BigOperators.Fin
import Mathlib.LinearAlgebra.LinearIndependent.Defs
import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv
import Mathlib.RingTheory.Derivation.Basic

/-!
# Wronskians over a field with a derivation

The differential-algebra step of `docs/proofs/N8-growth.md`, section 3.1(a),
stated over existing Mathlib structures. This module has no curve, height,
characteristic-zero, or finite-field hypothesis. The coefficient field need
only contain every constant of the derivation for the implication proved here.
-/

open scoped BigOperators
open Matrix

namespace DifferentialWronskian

variable {K C F : Type*} [CommRing K] [Field C] [Field F]
  [Algebra K F] [Algebra C F]

/-- The ordinary Wronskian matrix, composed from the given derivation's iterates. -/
def matrix (D : Derivation K F F) {n : ℕ} (f : Fin n → F) :
    Matrix (Fin n) (Fin n) F :=
  fun i j => ((D : F → F)^[i.val]) (f j)

/-- The Wronskian criterion in N8 section 3.1(a): independence over a field
containing every differential constant implies a nonzero Wronskian. The proof
works in arbitrary characteristic and includes the empty family. -/
theorem det_ne_zero_of_linearIndependent (D : Derivation K F F)
    (hconstants : ∀ x : F, D x = 0 → ∃ c : C, algebraMap C F c = x) :
    ∀ {n : ℕ} (f : Fin n → F), LinearIndependent C f → (matrix D f).det ≠ 0 := by
  classical
  intro n
  induction n with
  | zero =>
      intro f hf
      simp
  | succ n ih =>
      intro f hf hdet
      have hsmall : (matrix D (f ∘ Fin.castSucc)).det ≠ 0 :=
        ih (f ∘ Fin.castSucc) (hf.comp Fin.castSucc (Fin.castSucc_injective n))
      obtain ⟨v, hvne, hv⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr hdet
      have hvlast : v (Fin.last n) ≠ 0 := by
        intro hlast
        have hz : matrix D (f ∘ Fin.castSucc) *ᵥ (v ∘ Fin.castSucc) = 0 := by
          funext i
          have hi := congrFun hv i.castSucc
          simp only [Matrix.mulVec, dotProduct, matrix, Pi.zero_apply] at hi ⊢
          rw [Fin.sum_univ_castSucc] at hi
          simpa only [Function.comp_apply, hlast, mul_zero, add_zero] using hi
        have hz' := Matrix.eq_zero_of_mulVec_eq_zero hsmall hz
        apply hvne
        funext j
        exact Fin.lastCases hlast (fun i => congrFun hz' i) j
      let w : Fin (n + 1) → F := fun j => v j / v (Fin.last n)
      have hwlast : w (Fin.last n) = 1 := div_self hvlast
      have hw : ∀ i, ∑ j, matrix D f i j * w j = 0 := by
        intro i
        calc
          ∑ j, matrix D f i j * w j =
              (∑ j, matrix D f i j * v j) / v (Fin.last n) := by
            simp only [w, div_eq_mul_inv, mul_assoc, Finset.sum_mul]
          _ = 0 := by
            have hi := congrFun hv i
            change (∑ j, matrix D f i j * v j) = 0 at hi
            rw [hi, zero_div]
      have hd : ∀ i : Fin n, ∑ j, matrix D f i.castSucc j * D (w j) = 0 := by
        intro i
        have hi := congrArg (fun x : F => D x) (hw i.castSucc)
        have hderiv : ∀ j, D (matrix D f i.castSucc j) = matrix D f i.succ j := by
          intro j
          exact (Function.iterate_succ_apply' (D : F → F) i.val (f j)).symm
        simp only [map_sum, Derivation.leibniz, smul_eq_mul, map_zero,
          Finset.sum_add_distrib] at hi
        have hnext : (∑ j, w j * D (matrix D f i.castSucc j)) = 0 := by
          simp_rw [hderiv]
          simpa only [mul_comm] using hw i.succ
        rw [hnext, add_zero] at hi
        exact hi
      have hdsmall : matrix D (f ∘ Fin.castSucc) *ᵥ
          (fun j => D (w j.castSucc)) = 0 := by
        funext i
        have hi := hd i
        rw [Fin.sum_univ_castSucc] at hi
        simpa only [Matrix.mulVec, dotProduct, matrix, Function.comp_apply,
          Pi.zero_apply, hwlast, Derivation.map_one_eq_zero, mul_zero, add_zero] using hi
      have hdzero := Matrix.eq_zero_of_mulVec_eq_zero hsmall hdsmall
      have hdall : ∀ j, D (w j) = 0 := by
        intro j
        refine Fin.lastCases ?_ (fun i => congrFun hdzero i) j
        rw [hwlast, Derivation.map_one_eq_zero]
      choose c hc using fun j => hconstants (w j) (hdall j)
      have hrel : ∑ j, c j • f j = 0 := by
        simp only [Algebra.smul_def, hc]
        simpa only [matrix, Fin.val_zero, Function.iterate_zero_apply, mul_comm]
          using hw (0 : Fin (n + 1))
      have hc0 := (Fintype.linearIndependent_iff.mp hf) c hrel (Fin.last n)
      have hlastzero : w (Fin.last n) = 0 := by
        rw [← hc, hc0, map_zero]
      exact one_ne_zero (hwlast.symm.trans hlastzero)

end DifferentialWronskian

#print axioms DifferentialWronskian.det_ne_zero_of_linearIndependent
