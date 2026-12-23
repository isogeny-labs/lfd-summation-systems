import ICFallDegrees.SummationPolynomial

/-!
# Coset factor bases for the m-summand selector bound

`thm:selectorm` states its bound for every *coset* base `x_i = c_i u_{i,0}` with `c_i ∈ K^*`,
not only for the subgroup `μ_{2^k}` itself. The chain system is unchanged: the chain variables
`u_{i,j}` are still the `2^k`-th roots of unity, and the coset enters through the generator,
which becomes `S_{m+1}(c_1 x_1, …, c_m x_m, t)`. So the extension is a diagonal scaling of the
generator, and no new closure machinery is needed.

This module defines that scaling (`scale`), computes its coefficients (`coeff_scale`), and
discharges the two hypotheses of `SelectorMBlock.lfd_bound_min` for the scaled generator:

* the exponent bound, because scaling can only shrink the support (`support_scale_subset`);
* the fibre condition, because the fibre polynomials of the scaled generator are
  `q(c_1 α_1, …, c_{m-1} α_{m-1})` composed with `X ↦ c_m X` (`q_scale`), and
  `Summation.q_gen_ne_zero` holds at *every* point, not only on the grid.

The result is `selector_coset_lfd_bound`, with `two_summand_coset` the `m = 2` case, which is
the coset claim of `thm:selector`.
-/

noncomputable section

open MvPolynomial

namespace ICFallDegrees.Coset

variable {K : Type*} [Field K]

/-- The diagonal scaling `x_v ↦ c_v x_v`. -/
def scale {σ : Type*} (c : σ → K) : MvPolynomial σ K →ₐ[K] MvPolynomial σ K :=
  aeval fun v => C (c v) * X v

variable {m : ℕ}

theorem scale_apply (c : Fin m → K) (f : MvPolynomial (Fin m) K) :
    scale c f = ∑ d ∈ f.support, monomial d ((∏ v, c v ^ d v) * coeff d f) := by
  rw [scale, aeval_def, eval₂_eq']
  refine Finset.sum_congr rfl fun d _ => ?_
  rw [monomial_eq, Finsupp.prod_fintype _ _ (fun i => pow_zero _)]
  simp only [mul_pow, Finset.prod_mul_distrib, ← C_pow, ← map_prod, map_mul,
    algebraMap_eq]
  ring

/-- Scaling multiplies the coefficient of `x^e` by `∏ c_v^{e_v}`. -/
theorem coeff_scale (c : Fin m → K) (f : MvPolynomial (Fin m) K) (e : Fin m →₀ ℕ) :
    coeff e (scale c f) = (∏ v, c v ^ e v) * coeff e f := by
  rw [scale_apply, coeff_sum]
  by_cases he : e ∈ f.support
  · rw [Finset.sum_eq_single_of_mem e he fun d _ hne => by rw [coeff_monomial, if_neg hne],
      coeff_monomial, if_pos rfl]
  · rw [not_mem_support_iff.mp he, mul_zero]
    refine Finset.sum_eq_zero fun d hd => ?_
    rw [coeff_monomial, if_neg]
    rintro rfl
    exact he hd

theorem support_scale_subset (c : Fin m → K) (f : MvPolynomial (Fin m) K) :
    (scale c f).support ⊆ f.support := fun e he => by
  rw [mem_support_iff, coeff_scale] at he
  exact mem_support_iff.mpr (right_ne_zero_of_mul he)

/-- The fibre polynomials of a scaled generator: scaling the first `m` variables moves the
point of evaluation, and scaling the last one composes with `X ↦ c_m X`. -/
theorem q_scale (c : Fin (m+1) → K) (S : MvPolynomial (Fin (m+1)) K) (α : Fin m → K) :
    SelectorMBlock.q m (scale c S) α =
      (SelectorMBlock.q m S fun i => c (Fin.castSucc i) * α i).comp
        (Polynomial.C (c (Fin.last m)) * Polynomial.X) := by
  rw [Summation.q_eq_aeval, Summation.q_eq_aeval, scale, ← AlgHom.comp_apply, comp_aeval,
    Polynomial.comp_eq_aeval, ← AlgHom.comp_apply, comp_aeval]
  refine congrArg (fun g' => aeval g' S) (funext fun v => ?_)
  refine Fin.lastCases ?_ (fun i => ?_) v
  · simp [Polynomial.algebraMap_eq]
  · simp [Polynomial.algebraMap_eq, Polynomial.C_mul]

variable (a b t : K)

/-- `thm:selectorm` for a coset factor base: with the same chain system and the generator
`S_{m+1}(c_1 x_1, …, c_m x_m, t)` of a coset base, `m = n+2`,
`LFD ≤ (m-1) k + min(k, m-1) + 1`. -/
theorem selector_coset_lfd_bound (n k : ℕ) (hk : 0 < k) {ζ : K}
    (root : IsPrimitiveRoot ζ (2 ^ k)) (ns : 4 * a ^ 3 + 27 * b ^ 2 ≠ 0)
    (c : Fin (n+2) → K) (hc : ∀ v, c v ≠ 0) :
    HasLFDBound (ChainQuotient.chainInputs K (n+2) k ∪
      {CarryAllM.lift (n+2) k (scale c (Summation.gen a b t n))})
      ((n+1) * k + min k (n+1) + 1) :=
  SelectorMBlock.lfd_bound_min (n+1) k (Nat.succ_pos n) hk root (scale c (Summation.gen a b t n))
    (fun e he i => Summation.gen_exponent_le a b t n e (support_scale_subset c _ he) i)
    (fun α _ => by
      rw [q_scale, Ne, Polynomial.comp_C_mul_X_eq_zero_iff
        (mem_nonZeroDivisors_of_ne_zero (hc (Fin.last (n+1))))]
      exact Summation.q_gen_ne_zero a b t (SelectorFibre.two_ne_zero_of_root hk root) ns n _)

/-- The two-summand case: the coset claim of `thm:selector`, `LFD ≤ k+2`. -/
theorem two_summand_coset (k : ℕ) (hk : 0 < k) {ζ : K} (root : IsPrimitiveRoot ζ (2 ^ k))
    (ns : 4 * a ^ 3 + 27 * b ^ 2 ≠ 0) (c : Fin 2 → K) (hc : ∀ v, c v ≠ 0) :
    HasLFDBound (ChainQuotient.chainInputs K 2 k ∪
      {CarryAllM.lift 2 k (scale c (Summation.gen a b t 0))}) (k + 2) := by
  have h := selector_coset_lfd_bound a b t 0 k hk root ns c hc
  simpa [min_eq_right (show 1 ≤ k by omega)] using h

/-- Prime-field entry point for a coset base with `k ≥ m - 1`: `LFD ≤ (m-1) k + (m-1) + 1`. -/
theorem selector_coset_prime_field (p : ℕ) [Fact p.Prime] (n k : ℕ) (hk : n + 1 ≤ k)
    (root : 2 ^ k ∣ p - 1) (a b t : ZMod p) (ns : 4 * a ^ 3 + 27 * b ^ 2 ≠ 0)
    (c : Fin (n+2) → ZMod p) (hc : ∀ v, c v ≠ 0) :
    HasLFDBound (ChainQuotient.chainInputs (ZMod p) (n+2) k ∪
      {CarryAllM.lift (n+2) k (scale c (Summation.gen a b t n))}) ((n+1) * k + (n+1) + 1) := by
  obtain ⟨ζ, hζ⟩ := SelectorBound.exists_primitiveRoot_zmod p k root
  have h := selector_coset_lfd_bound a b t n k (by omega) hζ ns c hc
  rwa [min_eq_right hk] at h

end ICFallDegrees.Coset

end

/-! Audit: the coset extension rests on no axiom beyond the three of classical logic.
The `#print axioms` lines are kept here instead. -/
#print axioms ICFallDegrees.Coset.coeff_scale
#print axioms ICFallDegrees.Coset.q_scale
#print axioms ICFallDegrees.Coset.selector_coset_lfd_bound
#print axioms ICFallDegrees.Coset.two_summand_coset
#print axioms ICFallDegrees.Coset.selector_coset_prime_field
