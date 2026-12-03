import ICFallDegrees.DifferentialWronskianValuation
import Mathlib.Tactic.Linarith

/-!
# Finite-sum bounds for common cofactor pole budgets

The integer exponents use the multiplicative valuation convention:
v(f) = ofAdd(alpha). Product one therefore gives sum alpha = 0, while
a common pole budget is an upper bound on alpha. Actual geometric
support and product formulas are supplied separately by their proved
instances; no geometric model is postulated here.
-/

noncomputable section

open scoped BigOperators
open Multiplicative

namespace ICFallDegrees.FiniteCofactorHeight

variable {ι : Type*}

/-- Two zero-sum exponent families below one budget have this exact pairwise bound. -/
theorem sum_abs_sub_le (T : Finset ι) (α β b : ι → ℤ)
    (hα : ∑ i ∈ T, α i = 0) (hβ : ∑ i ∈ T, β i = 0)
    (hαb : ∀ i ∈ T, α i ≤ b i) (hβb : ∀ i ∈ T, β i ≤ b i) :
    ∑ i ∈ T, |α i - β i| ≤ 2 * ∑ i ∈ T, b i := by
  calc
    _ ≤ ∑ i ∈ T, (2 * b i - α i - β i) := by
      apply Finset.sum_le_sum
      intro i hi
      rw [abs_sub_le_iff]
      constructor <;> linarith [hαb i hi, hβb i hi]
    _ = _ := by
      rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, hα, hβ]
      ring

/-- Distinctness ensures that the selected two summands are counted only once. -/
theorem two_abs_sub_le_sum (T : Finset ι) (α β : ι → ℤ) (p q : ι)
    (hp : p ∈ T) (hq : q ∈ T) (hpq : p ≠ q) :
    |α p - β p| + |α q - β q| ≤ ∑ i ∈ T, |α i - β i| := by
  classical
  have hsub : ({p, q} : Finset ι) ⊆ T := by
    intro i hi
    rcases Finset.mem_insert.mp hi with rfl | hi
    · exact hp
    · exact (Finset.mem_singleton.mp hi) ▸ hq
  have h := Finset.sum_le_sum_of_subset_of_nonneg hsub
    (fun i _ _ => abs_nonneg (α i - β i))
  simpa only [Finset.sum_pair hpq] using h

theorem two_abs_sub_le (T : Finset ι) (α β b : ι → ℤ)
    (hα : ∑ i ∈ T, α i = 0) (hβ : ∑ i ∈ T, β i = 0)
    (hαb : ∀ i ∈ T, α i ≤ b i) (hβb : ∀ i ∈ T, β i ≤ b i)
    (p q : ι) (hp : p ∈ T) (hq : q ∈ T) (hpq : p ≠ q) :
    |α p - β p| + |α q - β q| ≤ 2 * ∑ i ∈ T, b i :=
  (two_abs_sub_le_sum T α β p q hp hq hpq).trans (sum_abs_sub_le T α β b hα hβ hαb hβb)

section SupportBudget

variable [DecidableEq ι]

/-- A constant budget on the common support gives the exact cardinality factor. -/
theorem sum_abs_sub_le_support (T S : Finset ι) (hST : S ⊆ T)
    (α β : ι → ℤ) (n : ℤ)
    (hα : ∑ i ∈ T, α i = 0) (hβ : ∑ i ∈ T, β i = 0)
    (hαb : ∀ i ∈ T, α i ≤ if i ∈ S then n else 0)
    (hβb : ∀ i ∈ T, β i ≤ if i ∈ S then n else 0) :
    ∑ i ∈ T, |α i - β i| ≤ 2 * (S.card : ℤ) * n := by
  have hb : (∑ i ∈ T, if i ∈ S then n else 0) = (S.card : ℤ) * n := by
    rw [Finset.sum_ite_mem, Finset.inter_eq_right.mpr hST]
    simp only [Finset.sum_const, nsmul_eq_mul]
  simpa only [hb, mul_assoc] using
    sum_abs_sub_le T α β (fun i => if i ∈ S then n else 0) hα hβ hαb hβb

theorem two_abs_sub_le_support (T S : Finset ι) (hST : S ⊆ T)
    (α β : ι → ℤ) (n : ℤ)
    (hα : ∑ i ∈ T, α i = 0) (hβ : ∑ i ∈ T, β i = 0)
    (hαb : ∀ i ∈ T, α i ≤ if i ∈ S then n else 0)
    (hβb : ∀ i ∈ T, β i ≤ if i ∈ S then n else 0)
    (p q : ι) (hp : p ∈ T) (hq : q ∈ T) (hpq : p ≠ q) :
    |α p - β p| + |α q - β q| ≤ 2 * (S.card : ℤ) * n :=
  (two_abs_sub_le_sum T α β p q hp hq hpq).trans
    (sum_abs_sub_le_support T S hST α β n hα hβ hαb hβb)

end SupportBudget

/-- The existing exponential-product law converts a concrete finite product into a zero sum. -/
theorem sum_eq_zero_of_prod_exp_eq_one (T : Finset ι) (α : ι → ℤ)
    (hprod : (∏ i ∈ T, (↑(ofAdd (α i)) : ℤₘ₀)) = 1) :
    ∑ i ∈ T, α i = 0 := by
  have h := DifferentialWronskianValuation.prod_exp_eq_exp_sum (fun i : T => α i)
  rw [Finset.prod_coe_sort T (fun i => (↑(ofAdd (α i)) : ℤₘ₀)),
    Finset.sum_coe_sort T α] at h
  have hz : (↑(ofAdd (∑ i ∈ T, α i)) : ℤₘ₀) = 1 := h.symm.trans hprod
  exact ofAdd_eq_one.mp (WithZero.coe_inj.mp hz)

section Valuations

variable {F : Type*} [Field F]

theorem sum_eq_zero_of_valuation_product (T : Finset ι) (v : ι → Valuation F ℤₘ₀)
    (f : F) (α : ι → ℤ) (hα : ∀ i ∈ T, v i f = ↑(ofAdd (α i)))
    (hprod : (∏ i ∈ T, v i f) = 1) : ∑ i ∈ T, α i = 0 := by
  apply sum_eq_zero_of_prod_exp_eq_one T α
  rw [← hprod]
  exact Finset.prod_congr rfl (fun i hi => (hα i hi).symm)

/-- Concrete valuation products and upper bounds supply the arithmetic hypotheses. -/
theorem sum_abs_sub_le_of_valuation_products (T : Finset ι) (v : ι → Valuation F ℤₘ₀)
    (A B : F) (α β b : ι → ℤ)
    (hα : ∀ i ∈ T, v i A = ↑(ofAdd (α i)))
    (hβ : ∀ i ∈ T, v i B = ↑(ofAdd (β i)))
    (hA : (∏ i ∈ T, v i A) = 1) (hB : (∏ i ∈ T, v i B) = 1)
    (hAb : ∀ i ∈ T, v i A ≤ ↑(ofAdd (b i)))
    (hBb : ∀ i ∈ T, v i B ≤ ↑(ofAdd (b i))) :
    ∑ i ∈ T, |α i - β i| ≤ 2 * ∑ i ∈ T, b i := by
  apply sum_abs_sub_le T α β b
    (sum_eq_zero_of_valuation_product T v A α hα hA)
    (sum_eq_zero_of_valuation_product T v B β hβ hB)
  · intro i hi
    exact WithZero.coe_le_coe.mp ((hα i hi) ▸ hAb i hi)
  · intro i hi
    exact WithZero.coe_le_coe.mp ((hβ i hi) ▸ hBb i hi)

theorem two_abs_sub_le_of_valuation_products (T : Finset ι) (v : ι → Valuation F ℤₘ₀)
    (A B : F) (α β b : ι → ℤ)
    (hα : ∀ i ∈ T, v i A = ↑(ofAdd (α i)))
    (hβ : ∀ i ∈ T, v i B = ↑(ofAdd (β i)))
    (hA : (∏ i ∈ T, v i A) = 1) (hB : (∏ i ∈ T, v i B) = 1)
    (hAb : ∀ i ∈ T, v i A ≤ ↑(ofAdd (b i)))
    (hBb : ∀ i ∈ T, v i B ≤ ↑(ofAdd (b i)))
    (p q : ι) (hp : p ∈ T) (hq : q ∈ T) (hpq : p ≠ q) :
    |α p - β p| + |α q - β q| ≤ 2 * ∑ i ∈ T, b i :=
  (two_abs_sub_le_sum T α β p q hp hq hpq).trans
    (sum_abs_sub_le_of_valuation_products T v A B α β b hα hβ hA hB hAb hBb)

/-- No coefficient value is discarded when passing from a cofactor relation to its ratio. -/
theorem cofactor_ratio_value (v : Valuation F ℤₘ₀) (A B r : F) (hB : B ≠ 0)
    (hrel : A = r * B) (α β : ℤ)
    (hα : v A = ↑(ofAdd α)) (hβ : v B = ↑(ofAdd β)) :
    v r = ↑(ofAdd (α - β)) := by
  have hratio : r = A / B := by rw [hrel, mul_div_cancel_right₀ _ hB]
  rw [hratio, Valuation.map_div, hα, hβ, ← WithZero.coe_div, ← ofAdd_sub]

/-- A coefficient-scaled ratio retains the coefficient exponent in the exact integer identity. -/
theorem cofactor_ratio_exponent (v : Valuation F ℤₘ₀) (A B c f g : F) (hB : B ≠ 0)
    (hrel : A = (c * f / g) * B) (α β γ η : ℤ)
    (hα : v A = ↑(ofAdd α)) (hβ : v B = ↑(ofAdd β))
    (hc : v c = ↑(ofAdd γ)) (hfg : v (f / g) = ↑(ofAdd η)) :
    α - β = γ + η := by
  have h := cofactor_ratio_value v A B (c * f / g) hB hrel α β hα hβ
  rw [mul_div_assoc, map_mul, hc, hfg, ← WithZero.coe_mul, ← ofAdd_add] at h
  exact (WithZero.coe_inj.mp h).symm

end Valuations

section ActualCofactor

open DifferentialWronskian

variable {K F : Type*} [CommRing K] [Field F] [Algebra K F]

/-- Direct binding to N32's actual normalized matrices, with the coefficient still explicit. -/
theorem normalized_cofactor_ratio_value (D : Derivation K F F) (v : Valuation F ℤₘ₀)
    {n : ℕ} (f c : Fin n → F) (g : F) (i : Fin n)
    (hf : ∀ j, f j ≠ 0) (hg : g ≠ 0) (hc : ∀ j, D (c j) = 0)
    (hrel : g = ∑ j, c j * f j) (hW : (matrix D f).det ≠ 0)
    (α β : ℤ)
    (hα : v (normalizedMatrix D (Function.update f i g)).det = ↑(ofAdd α))
    (hβ : v (normalizedMatrix D f).det = ↑(ofAdd β)) :
    v (c i * f i / g) = ↑(ofAdd (α - β)) :=
  cofactor_ratio_value v _ _ _ (det_normalizedMatrix_ne_zero D f hf hW)
    (det_normalizedMatrix_update D f c g i hf hg hc hrel) α β hα hβ

end ActualCofactor

end ICFallDegrees.FiniteCofactorHeight

#print axioms ICFallDegrees.FiniteCofactorHeight.sum_abs_sub_le
#print axioms ICFallDegrees.FiniteCofactorHeight.two_abs_sub_le_sum
#print axioms ICFallDegrees.FiniteCofactorHeight.two_abs_sub_le
#print axioms ICFallDegrees.FiniteCofactorHeight.sum_abs_sub_le_support
#print axioms ICFallDegrees.FiniteCofactorHeight.two_abs_sub_le_support
#print axioms ICFallDegrees.FiniteCofactorHeight.sum_eq_zero_of_prod_exp_eq_one
#print axioms ICFallDegrees.FiniteCofactorHeight.sum_eq_zero_of_valuation_product
#print axioms ICFallDegrees.FiniteCofactorHeight.sum_abs_sub_le_of_valuation_products
#print axioms ICFallDegrees.FiniteCofactorHeight.two_abs_sub_le_of_valuation_products
#print axioms ICFallDegrees.FiniteCofactorHeight.cofactor_ratio_value
#print axioms ICFallDegrees.FiniteCofactorHeight.cofactor_ratio_exponent
#print axioms ICFallDegrees.FiniteCofactorHeight.normalized_cofactor_ratio_value
