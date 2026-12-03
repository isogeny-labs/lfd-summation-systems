import ICFallDegrees.DifferentialWronskian
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Module.LinearMap.End
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-!
# Normalized cofactors for an arbitrary derivation

Generic determinant algebra for N8 section 3.1. The differential constants
remain explicit; no pole, height, circuit, or spread estimate is assumed.
-/

open scoped BigOperators
open Matrix

namespace DifferentialWronskian

variable {K F : Type*} [CommRing K] [Field F] [Algebra K F]

/-- Iterated differentiation commutes with multiplication by a differential constant. -/
theorem iterate_const_mul (D : Derivation K F F) (c : F) (hc : D c = 0)
    (n : ℕ) (x : F) :
    ((D : F → F)^[n]) (c * x) = c * ((D : F → F)^[n]) x := by
  induction n with
  | zero => rfl
  | succ n ih =>
      simp only [Function.iterate_succ_apply', ih, Derivation.leibniz,
        hc, smul_eq_mul, mul_zero, add_zero]

/-- Constant finite combinations inherit additivity from powers of the given linear map. -/
theorem iterate_const_sum (D : Derivation K F F) {ι : Type*} [Fintype ι]
    (c f : ι → F) (hc : ∀ j, D (c j) = 0) (n : ℕ) :
    ((D : F → F)^[n]) (∑ j, c j * f j) =
      ∑ j, c j * ((D : F → F)^[n]) (f j) := by
  calc
    ((D : F → F)^[n]) (∑ j, c j * f j) =
        (D.toLinearMap ^ n) (∑ j, c j * f j) :=
      (Module.End.pow_apply D.toLinearMap n _).symm
    _ = ∑ j, (D.toLinearMap ^ n) (c j * f j) := map_sum _ _ _
    _ = ∑ j, c j * ((D : F → F)^[n]) (f j) := by
      apply Finset.sum_congr rfl
      intro j hj
      rw [Module.End.pow_apply]
      exact iterate_const_mul D (c j) (hc j) n (f j)

/-- Each genuine derivative column divided by its original function. -/
def normalizedMatrix (D : Derivation K F F) {n : ℕ} (f : Fin n → F) :
    Matrix (Fin n) (Fin n) F :=
  fun i j => matrix D f i j / f j

/-- Normalization is multiplication by the existing inverse diagonal matrix. -/
theorem normalizedMatrix_eq_mul_diagonal (D : Derivation K F F)
    {n : ℕ} (f : Fin n → F) :
    normalizedMatrix D f = matrix D f * diagonal (fun j => (f j)⁻¹) := by
  ext i j
  simp only [normalizedMatrix, Matrix.mul_diagonal, div_eq_mul_inv]

/-- Exact all-size normalization, including zero entries and the empty family. -/
theorem det_normalizedMatrix (D : Derivation K F F) {n : ℕ} (f : Fin n → F) :
    (normalizedMatrix D f).det = (matrix D f).det * ∏ j, (f j)⁻¹ := by
  rw [normalizedMatrix_eq_mul_diagonal, Matrix.det_mul, Matrix.det_diagonal]

/-- Nonzero ordinary Wronskians and nonzero functions give nonzero normalized cofactors. -/
theorem det_normalizedMatrix_ne_zero (D : Derivation K F F) {n : ℕ} (f : Fin n → F)
    (hf : ∀ j, f j ≠ 0) (hW : (matrix D f).det ≠ 0) :
    (normalizedMatrix D f).det ≠ 0 := by
  rw [det_normalizedMatrix]
  exact mul_ne_zero hW (Finset.prod_ne_zero_iff.mpr fun j hj => inv_ne_zero (hf j))

/-- Exact normalized cofactor ratio under a differential-constant column replacement.
This is the generic determinant comparison used by the N8 circuit argument. -/
theorem det_normalizedMatrix_update (D : Derivation K F F) {n : ℕ}
    (f c : Fin n → F) (g : F) (i : Fin n)
    (hf : ∀ j, f j ≠ 0) (hg : g ≠ 0) (hc : ∀ j, D (c j) = 0)
    (hrel : g = ∑ j, c j * f j) :
    (normalizedMatrix D (Function.update f i g)).det =
      (c i * f i / g) * (normalizedMatrix D f).det := by
  classical
  have hcol : (fun k : Fin n => ((D : F → F)^[k.val]) g / g) =
      (fun k => ∑ j, (c j * f j / g) * normalizedMatrix D f k j) := by
    funext k
    have hder : ((D : F → F)^[k.val]) g =
        ∑ j, c j * ((D : F → F)^[k.val]) (f j) := by
      calc
        ((D : F → F)^[k.val]) g =
            ((D : F → F)^[k.val]) (∑ j, c j * f j) := congrArg _ hrel
        _ = _ := iterate_const_sum D c f hc k.val
    rw [hder, Finset.sum_div]
    apply Finset.sum_congr rfl
    intro j hj
    dsimp only [normalizedMatrix, matrix]
    field_simp [hf j, hg]
    ring
  have hM : normalizedMatrix D (Function.update f i g) =
      (normalizedMatrix D f).updateCol i
        (fun k => ((D : F → F)^[k.val]) g / g) := by
    ext k j
    by_cases hji : j = i
    · subst j
      simp [normalizedMatrix, matrix, Matrix.updateCol_apply]
    · simp [normalizedMatrix, matrix, Matrix.updateCol_apply, hji]
  rw [hM, hcol]
  simpa only [smul_eq_mul] using
    Matrix.det_updateCol_sum (normalizedMatrix D f) i (fun j => c j * f j / g)

/-- Cross-multiplied form of the exact normalized cofactor comparison. -/
theorem det_normalizedMatrix_update_cross (D : Derivation K F F) {n : ℕ}
    (f c : Fin n → F) (g : F) (i : Fin n)
    (hf : ∀ j, f j ≠ 0) (hg : g ≠ 0) (hc : ∀ j, D (c j) = 0)
    (hrel : g = ∑ j, c j * f j) :
    (normalizedMatrix D (Function.update f i g)).det * g =
      c i * (normalizedMatrix D f).det * f i := by
  rw [det_normalizedMatrix_update D f c g i hf hg hc hrel]
  field_simp [hg]
  ring

end DifferentialWronskian

#print axioms DifferentialWronskian.iterate_const_mul
#print axioms DifferentialWronskian.iterate_const_sum
#print axioms DifferentialWronskian.normalizedMatrix_eq_mul_diagonal
#print axioms DifferentialWronskian.det_normalizedMatrix
#print axioms DifferentialWronskian.det_normalizedMatrix_ne_zero
#print axioms DifferentialWronskian.det_normalizedMatrix_update
#print axioms DifferentialWronskian.det_normalizedMatrix_update_cross
