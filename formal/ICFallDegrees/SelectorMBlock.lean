import ICFallDegrees.SelectorLift
import ICFallDegrees.SelectorOneBlock
import ICFallDegrees.SelectorBound
import ICFallDegrees.ChainMonomialDegree
import Mathlib.RingTheory.MvPolynomial.Basic

noncomputable section

/-!
# The selector bound for `m` summands: the `m`-block reduction

Theorem `thm:selectorm` of `paper/curve-lfd-bounds.tex` (Appendix `app:selectorm`), for a
chain presentation with `n + 1` blocks of depth `k` and one further generator: the lift
`CarryAllM.lift` of a polynomial `S` in the `n + 1` summand coordinates whose exponents are
all at most `2^d`, `1 ≤ d ≤ k`. Over a field with a primitive `2^k`-th root of unity, and
under the fibre hypothesis that for every choice `α` of roots of unity in the first `n`
blocks the fibre polynomial `β ↦ S(α, β)` is not identically zero, the last fall degree is at
most `n*k + d + 1`:

* `lfd_bound`: `HasLFDBound (chainInputs ∪ {lift S}) (n*k + d + 1)`;
* `lfd_bound_min`: with `d = n` (the summation-polynomial degree `2^(m-1)` for `m = n + 1`
  summands), the bound `n*k + min k n + 1 = (m-1)k + min(k, m-1) + 1` of the paper, the case
  `k < n` coming from `ChainQuotient.reduced_inputs_lfd_bound`;
* `prime_field_lfd_bound`: the prime-field entry point `2^k ∣ p - 1`.

The projector is `N p = ∑_α E_α · lin (I_α p)` over the grid `α ∈ H^n` of roots of unity:
`E_α = chainSelected α` is the product of the selectors `SelectorFibre.E` of the first `n`
blocks, `I_α p` the Lagrange interpolant of `β ↦ p(α, β)` on the fibre of `α` (the roots of
the fibre polynomial `q α` among the roots of unity, at most `2^d` of them), and `lin` sends
a univariate polynomial to the combination of chain monomials of the last block. `N` has
degree at most `n*k + d`, kills the ideal, and its corrections are derivable at degree
`n*k + d + 1`: the corrections for variables of the selected blocks vanish on the grid
(`SelectorGrid.grid_mem`), those for variables of the last block are the one-block lemma
`SelectorOneBlock.correction_mem`, applied in the quotient by the chains with the classes
of the degree-`n*k + d + 1` closure as the row space; its generator row `E_α · q α(u)` is the
block-capped product `SelectorLift.quot_lift_selected`. `SelectorAssembly.lfd_bound_of_projector`
concludes.

The fibre hypothesis (`fibre`) is the resultant statement of the written proof; it is taken
as a hypothesis here, in the manner of `CarryAllM`.
-/

open Classical

namespace ICFallDegrees.SelectorMBlock

open MvPolynomial FiniteQuotient ChainQuotient ChainClosureBridge SelectorGrid SelectorFibre
  CarryAllM SelectorLift SelectorOneBlock ChainMonomialDegree SelectorWeights
open SelectorBound (H mem_H)

variable {K : Type*} [Field K]

/-! ## Preliminaries -/

/-- A polynomial of degree below `m` is the sum of its first `m` coefficients times powers. -/
theorem sum_range_of_degree_lt {f : Polynomial K} {m : ℕ} (hf : f.degree < (m : WithBot ℕ)) :
    f = ∑ i ∈ Finset.range m, f.coeff i • Polynomial.X^i := by
  by_cases h0 : f = 0
  · subst h0; simp
  · have hnat : f.natDegree < m := (Polynomial.natDegree_lt_iff_degree_lt h0).mpr hf
    conv_lhs => rw [Polynomial.as_sum_range' f m hnat]
    apply Finset.sum_congr rfl
    intro i _
    rw [Polynomial.smul_eq_C_mul, Polynomial.C_mul_X_pow_eq_monomial]

/-- The chain monomial of `e` has total degree at most the digit weight of `e`. -/
theorem chainMonomial_totalDegree_le_weight (m k : ℕ) (i : Fin m) (e : ℕ) :
    (chainMonomial m k i e : P (m*k) K).totalDegree ≤ weight k e := by
  refine (totalDegree_finset_prod _ _).trans ?_
  unfold weight
  apply Finset.sum_le_sum
  intro j _
  split_ifs <;> simp

section Setup

variable (n k d : ℕ) (S : Z (n+1) K)

local notation "mkC" => Ideal.Quotient.mk (Ideal.span (chainInputs K (n+1) k))

/-- The input set: the chain equations and the lift of the generator. -/
abbrev inputs : Set (P ((n+1)*k) K) := chainInputs K (n+1) k ∪ {lift (n+1) k S}

theorem chainInputs_subset : chainInputs K (n+1) k ⊆ inputs n k S := Set.subset_union_left

theorem lift_mem : lift (n+1) k S ∈ inputs n k S := Set.mem_union_right _ (Set.mem_singleton _)

/-! ### The fibre polynomial and the fibre -/

/-- The fibre polynomial `β ↦ S(α, β)`. -/
def q (α : Fin n → K) : Polynomial K :=
  ∑ e ∈ S.support, Polynomial.C (coeff e S * ∏ i : Fin n, α i ^ e (Fin.castSucc i)) *
    Polynomial.X ^ e (Fin.last n)

theorem eval_q (α : Fin n → K) (β : K) : (q n S α).eval β = eval (Fin.snoc α β) S := by
  rw [q, Polynomial.eval_finset_sum, MvPolynomial.eval_eq']
  apply Finset.sum_congr rfl
  intro e _
  rw [Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_pow, Polynomial.eval_X,
    Fin.prod_univ_castSucc]
  simp only [Fin.snoc_castSucc, Fin.snoc_last]
  ring

theorem natDegree_q_le (hS : ∀ e ∈ S.support, ∀ i, e i ≤ 2^d) (α : Fin n → K) :
    (q n S α).natDegree ≤ 2^d := by
  apply Polynomial.natDegree_sum_le_of_forall_le
  intro e he
  exact (Polynomial.natDegree_C_mul_X_pow_le _ _).trans (hS e he _)

/-- The fibre of `α`: the roots of the fibre polynomial among the roots of unity. -/
def fib (α : Fin n → K) : Finset K := (H k).filter (fun β => (q n S α).eval β = 0)

theorem mem_fib {α : Fin n → K} {β : K} :
    β ∈ fib n k S α ↔ β^2^k = 1 ∧ (q n S α).eval β = 0 := by
  unfold fib
  rw [Finset.mem_filter, mem_H]

theorem fib_card_le {α : Fin n → K} (hq : q n S α ≠ 0) :
    (fib n k S α).card ≤ (q n S α).natDegree := by
  apply Polynomial.card_le_degree_of_subset_roots
  intro β hβ
  rw [Polynomial.mem_roots hq, Polynomial.IsRoot.def]
  exact ((mem_fib n k S).mp (Finset.mem_val.mp hβ)).2

theorem injOn (α : Fin n → K) : Set.InjOn (id : K → K) (↑(fib n k S α) : Set K) :=
  Function.injective_id.injOn

theorem interpolate_degree_lt {α : Fin n → K} (hq : q n S α ≠ 0) (r : K → K) :
    (Lagrange.interpolate (fib n k S α) id r).degree < ((q n S α).natDegree : WithBot ℕ) := by
  have h := Lagrange.degree_interpolate_lt r (injOn n k S α)
  exact lt_of_lt_of_le h (by exact_mod_cast fib_card_le n k S hq)

theorem interpolate_natDegree_le {α : Fin n → K} (hq : q n S α ≠ 0) (r : K → K) :
    (Lagrange.interpolate (fib n k S α) id r).natDegree ≤ (q n S α).natDegree := by
  by_cases h0 : Lagrange.interpolate (fib n k S α) id r = 0
  · rw [h0, Polynomial.natDegree_zero]; exact Nat.zero_le _
  · exact ((Polynomial.natDegree_lt_iff_degree_lt h0).mpr (interpolate_degree_lt n k S hq r)).le

theorem interpolate_natDegree_lt {α : Fin n → K} (hq : q n S α ≠ 0)
    (hS : ∀ e ∈ S.support, ∀ i, e i ≤ 2^d) (r : K → K) :
    (Lagrange.interpolate (fib n k S α) id r).natDegree < 2^d := by
  by_cases h0 : Lagrange.interpolate (fib n k S α) id r = 0
  · rw [h0, Polynomial.natDegree_zero]; positivity
  · exact lt_of_lt_of_le ((Polynomial.natDegree_lt_iff_degree_lt h0).mpr
      (interpolate_degree_lt n k S hq r)) (natDegree_q_le n d S hS α)

/-- The interpolant of `β ↦ p(α, β)` on the fibre of `α`. -/
def interp (α : Fin n → K) (p : P ((n+1)*k) K) : Polynomial K :=
  Lagrange.interpolate (fib n k S α) id (fun β => eval (pt (Fin.snoc α β)) p)

theorem eval_interp {α : Fin n → K} {β : K} (hβ : β ∈ fib n k S α) (p : P ((n+1)*k) K) :
    (interp n k S α p).eval β = eval (pt (Fin.snoc α β)) p :=
  Lagrange.eval_interpolate_at_node _ (injOn n k S α) hβ

/-! ### Chain monomials of the last block -/

variable (K) in
/-- The chain image of a univariate polynomial: `X^e ↦` the chain monomial of `e` in the
last block. -/
def lin : Polynomial K →ₗ[K] P ((n+1)*k) K :=
  Polynomial.lsum (fun e => LinearMap.toSpanSingleton K _ (chainMonomial (n+1) k (Fin.last n) e))

theorem lin_apply (f : Polynomial K) :
    lin K n k f = f.sum (fun e c => c • chainMonomial (n+1) k (Fin.last n) e) := rfl

theorem lin_totalDegree_le {f : Polynomial K} (hf : f.natDegree < 2^d) :
    (lin K n k f).totalDegree ≤ min k d := by
  rw [lin_apply, Polynomial.sum_def]
  refine (totalDegree_finset_sum _ _).trans (Finset.sup_le fun e he => ?_)
  refine (totalDegree_smul_le _ _).trans ?_
  apply chainMonomial_totalDegree_le
  exact lt_of_le_of_lt (Polynomial.le_natDegree_of_mem_supp e he) hf

theorem mk_chainMonomial (hk : 0 < k) (i : Fin (n+1)) (e : ℕ) :
    mkC (chainMonomial (n+1) k i e) = mkC (X (var (n+1) k i ⟨0, hk⟩)) ^ e := by
  rw [← block (n+1) k hk i e, chainMonomial, map_prod]
  apply Finset.prod_congr rfl
  intro j _
  split_ifs <;> simp

variable (K) in
/-- The class of the first chain variable of the last block. -/
def uQ (hk : 0 < k) : P ((n+1)*k) K ⧸ Ideal.span (chainInputs K (n+1) k) :=
  mkC (X (var (n+1) k (Fin.last n) ⟨0, hk⟩))

theorem mk_lin (hk : 0 < k) (f : Polynomial K) :
    mkC (lin K n k f) = Polynomial.aeval (uQ K n k hk) f := by
  rw [lin_apply, Polynomial.aeval_def, Polynomial.eval₂_eq_sum, Polynomial.sum_def,
    Polynomial.sum_def, map_sum]
  apply Finset.sum_congr rfl
  intro e _
  rw [smul_eq_C_mul, map_mul, mk_chainMonomial n k hk]
  rfl

/-! ### Evaluation at chain points through the quotient -/

theorem aeval_pt (x : Fin (n+1) → K) (p : P ((n+1)*k) K) :
    MvPolynomial.aeval (pt x) p = eval (pt x) p := by
  rw [← MvPolynomial.coe_aeval_eq_eval]
  rfl

/-- Evaluation at a chain point of roots of unity, through the quotient by the chains. -/
def evalQ (x : Fin (n+1) → K) (hx : ∀ i, x i^2^k = 1) :
    (P ((n+1)*k) K ⧸ Ideal.span (chainInputs K (n+1) k)) →ₐ[K] K :=
  Ideal.Quotient.liftₐ (Ideal.span (chainInputs K (n+1) k)) (MvPolynomial.aeval (pt x))
    (fun a ha => by rw [aeval_pt]; exact eval_of_mem_span (n+1) k x hx ha)

theorem evalQ_mk (x : Fin (n+1) → K) (hx : ∀ i, x i^2^k = 1) (p : P ((n+1)*k) K) :
    evalQ n k x hx (mkC p) = eval (pt x) p := by
  rw [evalQ, Ideal.Quotient.liftₐ_apply, Ideal.Quotient.lift_mk]
  exact aeval_pt n k x p

theorem eval_lin (hk : 0 < k) (x : Fin (n+1) → K) (hx : ∀ i, x i^2^k = 1) (f : Polynomial K) :
    eval (pt x) (lin K n k f) = f.eval (x (Fin.last n)) := by
  rw [← evalQ_mk n k x hx, mk_lin n k hk, ← Polynomial.aeval_algHom_apply, uQ, evalQ_mk, eval_X,
    pt_var, pow_zero, pow_one]
  exact congrFun (Polynomial.coe_aeval_eq_eval _) f

/-! ### The selectors of the first `n` blocks -/

theorem chainSelected_totalDegree_le (α : Fin n → K) :
    (chainSelected n k α).totalDegree ≤ n*k := by
  unfold chainSelected
  refine (totalDegree_finset_prod _ _).trans ?_
  calc ∑ i : Fin n, (E (n+1) k (Fin.castSucc i) (α i)).totalDegree
      ≤ ∑ _i : Fin n, k := Finset.sum_le_sum (fun i _ => E_totalDegree_le _ _ _ _)
    _ = n*k := by simp

theorem eval_chainSelected {ζ : K} (root : IsPrimitiveRoot ζ (2^k)) (α : Fin n → K)
    (hα : ∀ i, α i^2^k = 1) (x : Fin (n+1) → K) (hx : ∀ i, x i^2^k = 1) :
    eval (pt x) (chainSelected n k α) = if Fin.init x = α then 1 else 0 := by
  unfold chainSelected
  rw [map_prod]
  have each : ∀ i : Fin n, eval (pt x) (E (n+1) k (Fin.castSucc i) (α i)) =
      if x (Fin.castSucc i) = α i then 1 else 0 :=
    fun i => eval_E (n+1) k root _ _ (hα i) x (hx _)
  simp only [each]
  rw [Fintype.prod_boole]
  by_cases h : Fin.init x = α
  · rw [if_pos h, if_pos]
    intro i
    rw [← h]
    rfl
  · rw [if_neg h, if_neg]
    intro h'
    exact h (funext h')

variable (K) in
/-- The grid of values of the first `n` blocks: `n`-tuples of `2^k`-th roots of unity. -/
def grid : Finset (Fin n → K) := Fintype.piFinset (fun _ => H k)

variable (K) in
theorem mem_grid {α : Fin n → K} : α ∈ grid K n k ↔ ∀ i, α i^2^k = 1 := by
  unfold grid
  rw [Fintype.mem_piFinset]
  simp only [mem_H]

theorem snoc_root {α : Fin n → K} {β : K} (hα : ∀ i, α i^2^k = 1) (hβ : β^2^k = 1) :
    ∀ i, (Fin.snoc α β : Fin (n+1) → K) i ^2^k = 1 := by
  intro i
  refine Fin.lastCases ?_ (fun i => ?_) i
  · rw [Fin.snoc_last]; exact hβ
  · rw [Fin.snoc_castSucc]; exact hα i

/-! ### The projector -/

/-- The projector `N p = ∑_α E_α · lin (I_α p)`. -/
def N : P ((n+1)*k) K →ₗ[K] P ((n+1)*k) K where
  toFun p := ∑ α ∈ grid K n k, chainSelected n k α * lin K n k (interp n k S α p)
  map_add' p p' := by
    show (∑ α ∈ grid K n k, _) = (∑ α ∈ grid K n k, _) + ∑ α ∈ grid K n k, _
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro α _
    have e : (fun β => eval (pt (Fin.snoc α β)) (p + p')) =
        (fun β => eval (pt (Fin.snoc α β)) p) + (fun β => eval (pt (Fin.snoc α β)) p') := by
      funext β
      simp
    have h : interp n k S α (p + p') = interp n k S α p + interp n k S α p' := by
      unfold interp
      rw [e, map_add]
    rw [h, map_add, mul_add]
  map_smul' c p := by
    show (∑ α ∈ grid K n k, _) = c • ∑ α ∈ grid K n k, _
    rw [Finset.smul_sum]
    apply Finset.sum_congr rfl
    intro α _
    have e : (fun β => eval (pt (Fin.snoc α β)) (c • p)) =
        c • (fun β => eval (pt (Fin.snoc α β)) p) := by
      funext β
      simp [smul_eval]
    have h : interp n k S α (c • p) = c • interp n k S α p := by
      unfold interp
      rw [e, map_smul]
    rw [h, map_smul, mul_smul_comm]

theorem N_apply (p : P ((n+1)*k) K) :
    N n k S p = ∑ α ∈ grid K n k, chainSelected n k α * lin K n k (interp n k S α p) := rfl

theorem eval_N (hk : 0 < k) {ζ : K} (root : IsPrimitiveRoot ζ (2^k)) (p : P ((n+1)*k) K)
    (x : Fin (n+1) → K) (hx : ∀ i, x i^2^k = 1) :
    eval (pt x) (N n k S p) = (interp n k S (Fin.init x) p).eval (x (Fin.last n)) := by
  rw [N_apply, map_sum, Finset.sum_eq_single (Fin.init x)]
  · rw [map_mul, eval_chainSelected n k root (Fin.init x) (fun i => hx _) x hx, if_pos rfl,
      one_mul, eval_lin n k hk x hx]
  · intro α hα hne
    rw [map_mul, eval_chainSelected n k root α ((mem_grid K n k).mp hα) x hx,
      if_neg (Ne.symm hne), zero_mul]
  · intro h
    exact absurd ((mem_grid K n k).mpr (fun i => hx _)) h

theorem eval_N_snoc (hk : 0 < k) {ζ : K} (root : IsPrimitiveRoot ζ (2^k)) (p : P ((n+1)*k) K)
    {α : Fin n → K} {β : K} (hα : ∀ i, α i^2^k = 1) (hβ : β^2^k = 1) :
    eval (pt (Fin.snoc α β)) (N n k S p) = (interp n k S α p).eval β := by
  rw [eval_N n k S hk root p _ (snoc_root n k hα hβ), Fin.init_snoc, Fin.snoc_last]

theorem N_totalDegree_le (hS : ∀ e ∈ S.support, ∀ i, e i ≤ 2^d)
    (hq : ∀ α ∈ grid K n k, q n S α ≠ 0) (p : P ((n+1)*k) K) :
    (N n k S p).totalDegree ≤ n*k + d := by
  rw [N_apply]
  refine (totalDegree_finset_sum _ _).trans (Finset.sup_le fun α hα => ?_)
  refine (totalDegree_mul _ _).trans ?_
  have h1 := chainSelected_totalDegree_le n k α
  have h2 : (lin K n k (interp n k S α p)).totalDegree ≤ min k d :=
    lin_totalDegree_le n k d (interpolate_natDegree_lt n k d S (hq α hα) hS _)
  have h3 : min k d ≤ d := min_le_right _ _
  omega

theorem N_absorb (hk : 0 < k) {ζ : K} (root : IsPrimitiveRoot ζ (2^k)) (v : Fin ((n+1)*k))
    (p : P ((n+1)*k) K) : N n k S (X v * N n k S p) = N n k S (X v * p) := by
  rw [N_apply n k S (X v * N n k S p), N_apply n k S (X v * p)]
  apply Finset.sum_congr rfl
  intro α hα
  have h : interp n k S α (X v * N n k S p) = interp n k S α (X v * p) := by
    unfold interp
    apply Lagrange.interpolate_eq_of_values_eq_on
    intro β hβ
    show eval (pt (Fin.snoc α β)) (X v * N n k S p) = eval (pt (Fin.snoc α β)) (X v * p)
    rw [map_mul, map_mul, eval_N_snoc n k S hk root p ((mem_grid K n k).mp hα)
      ((mem_fib n k S).mp hβ).1, eval_interp n k S hβ p]
  rw [h]

/-- At a chain point of roots of unity the lift of `S` takes the value of `S`. -/
theorem eval_pt_lift (hk : 0 < k) (x : Fin (n+1) → K) (hx : ∀ i, x i^2^k = 1) :
    eval (pt x) (lift (n+1) k S) = eval x S := by
  have h := eval_of_mem_span (n+1) k x hx (lift_congr (n+1) k hk S)
  rw [map_sub, sub_eq_zero] at h
  rw [h]
  unfold toChain
  rw [eval_rename]
  have e : (pt x ∘ fun i => var (n+1) k i ⟨0, hk⟩) = x := by
    funext i
    simp [Function.comp, pt_var]
  rw [e]

theorem eval_ideal (hk : 0 < k) {α : Fin n → K} {β : K} (hα : ∀ i, α i^2^k = 1)
    (hβ : β ∈ fib n k S α) {f : P ((n+1)*k) K} (hf : f ∈ Ideal.span (inputs n k S)) :
    eval (pt (Fin.snoc α β)) f = 0 := by
  obtain ⟨hβ1, hβ2⟩ := (mem_fib n k S).mp hβ
  have hx := snoc_root n k hα hβ1
  have le : Ideal.span (inputs n k S) ≤ RingHom.ker (eval (pt (Fin.snoc α β))) := by
    apply Ideal.span_le.mpr
    intro g hg
    rw [SetLike.mem_coe, RingHom.mem_ker]
    rcases hg with ⟨v, rfl⟩ | hg
    · exact eval_chainPolynomial (n+1) k _ hx v
    · rw [Set.mem_singleton_iff] at hg
      subst hg
      rw [eval_pt_lift n k S hk _ hx, ← eval_q n S α β]
      exact hβ2
  exact le hf

theorem N_vanish (hk : 0 < k) (f : P ((n+1)*k) K) (hf : f ∈ Ideal.span (inputs n k S)) :
    N n k S f = 0 := by
  rw [N_apply]
  apply Finset.sum_eq_zero
  intro α hα
  have h : interp n k S α f = 0 := by
    unfold interp
    have values : ∀ β ∈ fib n k S α,
        (fun β => eval (pt (Fin.snoc α β)) f) β = (0 : K → K) β := by
      intro β hβ
      exact eval_ideal n k S hk ((mem_grid K n k).mp hα) hβ hf
    rw [Lagrange.interpolate_eq_of_values_eq_on _ _ values, map_zero]
  rw [h, map_zero, mul_zero]

/-! ### The one-block data in the quotient by the chains -/

/-- The classes of the degree-`n*k + d + 1` closure. -/
def Cl : Submodule K (P ((n+1)*k) K ⧸ Ideal.span (chainInputs K (n+1) k)) :=
  Submodule.map (Ideal.Quotient.mkₐ K (Ideal.span (chainInputs K (n+1) k))).toLinearMap
    (closureSpace (inputs n k S) (n*k + d + 1))

variable (K) in
/-- The classes of the polynomials of total degree at most `n*k + d`. -/
def Low : Submodule K (P ((n+1)*k) K ⧸ Ideal.span (chainInputs K (n+1) k)) :=
  Submodule.map (Ideal.Quotient.mkₐ K (Ideal.span (chainInputs K (n+1) k))).toLinearMap
    (restrictTotalDegree (Fin ((n+1)*k)) K (n*k + d))

/-- The class of the selector of the first `n` blocks at `α`. -/
def EQ (α : Fin n → K) : P ((n+1)*k) K ⧸ Ideal.span (chainInputs K (n+1) k) :=
  mkC (chainSelected n k α)

theorem mem_Cl_of (p : P ((n+1)*k) K) (hp : InClosure (inputs n k S) (n*k + d + 1) p) :
    mkC p ∈ Cl n k d S :=
  Submodule.mem_map.mpr ⟨p, hp, by rw [AlgHom.toLinearMap_apply, Ideal.Quotient.mkₐ_eq_mk]⟩

theorem mem_Cl_iff (two_ne : (2 : K) ≠ 0) (hd : 1 ≤ d) (p : P ((n+1)*k) K)
    (hp : p.totalDegree ≤ n*k + d + 1) :
    mkC p ∈ Cl n k d S ↔ InClosure (inputs n k S) (n*k + d + 1) p := by
  constructor
  · intro h
    obtain ⟨z, hz, hzp⟩ := Submodule.mem_map.mp h
    rw [AlgHom.toLinearMap_apply, Ideal.Quotient.mkₐ_eq_mk, Ideal.Quotient.eq] at hzp
    have hD : 2 ≤ n*k + d + 1 := by omega
    have hz' := ((chain_mem_closure_iff (n+1) k two_ne {lift (n+1) k S} _ hD z).mp hz).2
    have nf_eq : normalForm (chainInputs K (n+1) k) (chainInputs_nonzero (n+1) k) p =
        normalForm (chainInputs K (n+1) k) (chainInputs_nonzero (n+1) k) z := by
      apply normalForm_eq_of _ _ (reduced_chain_ideal_trivial (n+1) k two_ne)
        (normalForm_reduced _ _ z)
      have e : p - normalForm (chainInputs K (n+1) k) (chainInputs_nonzero (n+1) k) z =
          -(z - p) + (z - normalForm (chainInputs K (n+1) k) (chainInputs_nonzero (n+1) k) z) := by
        ring
      rw [e]
      exact (Ideal.span _).add_mem (neg_mem hzp) (sub_normalForm_mem _ _ z)
    exact (chain_mem_closure_iff (n+1) k two_ne {lift (n+1) k S} _ hD p).mpr ⟨hp, nf_eq ▸ hz'⟩
  · exact mem_Cl_of n k d S p

theorem mem_Low_of (p : P ((n+1)*k) K) (hp : p.totalDegree ≤ n*k + d) : mkC p ∈ Low K n k d :=
  Submodule.mem_map.mpr ⟨p, (mem_restrictTotalDegree _ _ _).mpr hp,
    by rw [AlgHom.toLinearMap_apply, Ideal.Quotient.mkₐ_eq_mk]⟩

/-- Modulo the chains, `E_α · lin (q α)` is `E_α · lift S`. -/
theorem mk_chainSelected_lin_q (hk : 0 < k) {ζ : K} (root : IsPrimitiveRoot ζ (2^k))
    (α : Fin n → K) (hα : ∀ i, α i^2^k = 1) :
    mkC (chainSelected n k α * lin K n k (q n S α)) = mkC (chainSelected n k α * lift (n+1) k S) := by
  rw [Ideal.Quotient.eq]
  have vanish : ∀ x : Fin (n+1) → K, (∀ i, x i^2^k = 1) →
      eval (pt x) (chainSelected n k α * lin K n k (q n S α) -
        chainSelected n k α * lift (n+1) k S) = 0 := by
    intro x hx
    rw [map_sub, map_mul, map_mul, eval_chainSelected n k root α hα x hx, eval_lin n k hk x hx,
      eval_pt_lift n k S hk x hx, eval_q]
    split_ifs with h
    · rw [← h, Fin.snoc_init_self]
      ring
    · ring
  exact (grid_mem_closure (n+1) k root _ vanish).sound

theorem gen_mem (hk : 0 < k) (two_ne : (2 : K) ≠ 0) {ζ : K} (root : IsPrimitiveRoot ζ (2^k))
    (hd : 1 ≤ d) (hdk : d ≤ k) (hS : ∀ e ∈ S.support, ∀ i, e i ≤ 2^d) (α : Fin n → K)
    (hα : ∀ i, α i^2^k = 1) :
    EQ n k α * Polynomial.aeval (uQ K n k hk) (q n S α) ∈ Cl n k d S := by
  rw [EQ, ← mk_lin, ← map_mul, mk_chainSelected_lin_q n k S hk root α hα,
    ← mk_lift_selected_mul n k hk α S]
  apply mem_Cl_of
  have hw : ∀ e ∈ S.support, ∀ i, weight k (e i) ≤ d :=
    fun e he i => weight_le_of_le_two_pow hd hdk (hS e he i)
  have hdegS : (lift (n+1) k S).totalDegree ≤ n*k + d + 1 := by
    have h := lift_totalDegree_le_sum (n+1) k S (fun _ => d) hw
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul] at h
    have h1 : n*d ≤ n*k := Nat.mul_le_mul_left n hdk
    have h2 : (n+1)*d = n*d + d := by ring
    omega
  have hmem : InQuotClosure (chainInputs K (n+1) k) (chainInputs_nonzero (n+1) k) (inputs n k S)
      (n*k + d + 1) (lift (n+1) k S) := by
    have h : InQuotClosure (chainInputs K (n+1) k) (chainInputs_nonzero (n+1) k) (inputs n k S)
        (n*k + d + 1) (normalForm (chainInputs K (n+1) k) (chainInputs_nonzero (n+1) k)
          (lift (n+1) k S)) := .input (lift_mem n k S) hdegS
    rwa [normalForm_of_reduced _ _ (reduced_chain_ideal_trivial (n+1) k two_ne)
      (lift_reduced (n+1) k S)] at h
  have h := (quot_lift_selected n k {lift (n+1) k S} d hk two_ne hdk α S hw hmem).1
  refine (chain_mem_closure_iff (n+1) k two_ne {lift (n+1) k S} _ (by omega) _).mpr
    ⟨h.degree_le, ?_⟩
  rwa [normalForm_of_reduced _ _ (reduced_chain_ideal_trivial (n+1) k two_ne)
    (lift_reduced (n+1) k _)]

/-- The one-block data at `α`. -/
theorem data (hk : 0 < k) (two_ne : (2 : K) ≠ 0) {ζ : K} (root : IsPrimitiveRoot ζ (2^k))
    (hd : 1 ≤ d) (hdk : d ≤ k) (hS : ∀ e ∈ S.support, ∀ i, e i ≤ 2^d)
    (fibre : ∀ α : Fin n → K, (∀ i, α i^2^k = 1) → q n S α ≠ 0) (α : Fin n → K)
    (hα : ∀ i, α i^2^k = 1) :
    Data k d (uQ K n k hk) (EQ n k α) (Cl n k d S) (Low K n k d) (q n S α) where
  hd := hd
  hdk := hdk
  period := by
    have h := chainClass_period (K := K) (n+1) k (Fin.last n) hk
    unfold chainClass at h
    rw [dif_pos hk] at h
    exact h
  mul := by
    intro j hj y hy hlow
    obtain ⟨w, hw, rfl⟩ := Submodule.mem_map.mp hlow
    rw [AlgHom.toLinearMap_apply, Ideal.Quotient.mkₐ_eq_mk] at hy ⊢
    have hwdeg : w.totalDegree ≤ n*k + d := (mem_restrictTotalDegree _ _ _).mp hw
    have hw' := (mem_Cl_iff n k d S two_ne hd w (by omega)).mp hy
    rw [uQ, mk_X_pow (n+1) k hk (Fin.last n) ⟨j, hj⟩, ← map_mul]
    apply mem_Cl_of
    apply InClosure.mul (X _) hw'
    rw [totalDegree_X]
    omega
  low := by
    intro e he
    rw [EQ, uQ, ← mk_chainMonomial n k hk, ← map_mul]
    apply mem_Low_of
    refine (totalDegree_mul _ _).trans ?_
    have h1 := chainSelected_totalDegree_le n k α
    have h2 := chainMonomial_totalDegree_le_weight (K := K) (n+1) k (Fin.last n) e
    omega
  hq := fibre α hα
  hdeg := natDegree_q_le n d S hS α
  gen := gen_mem n k d S hk two_ne root hd hdk hS α hα

/-! ### The corrections -/

theorem N_one (hk : 0 < k) (two_ne : (2 : K) ≠ 0) {ζ : K} (root : IsPrimitiveRoot ζ (2^k))
    (hd : 1 ≤ d) (hdk : d ≤ k) (hS : ∀ e ∈ S.support, ∀ i, e i ≤ 2^d)
    (fibre : ∀ α : Fin n → K, (∀ i, α i^2^k = 1) → q n S α ≠ 0) :
    InClosure (inputs n k S) (n*k + d + 1) (1 - N n k S 1) := by
  have unity : InClosure (inputs n k S) (n*k + d + 1)
      (1 - ∑ α ∈ grid K n k, chainSelected n k α) := by
    apply grid_mem (n+1) k root (inputs n k S) (chainInputs_subset n k S) (n*k + d + 1)
    · refine (totalDegree_sub_le _ _).trans (max_le (by simp) ?_)
      refine (totalDegree_finset_sum _ _).trans (Finset.sup_le fun α _ => ?_)
      exact (chainSelected_totalDegree_le n k α).trans (by omega)
    · intro x hx
      rw [map_sub, map_one, map_sum]
      have each : ∀ α ∈ grid K n k, eval (pt x) (chainSelected n k α) =
          if Fin.init x = α then 1 else 0 :=
        fun α hα => eval_chainSelected n k root α ((mem_grid K n k).mp hα) x hx
      rw [Finset.sum_congr rfl each, Finset.sum_ite_eq,
        if_pos ((mem_grid K n k (α := Fin.init x)).mpr (fun i => hx _)), sub_self]
  have term : ∀ α ∈ grid K n k, InClosure (inputs n k S) (n*k + d + 1)
      (chainSelected n k α * (1 - lin K n k (interp n k S α 1))) := by
    intro α hα
    have hα' := (mem_grid K n k).mp hα
    have hD := data n k d S hk two_ne root hd hdk hS fibre α hα'
    have hdeg : (chainSelected n k α * (1 - lin K n k (interp n k S α 1))).totalDegree ≤
        n*k + d + 1 := by
      refine (totalDegree_mul _ _).trans ?_
      have h1 := chainSelected_totalDegree_le n k α
      have h2 : (1 - lin K n k (interp n k S α 1)).totalDegree ≤ min k d := by
        refine (totalDegree_sub_le _ _).trans (max_le (by simp) ?_)
        have h2' : (lin K n k (interp n k S α 1)).totalDegree ≤ min k d :=
          lin_totalDegree_le n k d (interpolate_natDegree_lt n k d S (fibre α hα') hS _)
        exact h2'
      have h3 : min k d ≤ d := min_le_right _ _
      omega
    rw [← mem_Cl_iff n k d S two_ne hd _ hdeg]
    have e : mkC (chainSelected n k α * (1 - lin K n k (interp n k S α 1))) =
        EQ n k α * Polynomial.aeval (uQ K n k hk) (1 - interp n k S α 1) := by
      rw [map_mul, map_sub, map_one, mk_lin n k hk, map_sub, map_one]
      rfl
    rw [e]
    apply vanishing_mem hD root
    · exact (Polynomial.natDegree_sub_le _ _).trans
        (max_le (by simp) (interpolate_natDegree_le n k S (fibre α hα') _))
    · intro β hβ hqβ
      have mem : β ∈ fib n k S α := (mem_fib n k S).mpr ⟨hβ, hqβ⟩
      rw [Polynomial.eval_sub, Polynomial.eval_one, eval_interp n k S mem, map_one, sub_self]
  have ident : 1 - N n k S 1 = (1 - ∑ α ∈ grid K n k, chainSelected n k α) +
      ∑ α ∈ grid K n k, chainSelected n k α * (1 - lin K n k (interp n k S α 1)) := by
    rw [N_apply]
    simp only [mul_sub, mul_one, Finset.sum_sub_distrib]
    ring
  rw [ident]
  exact (closureSpace _ _).add_mem unity ((closureSpace _ _).sum_mem term)

/-- The correction for a chain variable of a selected block vanishes on the grid. -/
theorem step_selected (hk : 0 < k) {ζ : K} (root : IsPrimitiveRoot ζ (2^k))
    (hS : ∀ e ∈ S.support, ∀ i, e i ≤ 2^d)
    (fibre : ∀ α : Fin n → K, (∀ i, α i^2^k = 1) → q n S α ≠ 0) (α : Fin n → K)
    (hα : α ∈ grid K n k) (p : P ((n+1)*k) K) (i₀ : Fin n) (j : Fin k) :
    InClosure (inputs n k S) (n*k + d + 1)
      (X (var (n+1) k (Fin.castSucc i₀) j) * (chainSelected n k α * lin K n k (interp n k S α p)) -
        chainSelected n k α *
          lin K n k (interp n k S α (X (var (n+1) k (Fin.castSucc i₀) j) * N n k S p))) := by
  have hα' := (mem_grid K n k).mp hα
  have hg : interp n k S α (X (var (n+1) k (Fin.castSucc i₀) j) * N n k S p) =
      (α i₀ ^ 2^(j : ℕ)) • interp n k S α p := by
    refine (Lagrange.eq_interpolate_of_eval_eq (s := fib n k S α) (v := id)
      (r := fun β => eval (pt (Fin.snoc α β)) (X (var (n+1) k (Fin.castSucc i₀) j) * N n k S p))
      (injOn n k S α) (lt_of_le_of_lt (Polynomial.degree_smul_le _ _)
        (Lagrange.degree_interpolate_lt _ (injOn n k S α))) ?_).symm
    intro β hβ
    show Polynomial.eval β ((α i₀ ^ 2^(j : ℕ)) • interp n k S α p) =
      eval (pt (Fin.snoc α β)) (X (var (n+1) k (Fin.castSucc i₀) j) * N n k S p)
    rw [map_mul, eval_X, pt_var, Fin.snoc_castSucc,
      eval_N_snoc n k S hk root p hα' ((mem_fib n k S).mp hβ).1, Polynomial.eval_smul,
      smul_eq_mul]
  rw [hg, map_smul]
  apply grid_mem (n+1) k root (inputs n k S) (chainInputs_subset n k S) (n*k + d + 1)
  · have h1 := chainSelected_totalDegree_le n k α
    have h2 : (lin K n k (interp n k S α p)).totalDegree ≤ min k d :=
      lin_totalDegree_le n k d (interpolate_natDegree_lt n k d S (fibre α hα') hS _)
    have h3 : min k d ≤ d := min_le_right _ _
    refine (totalDegree_sub_le _ _).trans (max_le ?_ ?_)
    · refine (totalDegree_mul _ _).trans ?_
      have h4 := totalDegree_mul (chainSelected n k α) (lin K n k (interp n k S α p))
      rw [totalDegree_X]
      omega
    · refine (totalDegree_mul _ _).trans ?_
      have h4 := totalDegree_smul_le (α i₀ ^ 2^(j : ℕ)) (lin K n k (interp n k S α p))
      omega
  · intro x hx
    rw [map_sub, map_mul, map_mul, map_mul, eval_X, pt_var,
      eval_chainSelected n k root α hα' x hx, smul_eval]
    split_ifs with h
    · rw [← h]
      simp only [Fin.init]
      ring
    · ring

/-- The correction for a chain variable of the last block: the one-block lemma. -/
theorem step_free (hk : 0 < k) (two_ne : (2 : K) ≠ 0) {ζ : K} (root : IsPrimitiveRoot ζ (2^k))
    (hd : 1 ≤ d) (hdk : d ≤ k) (hS : ∀ e ∈ S.support, ∀ i, e i ≤ 2^d)
    (fibre : ∀ α : Fin n → K, (∀ i, α i^2^k = 1) → q n S α ≠ 0) (α : Fin n → K)
    (hα : α ∈ grid K n k) (p : P ((n+1)*k) K) (j : Fin k) :
    InClosure (inputs n k S) (n*k + d + 1)
      (X (var (n+1) k (Fin.last n) j) * (chainSelected n k α * lin K n k (interp n k S α p)) -
        chainSelected n k α *
          lin K n k (interp n k S α (X (var (n+1) k (Fin.last n) j) * N n k S p))) := by
  have hα' := (mem_grid K n k).mp hα
  have hqα := fibre α hα'
  have hD := data n k d S hk two_ne root hd hdk hS fibre α hα'
  obtain ⟨f, hf⟩ : ∃ f : Polynomial K, f = interp n k S α p := ⟨_, rfl⟩
  obtain ⟨c, hc⟩ : ∃ c : ℕ → K, c = f.coeff := ⟨_, rfl⟩
  obtain ⟨dq, hdq⟩ : ∃ dq : ℕ, dq = (q n S α).natDegree := ⟨_, rfl⟩
  obtain ⟨g, hg⟩ : ∃ g : ℕ → Polynomial K,
      g = fun i => Lagrange.interpolate (fib n k S α) id (fun β => β^(i + 2^(j : ℕ))) := ⟨_, rfl⟩
  have fdeg : f.degree < (dq : WithBot ℕ) := by
    rw [hf, hdq]
    exact interpolate_degree_lt n k S hqα _
  have fexp : f = ∑ i ∈ Finset.range dq, c i • Polynomial.X^i := by
    rw [hc]
    exact sum_range_of_degree_lt fdeg
  have hint : interp n k S α (X (var (n+1) k (Fin.last n) j) * N n k S p) =
      ∑ i ∈ Finset.range dq, c i • g i := by
    have values : ∀ β ∈ fib n k S α,
        (fun β => eval (pt (Fin.snoc α β)) (X (var (n+1) k (Fin.last n) j) * N n k S p)) β =
          (∑ i ∈ Finset.range dq, c i • (fun β : K => β^(i + 2^(j : ℕ)))) β := by
      intro β hβ
      rw [Finset.sum_apply]
      show eval (pt (Fin.snoc α β)) (X (var (n+1) k (Fin.last n) j) * N n k S p) =
        ∑ i ∈ Finset.range dq, (c i • fun β : K => β^(i + 2^(j : ℕ))) β
      rw [map_mul, eval_X, pt_var, Fin.snoc_last,
        eval_N_snoc n k S hk root p hα' ((mem_fib n k S).mp hβ).1, ← hf]
      conv_lhs => rw [fexp]
      rw [Polynomial.eval_finset_sum, Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro i _
      simp only [Pi.smul_apply, smul_eq_mul, Polynomial.eval_smul, Polynomial.eval_pow,
        Polynomial.eval_X]
      rw [pow_add]
      ring
    unfold interp
    rw [Lagrange.interpolate_eq_of_values_eq_on _ _ values, map_sum]
    apply Finset.sum_congr rfl
    intro i _
    rw [map_smul, hg]
  have each : ∀ i ∈ Finset.range dq, InClosure (inputs n k S) (n*k + d + 1)
      (X (var (n+1) k (Fin.last n) j) * (chainSelected n k α * lin K n k (Polynomial.X^i)) -
        chainSelected n k α * lin K n k (g i)) := by
    intro i hi
    have hi' : i < (q n S α).natDegree := hdq ▸ Finset.mem_range.mp hi
    have hgi : g i = Lagrange.interpolate (fib n k S α) id (fun β => β^(i + 2^(j : ℕ))) := by
      rw [hg]
    have hdeg : (X (var (n+1) k (Fin.last n) j) *
        (chainSelected n k α * lin K n k (Polynomial.X^i)) -
          chainSelected n k α * lin K n k (g i)).totalDegree ≤ n*k + d + 1 := by
      have h1 := chainSelected_totalDegree_le n k α
      have h2 : (lin K n k (Polynomial.X^i : Polynomial K)).totalDegree ≤ min k d :=
        lin_totalDegree_le n k d (by
          rw [Polynomial.natDegree_X_pow]
          exact lt_of_lt_of_le hi' (natDegree_q_le n d S hS α))
      have h3 : (lin K n k (g i)).totalDegree ≤ min k d := by
        rw [hgi]
        exact lin_totalDegree_le n k d (interpolate_natDegree_lt n k d S hqα hS _)
      have h4 : min k d ≤ d := min_le_right _ _
      refine (totalDegree_sub_le _ _).trans (max_le ?_ ?_)
      · refine (totalDegree_mul _ _).trans ?_
        have h5 := totalDegree_mul (chainSelected n k α) (lin K n k (Polynomial.X^i : Polynomial K))
        rw [totalDegree_X]
        omega
      · exact (totalDegree_mul _ _).trans (by omega)
    rw [← mem_Cl_iff n k d S two_ne hd _ hdeg]
    have e : mkC (X (var (n+1) k (Fin.last n) j) *
        (chainSelected n k α * lin K n k (Polynomial.X^i)) -
          chainSelected n k α * lin K n k (g i)) =
        EQ n k α * (uQ K n k hk ^ i * uQ K n k hk ^ (2^(j : ℕ)) -
          Polynomial.aeval (uQ K n k hk) (g i)) := by
      rw [map_sub, map_mul, map_mul, map_mul, mk_lin n k hk, mk_lin n k hk,
        Polynomial.aeval_X_pow, EQ, uQ, mk_X_pow (n+1) k hk (Fin.last n) j]
      ring
    rw [e]
    apply correction_mem hD root j.isLt hi' (g i)
    · rw [hgi]
      exact interpolate_natDegree_le n k S hqα _
    · intro β hβ hqβ
      have mem : β ∈ fib n k S α := (mem_fib n k S).mpr ⟨hβ, hqβ⟩
      rw [hgi]
      exact Lagrange.eval_interpolate_at_node _ (injOn n k S α) mem
  have ident : X (var (n+1) k (Fin.last n) j) * (chainSelected n k α * lin K n k f) -
      chainSelected n k α * lin K n k (∑ i ∈ Finset.range dq, c i • g i) =
      ∑ i ∈ Finset.range dq, c i •
        (X (var (n+1) k (Fin.last n) j) * (chainSelected n k α * lin K n k (Polynomial.X^i)) -
          chainSelected n k α * lin K n k (g i)) := by
    rw [fexp, map_sum, map_sum, Finset.mul_sum, Finset.mul_sum, Finset.mul_sum,
      ← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rw [map_smul, map_smul, smul_sub, mul_smul_comm, mul_smul_comm, mul_smul_comm]
  rw [hint, ← hf, ident]
  exact (closureSpace _ _).sum_mem (fun i hi => (each i hi).smul _)

theorem N_step (hk : 0 < k) (two_ne : (2 : K) ≠ 0) {ζ : K} (root : IsPrimitiveRoot ζ (2^k))
    (hd : 1 ≤ d) (hdk : d ≤ k) (hS : ∀ e ∈ S.support, ∀ i, e i ≤ 2^d)
    (fibre : ∀ α : Fin n → K, (∀ i, α i^2^k = 1) → q n S α ≠ 0) (v : Fin ((n+1)*k))
    (p : P ((n+1)*k) K) :
    InClosure (inputs n k S) (n*k + d + 1) (X v * N n k S p - N n k S (X v * N n k S p)) := by
  have ident : X v * N n k S p - N n k S (X v * N n k S p) =
      ∑ α ∈ grid K n k, (X v * (chainSelected n k α * lin K n k (interp n k S α p)) -
        chainSelected n k α * lin K n k (interp n k S α (X v * N n k S p))) := by
    rw [N_apply n k S (X v * N n k S p), Finset.sum_sub_distrib, ← Finset.mul_sum, ← N_apply,
      ← N_apply]
  rw [ident]
  apply (closureSpace _ _).sum_mem
  intro α hα
  have both : ∀ (r : Fin (n+1)) (j : Fin k), InClosure (inputs n k S) (n*k + d + 1)
      (X (var (n+1) k r j) * (chainSelected n k α * lin K n k (interp n k S α p)) -
        chainSelected n k α * lin K n k (interp n k S α (X (var (n+1) k r j) * N n k S p))) := by
    intro r j
    refine Fin.lastCases ?_ (fun i₀ => ?_) r
    · exact step_free n k d S hk two_ne root hd hdk hS fibre α hα p j
    · exact step_selected n k d S hk root hS fibre α hα p i₀ j
  have h := both (ChainQuotient.row v) (ChainQuotient.depth v)
  rw [var_row_depth] at h
  exact h

/-! ## The theorem -/

/-- **Selector bound for `n + 1` summands.** For `1 ≤ d ≤ k`, over a field with a primitive
`2^k`-th root of unity, for a generator `S` in the summand coordinates with all exponents at
most `2^d` whose fibre polynomial over every grid point of the first `n` blocks is nonzero,
the chain presentation with the lift of `S` has last fall degree at most `n*k + d + 1`. -/
theorem lfd_bound {ζ : K} (root : IsPrimitiveRoot ζ (2^k)) (hd : 1 ≤ d) (hdk : d ≤ k)
    (hS : ∀ e ∈ S.support, ∀ i, e i ≤ 2^d)
    (fibre : ∀ α : Fin n → K, (∀ i, α i^2^k = 1) → q n S α ≠ 0) :
    HasLFDBound (chainInputs K (n+1) k ∪ {lift (n+1) k S}) (n*k + d + 1) := by
  have hk : 0 < k := by omega
  have two_ne := two_ne_zero_of_root hk root
  exact SelectorAssembly.lfd_bound_of_projector _ (N n k S) (n*k + d) (n*k + d + 1) le_rfl
    (N_totalDegree_le n k d S hS (fun α hα => fibre α ((mem_grid K n k).mp hα)))
    (N_absorb n k S hk root)
    (N_vanish n k S hk)
    (N_one n k d S hk two_ne root hd hdk hS fibre)
    (N_step n k d S hk two_ne root hd hdk hS fibre)

end Setup

/-- The paper's form `(m-1)k + min(k, m-1) + 1` for `m = n + 1` summands and a generator of
exponents at most `2^n` (the degree of the summation polynomial `S_{m+1}` in each variable):
the case `k < n` is the general chain bound `ChainQuotient.reduced_inputs_lfd_bound`. -/
theorem lfd_bound_min (n k : ℕ) (hn : 1 ≤ n) (hk : 0 < k) {ζ : K} (root : IsPrimitiveRoot ζ (2^k))
    (S : Z (n+1) K) (hS : ∀ e ∈ S.support, ∀ i, e i ≤ 2^n)
    (fibre : ∀ α : Fin n → K, (∀ i, α i^2^k = 1) → q n S α ≠ 0) :
    HasLFDBound (chainInputs K (n+1) k ∪ {lift (n+1) k S}) (n*k + min k n + 1) := by
  rcases le_or_lt n k with h | h
  · rw [min_eq_right h]
    exact lfd_bound n k n S root hn h hS fibre
  · rw [min_eq_left h.le]
    have two_ne := two_ne_zero_of_root hk root
    have hb := reduced_inputs_lfd_bound (n+1) k two_ne {lift (n+1) k S}
      (by rintro _ rfl; exact lift_reduced (n+1) k S)
    have e : (n+1)*k + 1 = n*k + k + 1 := by ring
    rw [e] at hb
    exact hb

/-- Prime-field entry point: `2^k ∣ p - 1`. -/
theorem prime_field_lfd_bound (p : ℕ) [Fact p.Prime] (n k d : ℕ) (root : 2^k ∣ p - 1)
    (hd : 1 ≤ d) (hdk : d ≤ k) (S : Z (n+1) (ZMod p)) (hS : ∀ e ∈ S.support, ∀ i, e i ≤ 2^d)
    (fibre : ∀ α : Fin n → ZMod p, (∀ i, α i^2^k = 1) → q n S α ≠ 0) :
    HasLFDBound (chainInputs (ZMod p) (n+1) k ∪ {lift (n+1) k S}) (n*k + d + 1) := by
  obtain ⟨ζ, hζ⟩ := SelectorBound.exists_primitiveRoot_zmod p k root
  exact lfd_bound n k d S hζ hd hdk hS fibre

end ICFallDegrees.SelectorMBlock

/-
Like `ChainMonomialDegree`, this module is deliberately not in the root import or
`Audit.lean`: adding it would change the digest pinned in
`experiments/ic-lean/verification.json` and move the manuscript's audited-declaration count.
The `#print axioms` lines are kept here instead.
-/
#print axioms ICFallDegrees.SelectorMBlock.lfd_bound
#print axioms ICFallDegrees.SelectorMBlock.lfd_bound_min
#print axioms ICFallDegrees.SelectorMBlock.prime_field_lfd_bound
