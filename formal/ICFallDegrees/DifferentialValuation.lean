import Mathlib.RingTheory.Derivation.Basic
import Mathlib.RingTheory.Valuation.Discrete.Basic
import Mathlib.RingTheory.Valuation.Integers

/-!
# Local differential valuation estimates

A derivation preserving a normalized discrete valuation ring increases pole
order by at most one. Its iterates on a valuation unit remain integral. The
regularity and actual uniformizer are explicit hypotheses; no curve-specific
regularity or global product formula is supplied here.
-/

noncomputable section

namespace DifferentialValuation

open Multiplicative

variable {K F : Type*} [CommRing K] [Field F] [Algebra K F]

section ArbitraryValueGroup

variable {Γ₀ : Type*} [LinearOrderedCommGroupWithZero Γ₀]

/-- The integer coefficient in the zpow derivative has valuation at most one. -/
theorem derivation_zpow_le (D : Derivation K F F) (v : Valuation F Γ₀)
    (π : F) (hπ : v (D π) ≤ 1) (n : ℤ) :
    v (D (π^n)) ≤ (v π)^(n-1) := by
  have hn : v (n : F) ≤ 1 := intCast_mem v.integer n
  calc
    v (D (π^n)) = v (n : F) * ((v π)^(n-1) * v (D π)) := by
      simp only [D.leibniz_zpow, smul_eq_mul, zsmul_eq_mul, map_mul, map_zpow₀, mul_assoc]
    _ ≤ 1 * ((v π)^(n-1) * 1) := mul_le_mul' hn (mul_le_mul' le_rfl hπ)
    _ = (v π)^(n-1) := by simp

/-- Valuation-ring preservation persists under every derivative iterate. -/
theorem iterate_le_one (D : Derivation K F F) (v : Valuation F Γ₀)
    (hregular : ∀ f : F, v f ≤ 1 → v (D f) ≤ 1)
    (f : F) (hf : v f ≤ 1) (n : ℕ) :
    v (((D : F → F)^[n]) f) ≤ 1 := by
  induction n with
  | zero => exact hf
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    exact hregular _ ih

/-- Normalized derivative entries of a valuation unit have no poles. -/
theorem normalized_iterate_le_one (D : Derivation K F F) (v : Valuation F Γ₀)
    (hregular : ∀ f : F, v f ≤ 1 → v (D f) ≤ 1)
    (f : F) (hf : v f = 1) (n : ℕ) :
    v ((((D : F → F)^[n]) f) / f) ≤ 1 := by
  rw [v.map_div, hf, div_one]
  exact iterate_le_one D v hregular f hf.le n

end ArbitraryValueGroup

section Discrete

variable (v : Valuation F ℤₘ₀)

/-- An actual normalized uniformizer gives the integer-power factorization in the field. -/
theorem exists_unit_mul_zpow (π : F) (hπ : v π = ↑(ofAdd (-1 : ℤ)))
    (f : F) (hf : f ≠ 0) :
    ∃ u : F, ∃ n : ℤ, v u = 1 ∧ f = u * π^n := by
  have hπ0 : π ≠ 0 := by
    apply v.ne_zero_iff.mp
    rw [hπ]
    exact WithZero.coe_ne_zero
  obtain ⟨g, hg⟩ := WithZero.ne_zero_iff_exists.mp (v.ne_zero_iff.mpr hf)
  have hvpow : v (π^(-g.toAdd)) = v f := by
    rw [← hg]
    simp [hπ, ← WithZero.ofAdd_zpow]
  refine ⟨f / π^(-g.toAdd), -g.toAdd, ?_, ?_⟩
  · rw [v.map_div, hvpow, div_self (v.ne_zero_iff.mpr hf)]
  · exact (div_mul_cancel₀ f (zpow_ne_zero _ hπ0)).symm

/-- A derivation preserving the normalized discrete valuation ring loses at most one order. -/
theorem derivation_le (D : Derivation K F F)
    (hregular : ∀ f : F, v f ≤ 1 → v (D f) ≤ 1)
    (π : F) (hπ : v π = ↑(ofAdd (-1 : ℤ))) (f : F) :
    v (D f) ≤ ↑(ofAdd (1 : ℤ)) * v f := by
  by_cases hf : f = 0
  · simp [hf]
  have hπv0 : v π ≠ 0 := by rw [hπ]; exact WithZero.coe_ne_zero
  have hπle : v π ≤ 1 := by
    rw [hπ, WithZero.coe_le_one]
    change (-1 : ℤ) ≤ 0
    omega
  have hscale : (1 : ℤₘ₀) ≤ ↑(ofAdd (1 : ℤ)) := by
    rw [WithZero.one_le_coe]
    change (0 : ℤ) ≤ 1
    omega
  have hinv : (v π)⁻¹ = (↑(ofAdd (1 : ℤ)) : ℤₘ₀) := by
    rw [hπ, ← WithZero.coe_inv, ← ofAdd_neg]
    norm_num
  obtain ⟨u, n, hu, rfl⟩ := exists_unit_mul_zpow v π hπ f hf
  have hpower : v (D (π^n)) ≤ ↑(ofAdd (1 : ℤ)) * (v π)^n := by
    apply (derivation_zpow_le D v π (hregular π hπle) n).trans_eq
    rw [zpow_sub₀ hπv0, zpow_one, div_eq_mul_inv, hinv, mul_comm]
  have hunit : (v π)^n * v (D u) ≤ ↑(ofAdd (1 : ℤ)) * (v π)^n := by
    calc
      (v π)^n * v (D u) ≤ (v π)^n * 1 := mul_le_mul_left' (hregular u hu.le) _
      _ = 1 * (v π)^n := by simp
      _ ≤ ↑(ofAdd (1 : ℤ)) * (v π)^n := mul_le_mul_right' hscale _
  rw [D.leibniz, smul_eq_mul, smul_eq_mul]
  apply (v.map_add _ _).trans (max_le ?_ ?_)
  · simpa only [map_mul, map_zpow₀, hu, one_mul] using hpower
  · simpa only [map_mul, map_zpow₀, hu, one_mul] using hunit

theorem iterate_le (D : Derivation K F F)
    (hregular : ∀ f : F, v f ≤ 1 → v (D f) ≤ 1)
    (π : F) (hπ : v π = ↑(ofAdd (-1 : ℤ))) (f : F) (n : ℕ) :
    v (((D : F → F)^[n]) f) ≤ ↑(ofAdd (n : ℤ)) * v f := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    have hfactor : (↑(ofAdd (1 : ℤ)) : ℤₘ₀) * ↑(ofAdd (n : ℤ)) =
        ↑(ofAdd ((n+1 : ℕ) : ℤ)) := by
      norm_num [← WithZero.coe_mul, ← ofAdd_add, Nat.cast_add, add_comm]
    calc
      v (D (((D : F → F)^[n]) f)) ≤ ↑(ofAdd (1 : ℤ)) *
          v (((D : F → F)^[n]) f) := derivation_le v D hregular π hπ _
      _ ≤ ↑(ofAdd (1 : ℤ)) * (↑(ofAdd (n : ℤ)) * v f) := mul_le_mul_left' ih _
      _ = ↑(ofAdd ((n+1 : ℕ) : ℤ)) * v f := by rw [← mul_assoc, hfactor]

/-- The normalized i-th derivative has local pole order at most i. -/
theorem normalized_iterate_le (D : Derivation K F F)
    (hregular : ∀ f : F, v f ≤ 1 → v (D f) ≤ 1)
    (π : F) (hπ : v π = ↑(ofAdd (-1 : ℤ))) (f : F) (n : ℕ) :
    v ((((D : F → F)^[n]) f) / f) ≤ ↑(ofAdd (n : ℤ)) := by
  by_cases hf : f = 0
  · simp [hf]
  rw [v.map_div, div_le_iff₀ (v.pos_iff.mpr hf)]
  exact iterate_le v D hregular π hπ f n

end Discrete

end DifferentialValuation

#print axioms DifferentialValuation.derivation_zpow_le
#print axioms DifferentialValuation.iterate_le_one
#print axioms DifferentialValuation.normalized_iterate_le_one
#print axioms DifferentialValuation.exists_unit_mul_zpow
#print axioms DifferentialValuation.derivation_le
#print axioms DifferentialValuation.iterate_le
#print axioms DifferentialValuation.normalized_iterate_le
