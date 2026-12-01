import ICFallDegrees.GrowthSlice
import ICFallDegrees.UnitInstance
import Mathlib.FieldTheory.Finite.Basic

/-! Local proof candidate only. No elaboration or kernel receipt in this environment.
The reduced-grid separation argument adapts ChainQuotient.reduced_chain_ideal_trivial
using the already available binary expansion and grid interpolation theorems. -/
noncomputable section
namespace ICFallDegrees.GrowthSliceGridUnit
open MvPolynomial FiniteQuotient ChainQuotient ChainClosureBridge
open scoped BigOperators
variable {K : Type*} [Field K]

/-- Reduced chain representatives are determined by their raw-grid values. -/
theorem reduced_eq_zero_of_grid (m k : ℕ) (S : Finset K)
    (cardS : S.card = 2^k) (f : P (m*k) K)
    (red : f ∈ reducedSpace (chainInputs K m k))
    (vanish : ∀ x : Fin m → K, (∀ i, x i ∈ S) → eval x (expand K m k f) = 0) :
    f = 0 := by
  classical
  have multilinear : ∀ e ∈ f.support, ∀ v, e v ≤ 1 :=
    fun e he v => standard_le_one m k e (red e he) v
  have expansion : expand K m k f =
      ∑ e ∈ f.support, monomial (bitExp e) (coeff e f) := by
    conv_lhs => rw [f.as_sum]
    rw [map_sum]
    apply Finset.sum_congr rfl
    intro e _
    exact expand_monomial m k e (coeff e f)
  have degree : ∀ i, (expand K m k f).degreeOf i < S.card := by
    intro i
    rw [cardS, degreeOf_lt_iff (by positivity)]
    intro d hd
    rw [expansion] at hd
    obtain ⟨e,he,hd⟩ := Finset.mem_biUnion.mp (support_sum hd)
    have single := support_monomial_subset hd
    rw [Finset.mem_singleton] at single
    rw [single]
    exact bitExp_lt e (multilinear e he) i
  have zero : expand K m k f = 0 :=
    eq_zero_of_eval_zero_at_prod_finset (expand K m k f) (fun _ => S) degree vanish
  by_contra nonzero
  have nonempty : f.support.Nonempty :=
    Finset.nonempty_iff_ne_empty.mpr (fun h => nonzero (support_eq_empty.mp h))
  obtain ⟨e₀,he₀⟩ := nonempty
  have coefficient := congrArg (coeff (bitExp e₀)) zero
  rw [expansion, coeff_sum, coeff_zero] at coefficient
  simp only [coeff_monomial] at coefficient
  rw [Finset.sum_eq_single e₀] at coefficient
  · rw [if_pos rfl] at coefficient
    exact (mem_support_iff.mp he₀) coefficient
  · intro e he hne
    rw [if_neg]
    intro heq
    exact hne (bitExp_injective e e₀ (multilinear e he) (multilinear e₀ he₀) heq)
  · intro h
    exact absurd he₀ h

/-- Normal-form reduction preserves values at the genuine subgroup grid. -/
theorem eval_expand_normalForm (m k : ℕ) (x : Fin m → K)
    (roots : ∀ i, x i ^ (2^k) = 1) (f : P (m*k) K) :
    eval x (expand K m k (normalForm (chainInputs K m k)
      (chainInputs_nonzero m k) f)) = eval x (expand K m k f) := by
  classical
  have le : Ideal.span (chainInputs K m k) ≤
      RingHom.ker ((eval x).comp (expand K m k).toRingHom) := by
    apply Ideal.span_le.mpr
    rintro g ⟨v,rfl⟩
    rw [SetLike.mem_coe, RingHom.mem_ker, RingHom.comp_apply]
    simp only [AlgHom.toRingHom_eq_coe, RingHom.coe_coe, expand_chainPolynomial]
    split_ifs
    · simp
    · simp [roots]
  have h := le (sub_normalForm_mem (chainInputs K m k) (chainInputs_nonzero m k) f)
  change eval x (expand K m k (f - normalForm (chainInputs K m k)
    (chainInputs_nonzero m k) f)) = 0 at h
  simp only [map_sub, sub_eq_zero] at h
  exact h.symm

/-- Exact algebraic certificate, not a bounded-degree derivation. -/
theorem fermat_power_mem_chain (p m k : ℕ) [Fact p.Prime]
    (divides : 2^k ∣ p-1) (g : P (m*k) (ZMod p))
    (nonzero : ∀ x : Fin m → ZMod p, (∀ i, x i ^ (2^k) = 1) →
      eval x (expand (ZMod p) m k g) ≠ 0) :
    g^(p-1)-1 ∈ Ideal.span (chainInputs (ZMod p) m k) := by
  classical
  obtain ⟨ζ, root⟩ := UnitInstance.exists_primitiveRoot_zmod p (2^k) divides
  let S := Polynomial.nthRootsFinset (2^k) (1 : ZMod p)
  have cardS : S.card = 2^k := root.card_nthRootsFinset
  let f := g^(p-1)-1
  let G := chainInputs (ZMod p) m k
  let r := normalForm G (chainInputs_nonzero m k) f
  have hr : r = 0 := by
    apply reduced_eq_zero_of_grid m k S cardS r (normalForm_reduced G _ f)
    intro x hx
    have roots : ∀ i, x i ^ (2^k) = 1 := fun i =>
      (Polynomial.mem_nthRootsFinset (Nat.two_pow_pos k) 1).mp (hx i)
    change eval x (expand (ZMod p) m k (normalForm G (chainInputs_nonzero m k) f)) = 0
    rw [eval_expand_normalForm m k x roots f]
    change eval x (expand (ZMod p) m k (g^(p-1)-1)) = 0
    simp only [map_sub, map_pow, map_one]
    rw [ZMod.pow_card_sub_one_eq_one (nonzero x roots), sub_self]
  have diff : f-r ∈ Ideal.span G := sub_normalForm_mem G _ f
  rw [hr, sub_zero] at diff
  exact diff

/-- Actual normalized source presentation: chain inputs plus the generator. -/
theorem unit_of_grid_nonzero (p m k : ℕ) [Fact p.Prime]
    (divides : 2^k ∣ p-1) (g : P (m*k) (ZMod p))
    (nonzero : ∀ x : Fin m → ZMod p, (∀ i, x i ^ (2^k) = 1) →
      eval x (expand (ZMod p) m k g) ≠ 0) :
    (1 : P (m*k) (ZMod p)) ∈
      Ideal.span (chainInputs (ZMod p) m k ∪ {g}) := by
  let I := Ideal.span (chainInputs (ZMod p) m k ∪ {g})
  have hg : g ∈ I := Ideal.subset_span (by simp)
  have hdiff : g^(p-1)-1 ∈ I :=
    (Ideal.span_mono Set.subset_union_left) (fermat_power_mem_chain p m k divides g nonzero)
  have hp := (Fact.out : p.Prime).two_le
  have hpow : g^(p-1) ∈ I := by
    have ex : p-1 = (p-2)+1 := by omega
    rw [ex, pow_succ]
    exact I.mul_mem_left _ hg
  have h := I.sub_mem hpow hdiff
  simpa using h


/-- Embedding the raw variables at depth zero and expanding gives the raw polynomial
exactly, without a bound on its exponents. -/
theorem expand_rawEmbed_eq {m : ℕ} (k : ℕ) (hk : 0 < k)
    (f : MvPolynomial (Fin m) K) :
    expand K m k (SummandGrowthTransfer.rawEmbed k hk f) = f := by
  have id : (expand K m k).comp (SummandGrowthTransfer.rawEmbed k hk) =
      AlgHom.id K (MvPolynomial (Fin m) K) := by
    ext i
    simp [SummandGrowthTransfer.rawEmbed, expand_X]
  exact DFunLike.congr_fun id f

/-- This binds the unit certificate to the actual source normal form of an arbitrary
raw polynomial (in the application, the actual padded Semaev resultant). -/
theorem unit_of_raw_grid_nonzero (p m k : ℕ) [Fact p.Prime] (hk : 0 < k)
    (divides : 2^k ∣ p-1) (f : MvPolynomial (Fin m) (ZMod p))
    (nonzero : ∀ x : Fin m → ZMod p, (∀ i, x i ^ (2^k) = 1) → eval x f ≠ 0) :
    (1 : P (m*k) (ZMod p)) ∈ Ideal.span (chainInputs (ZMod p) m k ∪
      {normalForm (chainInputs (ZMod p) m k) (chainInputs_nonzero m k)
        (SummandGrowthTransfer.rawEmbed k hk f)}) := by
  apply unit_of_grid_nonzero p m k divides
  intro x roots
  rw [eval_expand_normalForm m k x roots, expand_rawEmbed_eq k hk]
  exact nonzero x roots

#print axioms reduced_eq_zero_of_grid
#print axioms eval_expand_normalForm
#print axioms fermat_power_mem_chain
#print axioms unit_of_grid_nonzero
#print axioms expand_rawEmbed_eq
#print axioms unit_of_raw_grid_nonzero
end ICFallDegrees.GrowthSliceGridUnit
