import ICFallDegrees.CarryAllM
import ICFallDegrees.ChainClosureBridge
import ICFallDegrees.SelectorFibre

noncomputable section

/-!
# Block-capped products through the lift

The selector bound for `m` summands (`paper/curve-lfd-bounds.tex`, Theorem `thm:selectorm`,
Lemma `lem:blockprod`) multiplies the generator by the selectors of `m - 1` blocks, one
chain variable at a time, reducing modulo the chains after each step. Here that product is
followed through `CarryAllM.lift`, the chain normal form of a polynomial in the summand
coordinates:

* `nf_X_mul_lift`: the chain normal form of `u_{i,j} · lift S` is `lift (x_i^(2^j) · S)`;
* `lift_totalDegree_le_sum`: the degree of a lift is at most the sum of per-block digit
  weight bounds;
* `quot_lift_factor`, `quot_lift_block`, `quot_lift_selected`: multiplying a lift in the
  quotient closure by one factor `1 + c x_i^(2^j)`, by the whole selector `sel` of a block,
  and by the selectors of all `n` blocks other than the last, stays in the quotient closure
  at the budget `n*k + d + 1`, where `d ≤ k` bounds the digit weight of every block of `S`:
  the selected blocks never exceed weight `k`, the last block keeps weight `d`, so every
  intermediate normal form has degree at most `n*k + d`;
* `mk_lift_selected_mul`: modulo the chains, the lift of `(∏ sel) · S` is the product of the
  chain selectors `SelectorFibre.E` with `lift S`.
-/

namespace ICFallDegrees.SelectorLift

open MvPolynomial FiniteQuotient ChainQuotient CarryAllM ChainClosureBridge SelectorFibre

variable {K : Type*} [Field K]

/-! ## The lift is linear -/

theorem lift_eq_mapDomain (m k : ℕ) (p : Z m K) :
    lift m k p = Finsupp.mapDomain (maskExp m k) p := by
  unfold lift Finsupp.mapDomain Finsupp.sum
  apply Finset.sum_congr rfl
  intro e _
  show (monomial (maskExp m k e)) (coeff e p) = Finsupp.single (maskExp m k e) (coeff e p)
  rw [single_eq_monomial]

theorem lift_add (m k : ℕ) (p q : Z m K) : lift m k (p + q) = lift m k p + lift m k q := by
  rw [lift_eq_mapDomain, lift_eq_mapDomain, lift_eq_mapDomain, Finsupp.mapDomain_add]

theorem lift_smul (m k : ℕ) (c : K) (p : Z m K) : lift m k (c • p) = c • lift m k p := by
  rw [lift_eq_mapDomain, lift_eq_mapDomain, Finsupp.mapDomain_smul]

theorem lift_C_mul (m k : ℕ) (c : K) (p : Z m K) : lift m k (C c * p) = C c * lift m k p := by
  rw [← smul_eq_C_mul, lift_smul, smul_eq_C_mul]

/-! ## Chain normal form of a chain variable times a lift -/

theorem toChain_X (m k : ℕ) (hk : 0 < k) (i : Fin m) :
    toChain (K := K) m k hk (X i) = X (var m k i ⟨0, hk⟩) := rename_X _ _

theorem toChain_C (m k : ℕ) (hk : 0 < k) (c : K) : toChain m k hk (C c) = C c := rename_C _ _

/-- The class of `u_{i,0}^(2^j)` is the class of `u_{i,j}`. -/
theorem mk_X_pow (m k : ℕ) (hk : 0 < k) (i : Fin m) (j : Fin k) :
    (Ideal.Quotient.mk (Ideal.span (chainInputs K m k)) (X (var m k i ⟨0, hk⟩)))^(2^(j : ℕ)) =
      Ideal.Quotient.mk (Ideal.span (chainInputs K m k)) (X (var m k i j)) := by
  have c0 : chainClass (K := K) m k i 0 =
      Ideal.Quotient.mk (Ideal.span (chainInputs K m k)) (X (var m k i ⟨0, hk⟩)) := by
    unfold chainClass
    rw [dif_pos hk]
  have cj : chainClass (K := K) m k i j =
      Ideal.Quotient.mk (Ideal.span (chainInputs K m k)) (X (var m k i j)) := by
    unfold chainClass
    rw [dif_pos j.isLt]
  have hpow := chainClass_pow (K := K) m k i j j.isLt
  rw [c0, cj] at hpow
  exact hpow

/-- `u_{i,j} · lift S ≡ lift (x_i^(2^j) · S)` modulo the chains, and the right side is
reduced, so it is the chain normal form of the left side. -/
theorem nf_X_mul_lift (m k : ℕ) (hk : 0 < k) (two_ne : (2 : K) ≠ 0) (i : Fin m) (j : Fin k)
    (S : Z m K) :
    normalForm (chainInputs K m k) (chainInputs_nonzero m k) (X (var m k i j) * lift m k S) =
      lift m k (X i ^ (2^(j : ℕ)) * S) := by
  apply normalForm_eq_of _ _ (reduced_chain_ideal_trivial m k two_ne) (lift_reduced m k _)
  rw [← Ideal.Quotient.eq]
  have h1 := Ideal.Quotient.eq.mpr (lift_congr (K := K) m k hk S)
  have h2 := Ideal.Quotient.eq.mpr (lift_congr (K := K) m k hk (X i ^ (2^(j : ℕ)) * S))
  rw [map_mul, h1, h2, map_mul, map_pow, toChain_X, map_mul, map_pow, mk_X_pow]

/-- The degree of a lift is at most the sum of per-block digit weight bounds. -/
theorem lift_totalDegree_le_sum (m k : ℕ) (S : Z m K) (b : Fin m → ℕ)
    (hb : ∀ e ∈ S.support, ∀ i, weight k (e i) ≤ b i) :
    (lift m k S).totalDegree ≤ ∑ i, b i := by
  unfold lift
  apply (totalDegree_finset_sum _ _).trans
  apply Finset.sup_le
  intro e he
  apply (totalDegree_monomial_le _ _).trans
  have key : ((maskExp m k e).sum fun _ => id) = ∑ i : Fin m, weight k (e i) :=
    maskExp_sum m k e
  rw [key]
  exact Finset.sum_le_sum (fun i _ => hb e he i)

/-! ## One factor, one block, all selected blocks -/

section Quot

variable (m k : ℕ) (R : Set (P (m*k) K)) (D : ℕ)

/-- Multiplying by `1 + c x_i^(2^j)` keeps the block weights of every block other than `i`
and keeps block `i` at most `k`. -/
theorem support_weight_factor (i : Fin m) (j : Fin k) (c : K) (S : Z m K) (b : Fin m → ℕ)
    (hb : ∀ e ∈ S.support, ∀ i', weight k (e i') ≤ b i') (hbi : k ≤ b i) :
    ∀ e ∈ ((1 + C c * X i ^ (2^(j : ℕ))) * S).support, ∀ i', weight k (e i') ≤ b i' := by
  classical
  intro e he i'
  rw [add_mul, one_mul] at he
  rcases Finset.mem_union.mp (support_add he) with h | h
  · exact hb e h i'
  · rw [C_mul_X_pow_eq_monomial, mem_support_iff, coeff_monomial_mul'] at h
    split_ifs at h with hle
    · have hmem : e - Finsupp.single i (2^(j : ℕ)) ∈ S.support := by
        rw [mem_support_iff]
        intro h0
        rw [h0, mul_zero] at h
        exact h rfl
      have hb' := hb _ hmem i'
      by_cases hii : i' = i
      · subst hii
        exact (weight_le k _).trans hbi
      · have : e i' = (e - Finsupp.single i (2^(j : ℕ)) : Fin m →₀ ℕ) i' := by
          rw [Finsupp.tsub_apply, Finsupp.single_eq_of_ne (fun h => hii h.symm), tsub_zero]
        rw [this]
        exact hb'
    · exact absurd rfl h

/-- One factor of a selector: the lift stays in the quotient closure when its degree is
below the budget. -/
theorem quot_lift_factor (hk : 0 < k) (two_ne : (2 : K) ≠ 0) (i : Fin m) (j : Fin k) (c : K)
    (S : Z m K)
    (hS : InQuotClosure (chainInputs K m k) (chainInputs_nonzero m k) (chainInputs K m k ∪ R) D
      (lift m k S))
    (hdeg : (lift m k S).totalDegree < D) :
    InQuotClosure (chainInputs K m k) (chainInputs_nonzero m k) (chainInputs K m k ∪ R) D
      (lift m k ((1 + C c * X i ^ (2^(j : ℕ))) * S)) := by
  have e : lift m k ((1 + C c * X i ^ (2^(j : ℕ))) * S) =
      lift m k S + c • lift m k (X i ^ (2^(j : ℕ)) * S) := by
    rw [add_mul, one_mul, mul_assoc, lift_add, lift_C_mul, smul_eq_C_mul]
  rw [e, ← nf_X_mul_lift m k hk two_ne i j S]
  exact hS.add (InQuotClosure.smul c (InQuotClosure.mul (var m k i j) hS hdeg))

/-- The selector of the value `α` of block `i`, in the summand coordinates. -/
def sel (i : Fin m) (α : K) : Z m K :=
  C (((2 : K)^k)⁻¹) * ∏ j : Fin k, (1 + C ((α⁻¹)^2^(j : ℕ)) * X i ^ (2^(j : ℕ)))

/-- Modulo the chains, the chain substitution of `sel` is the chain selector `E`. -/
theorem mk_toChain_sel (hk : 0 < k) (i : Fin m) (α : K) :
    Ideal.Quotient.mk (Ideal.span (chainInputs K m k)) (toChain m k hk (sel m k i α)) =
      Ideal.Quotient.mk (Ideal.span (chainInputs K m k)) (E m k i α) := by
  unfold sel E
  simp only [map_mul, map_prod]
  rw [toChain_C]
  congr 1
  apply Finset.prod_congr rfl
  intro j _
  have hT : toChain m k hk (1 + C ((α⁻¹)^2^(j : ℕ)) * X i ^ (2^(j : ℕ))) =
      1 + C ((α⁻¹)^2^(j : ℕ)) * X (var m k i ⟨0, hk⟩) ^ (2^(j : ℕ)) := by
    unfold toChain
    simp only [map_add, map_one, map_mul, map_pow, rename_C, rename_X]
  rw [hT, map_add, map_add, map_mul, map_mul,
    map_pow (Ideal.Quotient.mk (Ideal.span (chainInputs K m k))) (X (var m k i ⟨0, hk⟩)),
    mk_X_pow]

/-- A whole block: multiplying the lift of `S` by the selector of block `i` stays in the
quotient closure when `b i = k` and the block bounds sum to less than the budget. -/
theorem quot_lift_block (hk : 0 < k) (two_ne : (2 : K) ≠ 0) (i : Fin m) (α : K) (S : Z m K)
    (b : Fin m → ℕ) (hb : ∀ e ∈ S.support, ∀ i', weight k (e i') ≤ b i') (hbi : b i = k)
    (hsum : ∑ i', b i' < D)
    (hS : InQuotClosure (chainInputs K m k) (chainInputs_nonzero m k) (chainInputs K m k ∪ R) D
      (lift m k S)) :
    InQuotClosure (chainInputs K m k) (chainInputs_nonzero m k) (chainInputs K m k ∪ R) D
      (lift m k (sel m k i α * S)) ∧
      ∀ e ∈ (sel m k i α * S).support, ∀ i', weight k (e i') ≤ b i' := by
  have hbi' : k ≤ b i := hbi.ge
  set f : ℕ → Z m K := fun j => 1 + C ((α⁻¹)^2^j) * X i ^ (2^j) with hf
  have main : ∀ t ≤ k,
      InQuotClosure (chainInputs K m k) (chainInputs_nonzero m k) (chainInputs K m k ∪ R) D
        (lift m k ((∏ j ∈ Finset.range t, f j) * S)) ∧
      ∀ e ∈ ((∏ j ∈ Finset.range t, f j) * S).support, ∀ i', weight k (e i') ≤ b i' := by
    intro t
    induction t with
    | zero =>
        intro _
        rw [Finset.range_zero, Finset.prod_empty, one_mul]
        exact ⟨hS, hb⟩
    | succ t ih =>
        intro ht
        obtain ⟨ih1, ih2⟩ := ih (by omega)
        have e : (∏ j ∈ Finset.range (t+1), f j) * S = f t * ((∏ j ∈ Finset.range t, f j) * S) := by
          rw [Finset.prod_range_succ]
          ring
        rw [e]
        have hdeg : (lift m k ((∏ j ∈ Finset.range t, f j) * S)).totalDegree < D :=
          lt_of_le_of_lt (lift_totalDegree_le_sum m k _ b ih2) hsum
        exact ⟨quot_lift_factor m k R D hk two_ne i ⟨t, by omega⟩ _ _ ih1 hdeg,
          support_weight_factor m k i ⟨t, by omega⟩ _ _ b ih2 hbi'⟩
  obtain ⟨h1, h2⟩ := main k le_rfl
  have hsel : sel m k i α = C (((2 : K)^k)⁻¹) * ∏ j : Fin k, f j := rfl
  have hsel' : sel m k i α * S = C (((2 : K)^k)⁻¹) * ((∏ j ∈ Finset.range k, f j) * S) := by
    rw [hsel, Fin.prod_univ_eq_prod_range f k, mul_assoc]
  rw [hsel']
  refine ⟨?_, ?_⟩
  · rw [lift_C_mul, ← smul_eq_C_mul]
    exact InQuotClosure.smul _ h1
  · intro e he i'
    rw [← smul_eq_C_mul] at he
    exact h2 e (support_smul he) i'

end Quot

section Selected

variable (n k : ℕ) (R : Set (P ((n+1)*k) K)) (d : ℕ)

/-- The product of the selectors of the first `n` blocks at the values `α`. -/
def selected (α : Fin n → K) : Z (n+1) K :=
  ∏ i : Fin n, sel (n+1) k (Fin.castSucc i) (α i)

/-- The product of the chain selectors of the first `n` blocks at the values `α`. -/
def chainSelected (α : Fin n → K) : P ((n+1)*k) K :=
  ∏ i : Fin n, E (n+1) k (Fin.castSucc i) (α i)

/-- The block bounds `k` on the selected blocks and `d` on the last. -/
def bound : Fin (n+1) → ℕ := Fin.snoc (fun _ : Fin n => k) d

theorem bound_castSucc (i : Fin n) : bound n k d (Fin.castSucc i) = k := Fin.snoc_castSucc _ _ _

theorem bound_last : bound n k d (Fin.last n) = d := Fin.snoc_last _ _

theorem sum_bound : ∑ i, bound n k d i = n*k + d := by
  rw [Fin.sum_univ_castSucc]
  simp only [bound_castSucc, bound_last, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    smul_eq_mul]

/-- All selected blocks (Lemma `lem:blockprod`): if every block weight of `S` is at most
`d ≤ k`, the lift of `selected α * S` is in the quotient closure at `n*k + d + 1`, with
block weights at most `k` on the selected blocks and `d` on the last. -/
theorem quot_lift_selected (hk : 0 < k) (two_ne : (2 : K) ≠ 0) (hdk : d ≤ k) (α : Fin n → K)
    (S : Z (n+1) K) (hS : ∀ e ∈ S.support, ∀ i, weight k (e i) ≤ d)
    (hmem : InQuotClosure (chainInputs K (n+1) k) (chainInputs_nonzero (n+1) k)
      (chainInputs K (n+1) k ∪ R) (n*k + d + 1) (lift (n+1) k S)) :
    InQuotClosure (chainInputs K (n+1) k) (chainInputs_nonzero (n+1) k)
      (chainInputs K (n+1) k ∪ R) (n*k + d + 1) (lift (n+1) k (selected n k α * S)) ∧
      ∀ e ∈ (selected n k α * S).support,
        (∀ i : Fin n, weight k (e (Fin.castSucc i)) ≤ k) ∧ weight k (e (Fin.last n)) ≤ d := by
  classical
  have hsum : ∑ i, bound n k d i < n*k + d + 1 := by rw [sum_bound]; omega
  have main : ∀ s : Finset (Fin n),
      InQuotClosure (chainInputs K (n+1) k) (chainInputs_nonzero (n+1) k)
        (chainInputs K (n+1) k ∪ R) (n*k + d + 1)
        (lift (n+1) k ((∏ i ∈ s, sel (n+1) k (Fin.castSucc i) (α i)) * S)) ∧
      ∀ e ∈ ((∏ i ∈ s, sel (n+1) k (Fin.castSucc i) (α i)) * S).support, ∀ i',
        weight k (e i') ≤ bound n k d i' := by
    intro s
    induction s using Finset.induction_on with
    | empty =>
        rw [Finset.prod_empty, one_mul]
        refine ⟨hmem, ?_⟩
        intro e he i'
        refine Fin.lastCases ?_ (fun i => ?_) i'
        · rw [bound_last]; exact hS e he _
        · rw [bound_castSucc]; exact (hS e he _).trans hdk
    | @insert i s hi ih =>
        obtain ⟨ih1, ih2⟩ := ih
        rw [Finset.prod_insert hi, mul_assoc]
        exact quot_lift_block (n+1) k R (n*k + d + 1) hk two_ne (Fin.castSucc i) (α i) _
          (bound n k d) ih2 (bound_castSucc n k d i) hsum ih1
  obtain ⟨h1, h2⟩ := main Finset.univ
  refine ⟨h1, ?_⟩
  intro e he
  refine ⟨fun i => ?_, ?_⟩
  · have := h2 e he (Fin.castSucc i)
    rwa [bound_castSucc] at this
  · have := h2 e he (Fin.last n)
    rwa [bound_last] at this

/-- Modulo the chains, the lift of `selected α * S` is `chainSelected α * lift S`. -/
theorem mk_lift_selected_mul (hk : 0 < k) (α : Fin n → K) (S : Z (n+1) K) :
    Ideal.Quotient.mk (Ideal.span (chainInputs K (n+1) k))
        (lift (n+1) k (selected n k α * S)) =
      Ideal.Quotient.mk (Ideal.span (chainInputs K (n+1) k))
        (chainSelected n k α * lift (n+1) k S) := by
  have hS := Ideal.Quotient.eq.mpr (lift_congr (K := K) (n+1) k hk S)
  have hT := Ideal.Quotient.eq.mpr (lift_congr (K := K) (n+1) k hk (selected n k α * S))
  rw [hT, map_mul, map_mul, map_mul, hS]
  congr 1
  unfold selected chainSelected
  rw [map_prod, map_prod, map_prod]
  apply Finset.prod_congr rfl
  intro i _
  exact mk_toChain_sel (n+1) k hk _ _

end Selected

end ICFallDegrees.SelectorLift

/-
Like `ChainMonomialDegree`, this module is deliberately not in the root import or
`Audit.lean`: adding it would change the digest pinned in
`experiments/ic-lean/verification.json`. The `#print axioms` lines are kept here instead.
-/
#print axioms ICFallDegrees.SelectorLift.nf_X_mul_lift
#print axioms ICFallDegrees.SelectorLift.quot_lift_selected
#print axioms ICFallDegrees.SelectorLift.mk_lift_selected_mul
