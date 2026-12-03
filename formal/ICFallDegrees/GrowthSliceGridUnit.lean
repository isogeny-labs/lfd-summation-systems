import ICFallDegrees.SummandGrowthTransfer
import ICFallDegrees.SelectorGrid
import ICFallDegrees.UnitInstance
import Mathlib.FieldTheory.Finite.Basic

/-!
# Unit membership for an exact normalized raw source

Root-grid nonvanishing of an arbitrary raw polynomial implies that the
chain equations together with its actual normal form generate the unit ideal.
The nonvanishing hypothesis remains explicit: this module does not establish
the Semaev zero property, target existence, a native producer binding, or FEI.

The existing `SelectorGrid.grid_mem_closure` supplies the grid separation
argument. No new reduced-grid interpolation or binary-exponent proof is needed.
-/

noncomputable section

namespace ICFallDegrees.GrowthSliceGridUnit

open MvPolynomial FiniteQuotient ChainQuotient ChainClosureBridge

variable {K : Type*} [Field K]

/-- The actual normal form preserves evaluation at every root-grid chain point. -/
theorem eval_expand_normalForm (m k : ℕ) (x : Fin m → K)
    (roots : ∀ i, x i ^ (2^k) = 1) (f : P (m*k) K) :
    eval x (expand K m k (normalForm (chainInputs K m k)
      (chainInputs_nonzero m k) f)) = eval x (expand K m k f) := by
  have h := SelectorGrid.eval_of_mem_span m k x roots
    (sub_normalForm_mem (chainInputs K m k) (chainInputs_nonzero m k) f)
  rw [map_sub, sub_eq_zero] at h
  simpa only [SelectorGrid.eval_expand] using h.symm

/-- Fermat gives an exact chain-ideal certificate under explicit grid nonvanishing.
This membership statement does not assert a uniform low-degree refutation. -/
theorem fermat_power_mem_chain (p m k : ℕ) [Fact p.Prime]
    (divides : 2^k ∣ p-1) (g : P (m*k) (ZMod p))
    (nonzero : ∀ x : Fin m → ZMod p, (∀ i, x i ^ (2^k) = 1) →
      eval x (expand (ZMod p) m k g) ≠ 0) :
    g^(p-1)-1 ∈ Ideal.span (chainInputs (ZMod p) m k) := by
  obtain ⟨ζ, root⟩ := UnitInstance.exists_primitiveRoot_zmod p (2^k) divides
  refine (SelectorGrid.grid_mem_closure m k root (g^(p-1)-1) ?_).sound
  intro x roots
  rw [map_sub, map_pow, map_one, ← SelectorGrid.eval_expand m k x g,
    ZMod.pow_card_sub_one_eq_one (nonzero x roots), sub_self]

/-- Chain equations plus a generator nonzero on the entire root grid generate one. -/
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
  simpa only [I, sub_sub_cancel] using h

/-- Depth-zero raw embedding followed by expansion is the identity on all polynomials. -/
theorem expand_rawEmbed_eq {m : ℕ} (k : ℕ) (hk : 0 < k)
    (f : MvPolynomial (Fin m) K) :
    expand K m k (SummandGrowthTransfer.rawEmbed k hk f) = f := by
  have id : (expand K m k).comp (SummandGrowthTransfer.rawEmbed k hk) =
      AlgHom.id K (MvPolynomial (Fin m) K) := by
    ext i
    simp [SummandGrowthTransfer.rawEmbed, expand_X]
  exact DFunLike.congr_fun id f

/-- Exact normalized raw-source unit membership, conditional on raw-grid nonvanishing.
There is no degree/no-wrap premise and no assumed Semaev nonvanishing theorem. -/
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

end ICFallDegrees.GrowthSliceGridUnit

#print axioms ICFallDegrees.GrowthSliceGridUnit.eval_expand_normalForm
#print axioms ICFallDegrees.GrowthSliceGridUnit.fermat_power_mem_chain
#print axioms ICFallDegrees.GrowthSliceGridUnit.unit_of_grid_nonzero
#print axioms ICFallDegrees.GrowthSliceGridUnit.expand_rawEmbed_eq
#print axioms ICFallDegrees.GrowthSliceGridUnit.unit_of_raw_grid_nonzero
