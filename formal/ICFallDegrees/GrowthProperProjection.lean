import ICFallDegrees.GrowthCountingRefinement
import ICFallDegrees.GrowthSliceGridUnit

/-!
Candidate: proper-ideal projection witness.
No local Lean replay is claimed. All source declarations are explicit;
the finite-grid membership argument avoids a new quotient-isomorphism proof.
-/
noncomputable section
namespace ICFallDegrees.GrowthProperProjection

open MvPolynomial FiniteQuotient ChainQuotient ChainClosureBridge
open GrowthReduction GrowthCountingRefinement GrowthCounting BinaryWeight
open ChainTranslation SummandGrowthTransfer
open HigherSummandFunctionField GrowthNonTorsionInfinity GrowthNonTorsionInfinitySecant GrowthSecant
open PrimeM2General (inputs normalized)
open scoped BigOperators

/-- Exact ideal membership for a function vanishing on the generator's root-grid zeros.
The Fermat identity is semantic membership, not a bounded closure derivation. -/
theorem grid_zero_vanishing_mem (p m k : ℕ) [Fact p.Prime]
    (divides : 2^k ∣ p-1) (f g : P (m*k) (ZMod p))
    (vanish : ∀ x : Fin m → ZMod p, (∀ i, x i ^ (2^k) = 1) →
      eval x (expand (ZMod p) m k g) = 0 →
      eval x (expand (ZMod p) m k f) = 0) :
    f ∈ Ideal.span (chainInputs (ZMod p) m k ∪ {g}) := by
  classical
  let I := Ideal.span (chainInputs (ZMod p) m k ∪ {g})
  obtain ⟨ζ, root⟩ := UnitInstance.exists_primitiveRoot_zmod p (2^k) divides
  have hdiff : f - f * g^(p-1) ∈ Ideal.span (chainInputs (ZMod p) m k) := by
    refine (SelectorGrid.grid_mem_closure m k root (f - f * g^(p-1)) ?_).sound
    intro x roots
    rw [map_sub, map_mul, map_pow, ← SelectorGrid.eval_expand m k x f,
      ← SelectorGrid.eval_expand m k x g]
    by_cases hz : eval x (expand (ZMod p) m k g) = 0
    · rw [vanish x roots hz, zero_mul, sub_self]
    · rw [ZMod.pow_card_sub_one_eq_one hz, mul_one, sub_self]
  have hg : g ∈ I := Ideal.subset_span (by simp)
  have hp := (Fact.out : p.Prime).two_le
  have hpow : g^(p-1) ∈ I := by
    have ex : p-1 = (p-2)+1 := by omega
    rw [ex, pow_succ]
    exact I.mul_mem_left _ hg
  have hmul : f * g^(p-1) ∈ I := I.mul_mem_left _ hpow
  have hdiff' : f - f * g^(p-1) ∈ I :=
    (Ideal.span_mono Set.subset_union_left) hdiff
  have h := I.add_mem hdiff' hmul
  simpa only [I, sub_add_cancel] using h

section Lift
variable {K : Type*} [Field K]

/-- Exact no-wrap expansion of an explicit binary representative. -/
theorem expand_binaryLift_box (k : ℕ) (q : Q K)
    (box : ∀ e ∈ q.support, ∀ i, e i < 2^k) :
    expand K 2 k (binaryLift k q) = q := by
  classical
  unfold binaryLift
  rw [map_sum]
  conv_rhs => rw [q.as_sum]
  apply Finset.sum_congr rfl
  intro e he
  have hmod : (fun i : Fin 2 => e i % 2^k) = (fun i => e i) :=
    funext (fun i => Nat.mod_eq_of_lt (box e he i))
  rw [hmod, expand_digits _ (box e he)]
  congr 1
  ext i
  simp [fs_apply]

/-- Sharper support-based degree bound, without charging the absent coordinate. -/
theorem binaryLift_totalDegree_weight (k D : ℕ) (q : Q K)
    (box : ∀ e ∈ q.support, ∀ i, e i < 2^k)
    (weight : ∀ e ∈ q.support, wt (e 0) + wt (e 1) ≤ D) :
    (binaryLift k q).totalDegree ≤ D := by
  classical
  unfold binaryLift
  apply totalDegree_finsetSum_le
  intro e he
  apply (totalDegree_monomial_le _ _).trans
  change (digits k (fun i => e i % 2^k)).degree ≤ D
  have hmod : (fun i : Fin 2 => e i % 2^k) = (fun i => e i) :=
    funext (fun i => Nat.mod_eq_of_lt (box e he i))
  rw [hmod, digits_degree _ (box e he), Fin.sum_univ_two]
  exact weight e he

/-- The first integer with D+1 one-bits is 2^(D+1)-1. -/
theorem wt_lt_all_ones (D n : ℕ) (hn : n < 2^(D+1)-1) : wt n ≤ D := by
  induction D generalizing n with
  | zero =>
    have hz : n = 0 := by norm_num at hn; omega
    subst n
    simp
  | succ D ih =>
    have hp : 0 < 2^(D+1) := Nat.two_pow_pos _
    have hb : n < 2*2^(D+1)-1 := by simpa only [pow_succ, Nat.mul_comm] using hn
    have hr := Nat.mod_lt n (by decide : 0 < 2)
    have he := Nat.mod_add_div n 2
    rw [wt_eq]
    by_cases hlt : n/2 < 2^(D+1)-1
    · have hw := ih (n/2) hlt
      omega
    · have hq : n/2 = 2^(D+1)-1 := by omega
      have hr0 : n%2 = 0 := by omega
      rw [hq, hr0, wt_two_pow_sub_one]
      omega

def projectionProduct (A : Finset K) : Q K :=
  ∏ c ∈ A, (X (0 : Fin 2) - C c)

theorem projectionProduct_degree (A : Finset K) (i : Fin 2) :
    (projectionProduct A).degreeOf i ≤ if i = 0 then A.card else 0 := by
  classical
  have hfactor (c : K) :
      ((X (0 : Fin 2) - C c : Q K)).degreeOf i ≤ if i = 0 then 1 else 0 := by
    apply (degreeOf_sub_le i _ _).trans
    by_cases hi : i = 0 <;> simp [degreeOf_X, degreeOf_C, hi, eq_comm]
  induction A using Finset.induction_on with
  | empty => simp [projectionProduct]
  | @insert c A hc ih =>
    simp only [projectionProduct, Finset.prod_insert hc, Finset.card_insert_of_notMem hc]
    apply (degreeOf_mul_le i _ _).trans
    have ih' : (∏ x ∈ A, (X (0 : Fin 2) - C x : Q K)).degreeOf i ≤
        if i = 0 then A.card else 0 := ih
    have h := hfactor c
    by_cases hi : i = 0 <;> simp only [hi, if_true, if_false] at h ih' ⊢ <;> omega

theorem projectionProduct_vanishing (A : Finset K) (x : Fin 2 → K) (hx : x 0 ∈ A) :
    eval x (projectionProduct A) = 0 := by
  classical
  simp only [projectionProduct, map_prod, map_sub, eval_X, eval_C]
  exact Finset.prod_eq_zero hx (sub_self _)

/-- The projection-product lift is not in the function-field kernel. -/
theorem projectionProduct_outside (a b t Y : K) (A : Finset K) :
    projectionProduct A ∉ sourceKernel a b t Y := by
  classical
  intro h
  rw [sourceKernel, RingHom.mem_ker] at h
  have hfactor (c : K) :
      (aeval (coordinates a b t Y)) (X (0 : Fin 2) - C c : Q K) ≠ 0 := by
    simpa [coordinates, ← constants_eq_algebraMap] using
      sub_ne_zero.mpr (fieldX_ne_constant (shortCurve a b) c)
  have hprod : ∀ B : Finset K,
      (aeval (coordinates a b t Y)) (projectionProduct B) ≠ 0 := by
    intro B
    induction B using Finset.induction_on with
    | empty => simp [projectionProduct]
    | @insert c B hc ih =>
      simp only [projectionProduct, Finset.prod_insert hc, map_mul]
      exact mul_ne_zero (hfactor c) ih
  exact hprod A h

end Lift

/-- Proper-ideal lower bound for the actual normalized input, given a finite
superset of the first-coordinate projection of its root-grid zeros.
No assumption that the ideal equals the whole ring occurs. -/
theorem prime_lfd_gt_of_small_projection (p : ℕ) [Fact p.Prime] (hp : 2 < p)
    (a b t Y : ZMod p) (hΔ : (shortCurve a b).Δ ≠ 0)
    (hR : Y^2 = cubic a b t) (hY : Y ≠ 0) (ht : t ≠ 0)
    (k D : ℕ) (depth : 2 ≤ k) (hD : 1 ≤ D)
    (hlarge : 2*2^k+1 ≤ p) (hk : 13*D+6 ≤ k) (divides : 2^k ∣ p-1)
    (A : Finset (ZMod p)) (hcard : A.card < 2^(D+1)-1)
    (covers : ∀ x : Fin 2 → ZMod p, (∀ i, x i^2^k = 1) →
      eval x (S3poly a b t) = 0 → x 0 ∈ A) :
    ¬ HasLFDBound (Set.range (inputs k depth a b t)) D := by
  classical
  let q := projectionProduct A
  let f := binaryLift k q
  have h0 (e : Fin 2 →₀ ℕ) (he : e ∈ q.support) : e 0 ≤ A.card := by
    have h := projectionProduct_degree A (0 : Fin 2)
    simp only [if_true] at h
    exact degreeOf_le_iff.mp h e he
  have h1 (e : Fin 2 →₀ ℕ) (he : e ∈ q.support) : e 1 = 0 := by
    have h := projectionProduct_degree A (1 : Fin 2)
    have hb : (projectionProduct A).degreeOf 1 ≤ 0 := by simpa using h
    exact Nat.eq_zero_of_le_zero (degreeOf_le_iff.mp hb e he)
  have hpow : 2^(D+1) ≤ 2^k := Nat.pow_le_pow_right (by decide) (by omega)
  have box : ∀ e ∈ q.support, ∀ i, e i < 2^k := by
    intro e he i
    fin_cases i
    · have := h0 e he
      omega
    · rw [h1 e he]
      positivity
  have weight : ∀ e ∈ q.support, wt (e 0) + wt (e 1) ≤ D := by
    intro e he
    rw [h1 e he, wt_zero, add_zero]
    exact wt_lt_all_ones D (e 0) (lt_of_le_of_lt (h0 e he) hcard)
  have hex : expand (ZMod p) 2 k f = q := expand_binaryLift_box k q box
  have hdeg : f.totalDegree ≤ D := binaryLift_totalDegree_weight k D q box weight
  have hmem : f ∈ Ideal.span (chainInputs (ZMod p) 2 k ∪ {normalized k depth a b t}) := by
    apply grid_zero_vanishing_mem p 2 k divides
    intro x roots hz
    rw [expand_normalized] at hz
    rw [hex]
    exact projectionProduct_vanishing A x (covers x roots hz)
  have hinc : chainInputs (ZMod p) 2 k ∪ {normalized k depth a b t} ⊆
      Set.range (inputs k depth a b t) := by
    apply Set.union_subset (chainInputs_two_subset k depth a b t)
    rintro z hz
    rcases Set.mem_singleton_iff.mp hz with rfl
    exact ⟨Fin.last (2*k), by simp only [inputs, Fin.lastCases_last]⟩
  have hmem' := Ideal.span_mono hinc hmem
  apply actual_lfd_gt_of_witness_13 p hp a b t Y hΔ hR hY ht k D depth hD hlarge hk f hmem' hdeg
  have two_ne : (2 : ZMod p) ≠ 0 := by
    intro hz
    exact (Nat.not_dvd_of_pos_of_lt (by decide) hp)
      ((ZMod.natCast_zmod_eq_zero_iff_dvd 2 p).mp hz)
  rw [normalForm_of_reduced (chainInputs (ZMod p) 2 k) (chainInputs_nonzero 2 k)
    (reduced_chain_ideal_trivial 2 k two_ne) (binaryLift_reduced k q), hex]
  exact projectionProduct_outside a b t Y A

end ICFallDegrees.GrowthProperProjection

#print axioms ICFallDegrees.GrowthProperProjection.grid_zero_vanishing_mem
#print axioms ICFallDegrees.GrowthProperProjection.expand_binaryLift_box
#print axioms ICFallDegrees.GrowthProperProjection.binaryLift_totalDegree_weight
#print axioms ICFallDegrees.GrowthProperProjection.wt_lt_all_ones
#print axioms ICFallDegrees.GrowthProperProjection.prime_lfd_gt_of_small_projection
