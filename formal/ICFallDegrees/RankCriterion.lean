import ICFallDegrees.LocalReductionBound
import ICFallDegrees.ChainQuotient
import Mathlib.RingTheory.MvPolynomial.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions

/-!
# The local-to-global rank criterion

The paper's upper-bound criterion reads: if the evaluation of the polynomials of degree at
most `s₀ < D` at a finite zero set `Z` is onto `K^Z`, and if the degree-`D` closure has
dimension `|M_{≤D}| - |Z|`, then every polynomial of degree at most `D` reduces at budget `D`
to a representative of lower degree, so the whole ideal has `LFD ≤ D`.

`LocalReductionBound.lfd_bound_of_local` is the abstract form, with a quotient algebra and a
linear section. This module builds those from the two conditions above:

* evaluation at `Z` is the algebra map (`evalOn`);
* the section comes from the surjectivity hypothesis, with a degree bound, through
  `LinearMap.exists_rightInverse_of_surjective`;
* `closure_minimal` puts the closure inside the degree-bounded vanishing space, and the
  dimension count identifies the two by `Submodule.eq_of_le_of_finrank_eq`.

Both numerical inputs stay hypotheses, as the recorded closures do in `DepthFourteen`: the
evaluation rank and the closure dimension are what a run certifies.
-/

noncomputable section

open MvPolynomial Module

namespace ICFallDegrees.RankCriterion

variable {σ : Type*} {K : Type*} [Field K]

/-- Evaluation at a finite set of points, as a `K`-algebra map to the functions on that set. -/
def evalOn (Z : Finset (σ → K)) : MvPolynomial σ K →ₐ[K] (Z → K) :=
  Pi.algHom K _ fun z => aeval (z : σ → K)

@[simp] theorem evalOn_apply (Z : Finset (σ → K)) (f : MvPolynomial σ K) (z : Z) :
    evalOn Z f z = eval (z : σ → K) f := rfl

theorem mem_ker_evalOn {Z : Finset (σ → K)} {f : MvPolynomial σ K}
    (h : ∀ z ∈ Z, eval z f = 0) : f ∈ LinearMap.ker (evalOn Z).toLinearMap := by
  have : evalOn Z f = 0 := by
    funext z
    simpa using h (z : σ → K) z.2
  simpa [LinearMap.mem_ker] using this

/-- The degree-bounded space is monotone in the degree. -/
theorem restrictTotalDegree_mono {m n : ℕ} (h : m ≤ n) :
    restrictTotalDegree σ K m ≤ restrictTotalDegree σ K n := fun _p hp =>
  (mem_restrictTotalDegree _ _ _).mpr (((mem_restrictTotalDegree _ _ _).mp hp).trans h)

variable (F : Set (MvPolynomial σ K)) (Z : Finset (σ → K)) (D s₀ : ℕ)

/-- The polynomials of degree at most `D` that vanish on `Z`. -/
def vanishingSpace : Submodule K (MvPolynomial σ K) :=
  restrictTotalDegree σ K D ⊓ LinearMap.ker (evalOn Z).toLinearMap

instance [Finite σ] : FiniteDimensional K (vanishingSpace (K := K) Z D) :=
  Submodule.finiteDimensional_of_le inf_le_left

/-- With evaluation onto `K^Z` in degree at most `D`, the vanishing space has codimension
`|Z|`: this is rank-nullity for the restricted evaluation map. -/
theorem finrank_vanishingSpace_add_card [Finite σ]
    (onto : ∀ a : Z → K, ∃ g : MvPolynomial σ K, g.totalDegree ≤ D ∧ evalOn Z g = a) :
    finrank K (vanishingSpace (K := K) Z D) + Z.card
      = finrank K (restrictTotalDegree σ K D) := by
  classical
  set M := restrictTotalDegree σ K D with hM
  set f := (evalOn Z).toLinearMap.domRestrict M with hf
  have hrange : LinearMap.range f = ⊤ := by
    rw [LinearMap.range_eq_top]
    intro a
    obtain ⟨g, hg, rfl⟩ := onto a
    exact ⟨⟨g, (mem_restrictTotalDegree _ _ _).mpr hg⟩, rfl⟩
  have hcard : finrank K (LinearMap.range f) = Z.card := by
    rw [hrange, finrank_top, Module.finrank_fintype_fun_eq_card, Fintype.card_coe]
  have hmapeq : Submodule.map M.subtype
      (Submodule.comap M.subtype (LinearMap.ker (evalOn Z).toLinearMap))
      = vanishingSpace (K := K) Z D := by
    rw [Submodule.map_comap_subtype, vanishingSpace, hM, inf_comm]
  have hker : finrank K (LinearMap.ker f) = finrank K (vanishingSpace (K := K) Z D) := by
    rw [hf, LinearMap.ker_domRestrict, ← hmapeq]
    exact (Submodule.equivMapOfInjective M.subtype (Submodule.injective_subtype M) _).finrank_eq
  have rn := LinearMap.finrank_range_add_finrank_ker f
  rw [hcard, hker] at rn
  omega

/-- **The local-to-global rank criterion.** `Z` is the zero set, `s₀ < D` the degree in which
evaluation is onto, and the closure at degree `D` has the codimension of the vanishing space.
Then `LFD ≤ D`. -/
theorem lfd_bound_of_rank [Finite σ]
    (room : s₀ + 1 ≤ D)
    (vanish : ∀ f ∈ F, ∀ z ∈ Z, eval z f = 0)
    (onto : ∀ a : Z → K, ∃ g : MvPolynomial σ K, g.totalDegree ≤ s₀ ∧ evalOn Z g = a)
    (rank : finrank K (closureSpace F D) + Z.card
      = finrank K (restrictTotalDegree σ K D)) :
    HasLFDBound F D := by
  classical
  -- A linear section of evaluation, with values of degree at most `s₀`.
  have hsurj : LinearMap.range ((evalOn Z).toLinearMap.domRestrict
      (restrictTotalDegree σ K s₀)) = ⊤ := by
    rw [LinearMap.range_eq_top]
    intro a
    obtain ⟨g, hg, rfl⟩ := onto a
    exact ⟨⟨g, (mem_restrictTotalDegree _ _ _).mpr hg⟩, rfl⟩
  obtain ⟨t, ht⟩ := LinearMap.exists_rightInverse_of_surjective _ hsurj
  set s := (restrictTotalDegree σ K s₀).subtype ∘ₗ t with hs
  have section_id : ∀ a, evalOn Z (s a) = a := by
    intro a
    have := congrArg (fun L : (Z → K) →ₗ[K] (Z → K) => L a) ht
    simpa [hs] using this
  have bounded : ∀ a, (s a).totalDegree ≤ s₀ := fun a =>
    (mem_restrictTotalDegree _ _ _).mp (t a).2
  -- The closure is the whole degree-bounded vanishing space.
  have hVW : closureSpace F D ≤ vanishingSpace (K := K) Z D := by
    refine closure_minimal F D _ (fun g hg hdeg => ⟨(mem_restrictTotalDegree _ _ _).mpr hdeg,
      mem_ker_evalOn (vanish g hg)⟩) (fun a g hg budget => ?_)
    refine ⟨(mem_restrictTotalDegree _ _ _).mpr ((totalDegree_mul a g).trans budget), ?_⟩
    have hz : (evalOn Z) g = 0 := by simpa [LinearMap.mem_ker] using hg.2
    have : (evalOn Z) (a * g) = 0 := by rw [map_mul, hz, mul_zero]
    simpa [LinearMap.mem_ker] using this
  have hcodim := finrank_vanishingSpace_add_card Z D
    (fun a => by
      obtain ⟨g, hg, hga⟩ := onto a
      exact ⟨g, hg.trans (by omega), hga⟩)
  have hVWeq : closureSpace F D = vanishingSpace (K := K) Z D :=
    Submodule.eq_of_le_of_finrank_eq hVW (by omega)
  -- Transport to the abstract criterion.
  refine LocalReductionBound.lfd_bound_of_local F (evalOn Z) s section_id s₀ D room bounded
    (fun g hg => by simpa [LinearMap.mem_ker] using mem_ker_evalOn (vanish g hg)) (fun p hp => ?_)
  have hmem : p - s (evalOn Z p) ∈ vanishingSpace (K := K) Z D := by
    refine ⟨(mem_restrictTotalDegree _ _ _).mpr ?_, ?_⟩
    · refine (totalDegree_sub_le _ _).trans (max_le hp ((bounded _).trans (by omega)))
    · have : (evalOn Z) (p - s (evalOn Z p)) = 0 := by
        rw [map_sub, section_id, sub_self]
      simpa [LinearMap.mem_ker] using this
  rw [← hVWeq] at hmem
  exact hmem

/-! ## Prime chain systems

The instantiation the paper calls a written step: the chain equations vanish at the tower of
squares of any point of the grid `x_i^{2^k} = 1`, so a finite set of solutions of the generator
gives the zero set `Z` of the criterion. -/

section Chain

open ChainQuotient

variable {K : Type*} [Field K]

/-- The chain variables at a point of the grid: `x_i^{2^j}` in block `i` at depth `j`. -/
def tower (m k : ℕ) (x : Fin m → K) : Fin (m*k) → K :=
  fun v => x (row v) ^ 2 ^ (depth v : ℕ)

@[simp] theorem tower_var_zero {m k : ℕ} (x : Fin m → K) (i : Fin m) (hk : 0 < k) :
    tower m k x (var m k i ⟨0, hk⟩) = x i := by
  simp [tower]

theorem tower_injective {m k : ℕ} (hk : 0 < k) :
    Function.Injective (tower (K := K) m k) := by
  intro x y h
  funext i
  have := congrArg (fun w => w (var m k i ⟨0, hk⟩)) h
  simpa using this

/-- The chain equations hold at the tower of a grid point. -/
theorem eval_chainPolynomial_tower {m k : ℕ} (x : Fin m → K) (hx : ∀ i, x i ^ 2 ^ k = 1)
    (v : Fin (m*k)) : eval (tower m k x) (chainPolynomial K m k v) = 0 := by
  unfold chainPolynomial chainTail
  split_ifs with h
  · simp only [map_sub, map_pow, eval_X, tower, row_var, depth_var, sub_eq_zero]
    rw [← pow_mul, ← pow_succ]
  · have top : (depth v).val + 1 = k := by have := (depth v).isLt; omega
    simp only [map_sub, map_pow, eval_X, map_one, tower, sub_eq_zero]
    rw [← pow_mul, ← pow_succ, top]
    exact hx _

/-- **The local-to-global rank criterion for a prime chain system.** Every point of `Z` is the
tower of a grid point and a zero of the generator, which is what a recorded solution set
supplies; the two numerical conditions are the evaluation rank and the closure dimension. -/
theorem chain_lfd_bound_of_rank {m k : ℕ} (g : MvPolynomial (Fin (m*k)) K)
    (Z : Finset (Fin (m*k) → K))
    (points : ∀ w ∈ Z, ∃ x : Fin m → K, (∀ i, x i ^ 2 ^ k = 1) ∧ w = tower m k x ∧
      eval w g = 0)
    (D s₀ : ℕ) (room : s₀ + 1 ≤ D)
    (onto : ∀ a : Z → K, ∃ h : MvPolynomial (Fin (m*k)) K,
      h.totalDegree ≤ s₀ ∧ evalOn Z h = a)
    (rank : finrank K (closureSpace (chainInputs K m k ∪ {g}) D) + Z.card
      = finrank K (restrictTotalDegree (Fin (m*k)) K D)) :
    HasLFDBound (chainInputs K m k ∪ {g}) D := by
  refine lfd_bound_of_rank _ _ D s₀ room ?_ onto rank
  rintro f (⟨v, rfl⟩ | hf) w hw
  · obtain ⟨x, hgrid, rfl, -⟩ := points w hw
    exact eval_chainPolynomial_tower x hgrid v
  · obtain ⟨x, -, -, hzero⟩ := points w hw
    rw [Set.mem_singleton_iff.mp hf]
    exact hzero

end Chain

end ICFallDegrees.RankCriterion

end

/-! Audit: the rank criterion rests on no axiom beyond the three of classical logic.
The `#print axioms` lines are kept here instead. -/
#print axioms ICFallDegrees.RankCriterion.finrank_vanishingSpace_add_card
#print axioms ICFallDegrees.RankCriterion.lfd_bound_of_rank
#print axioms ICFallDegrees.RankCriterion.eval_chainPolynomial_tower
#print axioms ICFallDegrees.RankCriterion.chain_lfd_bound_of_rank
