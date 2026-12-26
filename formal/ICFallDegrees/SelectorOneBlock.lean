import ICFallDegrees.SelectorWeights
import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.Algebra.Polynomial.Splits
import Mathlib.RingTheory.RootsOfUnity.PrimitiveRoots
import Mathlib.Algebra.EuclideanDomain.Basic
import Mathlib.Tactic.LinearCombination

noncomputable section

/-!
# The one-block lemma of the selector bound

Lemma `lem:oneblock` of `paper/curve-lfd-bounds.tex` (Appendix `app:selectorm`), in an
abstract commutative `K`-algebra `B` that stands for the quotient of the chain ring by the
chains of one block (the "free" block of the written proof), with the selector of the other
blocks already attached.

The data (`Data`): an element `u` with `u^(2^k) = 1` (the class of the first chain variable
`u_0` of the free block; `u^(2^j)` is the class of `u_j`), a selector `E`, a row space `Cl`
(the classes of the degree-`D` closure), a space `Low` of classes whose rows may still be
multiplied by one chain variable, closed under those products (`mul`), containing
`E * u^e` whenever the digit weight of `e` is at most `d` (`low`), and the generator row
`E * q(u)` for a nonzero univariate `q` of degree at most `2^d`, `1 ≤ d ≤ k` (`gen`).

The rows are `row j h = E * (h(u) u^(2^j) - [h X^(2^j)]_q(u))` with `[·]_q` the remainder
modulo the monic associate of `q`. The recursion `row_succ` (identity `eq:selectorm:step`),
the exceptional identity `row_top` (`eq:selectorm:top`) and the weight bookkeeping of
`SelectorWeights` give every row up to level `k` (`rows_mem`). At level `k` the rows are the
multiples of `gcd(q, X^(2^k) - 1)`, which, over a field with the `2^k`-th roots of unity, are
the polynomials vanishing on the fibre of `q` (`vanishing_mem`, parts (a) and (b) of the
lemma with the interpolant replaced by any polynomial of degree at most `deg q` that takes
the right values on the fibre: `correction_mem`).
-/

namespace ICFallDegrees.SelectorOneBlock

open Polynomial CarryAllM SelectorWeights

variable {K : Type*} [Field K] {B : Type*} [CommRing B] [Algebra K B]

/-- The data of the one-block lemma. -/
structure Data (k d : ℕ) (u E : B) (Cl Low : Submodule K B) (q : K[X]) : Prop where
  hd : 1 ≤ d
  hdk : d ≤ k
  period : u^(2^k) = 1
  mul : ∀ j < k, ∀ y ∈ Cl, y ∈ Low → u^(2^j) * y ∈ Cl
  low : ∀ e : ℕ, weight k e ≤ d → E * u^e ∈ Low
  hq : q ≠ 0
  hdeg : q.natDegree ≤ 2^d
  gen : E * aeval u q ∈ Cl

variable {k d : ℕ} {u E : B} {Cl Low : Submodule K B} {q : K[X]}

/-! ## Remainders modulo the monic associate -/

/-- The monic associate of `q`. -/
def qm (q : K[X]) : K[X] := q * C (leadingCoeff q)⁻¹

theorem qm_monic (hq : q ≠ 0) : (qm q).Monic := monic_mul_leadingCoeff_inv hq

theorem qm_natDegree (hq : q ≠ 0) : (qm q).natDegree = q.natDegree :=
  natDegree_mul_leadingCoeff_inv q hq

theorem qm_degree (hq : q ≠ 0) : (qm q).degree = q.degree := degree_mul_leadingCoeff_inv q hq

theorem qm_ne_zero (hq : q ≠ 0) : qm q ≠ 0 := (qm_monic hq).ne_zero

theorem aeval_qm : aeval u (qm q) = (leadingCoeff q)⁻¹ • aeval u q := by
  rw [qm, map_mul, aeval_C, Algebra.smul_def, mul_comm]

theorem eval_qm_eq_zero {β : K} (hβ : q.eval β = 0) : (qm q).eval β = 0 := by
  rw [qm, eval_mul, hβ, zero_mul]

theorem eval_q_of_qm (hq : q ≠ 0) {β : K} (hβ : (qm q).eval β = 0) : q.eval β = 0 := by
  rw [qm, eval_mul, eval_C, mul_eq_zero] at hβ
  rcases hβ with h | h
  · exact h
  · exact absurd h (inv_ne_zero (leadingCoeff_ne_zero.mpr hq))

/-- The remainder modulo `qm q`. -/
def rem (q h : K[X]) : K[X] := h %ₘ qm q

theorem rem_eq_sub (hq : q ≠ 0) (h : K[X]) : rem q h = h - qm q * (h /ₘ qm q) :=
  modByMonic_eq_sub_mul_div h (qm_monic hq)

theorem dvd_sub_rem (hq : q ≠ 0) (h : K[X]) : qm q ∣ h - rem q h := by
  rw [rem_eq_sub hq]
  exact ⟨h /ₘ qm q, by ring⟩

theorem rem_add (a b : K[X]) : rem q (a + b) = rem q a + rem q b :=
  (modByMonicHom (qm q)).map_add a b

theorem rem_smul (c : K) (a : K[X]) : rem q (c • a) = c • rem q a :=
  (modByMonicHom (qm q)).map_smul c a

theorem rem_sub (a b : K[X]) : rem q (a - b) = rem q a - rem q b :=
  (modByMonicHom (qm q)).map_sub a b

theorem rem_eq_of_dvd_sub (hq : q ≠ 0) {a b : K[X]} (h : qm q ∣ a - b) : rem q a = rem q b := by
  have : rem q (a - b) = 0 := (modByMonic_eq_zero_iff_dvd (qm_monic hq)).mpr h
  rw [rem_sub, sub_eq_zero] at this
  exact this

theorem rem_mul_rem (hq : q ≠ 0) (a b : K[X]) : rem q (rem q a * b) = rem q (a * b) := by
  apply rem_eq_of_dvd_sub hq
  have : rem q a * b - a * b = -((a - rem q a) * b) := by ring
  rw [this, dvd_neg]
  exact (dvd_sub_rem hq a).mul_right b

theorem natDegree_rem_le (hq : q ≠ 0) (h : K[X]) : (rem q h).natDegree ≤ q.natDegree := by
  rw [← qm_natDegree hq]
  exact natDegree_modByMonic_le h (qm_monic hq)

theorem degree_rem_lt (hq : q ≠ 0) (h : K[X]) : (rem q h).degree < q.degree := by
  rw [← qm_degree hq]
  exact degree_modByMonic_lt h (qm_monic hq)

theorem natDegree_rem_lt (hq : q ≠ 0) (hδ : 0 < q.natDegree) (h : K[X]) :
    (rem q h).natDegree < q.natDegree := by
  by_cases h0 : rem q h = 0
  · rw [h0, natDegree_zero]; exact hδ
  · exact natDegree_lt_natDegree h0 (degree_rem_lt hq h)

theorem eval_rem {β : K} (hq : q ≠ 0) (hβ : q.eval β = 0) (h : K[X]) :
    (rem q h).eval β = h.eval β := by
  rw [rem_eq_sub hq, eval_sub, eval_mul, eval_qm_eq_zero hβ, zero_mul, sub_zero]

/-! ## Rows -/

/-- The row `w_j(h)` of the written proof: `h(u) u_j - [h X^(2^j)]_q(u)`, times the selector. -/
def row (q : K[X]) (u E : B) (j : ℕ) (h : K[X]) : B :=
  E * (aeval u h * u^(2^j) - aeval u (rem q (h * X^(2^j))))

theorem row_add (j : ℕ) (a b : K[X]) :
    row q u E j (a + b) = row q u E j a + row q u E j b := by
  unfold row
  rw [add_mul, rem_add, map_add, map_add]
  ring

theorem row_smul (j : ℕ) (c : K) (a : K[X]) : row q u E j (c • a) = c • row q u E j a := by
  unfold row
  rw [smul_mul_assoc, rem_smul, map_smul, map_smul, smul_mul_assoc, ← smul_sub, mul_smul_comm]

/-- The row of level `j` as a linear map in `h`. -/
def rowMap (q : K[X]) (u E : B) (j : ℕ) : K[X] →ₗ[K] B where
  toFun := row q u E j
  map_add' := row_add j
  map_smul' := row_smul j

theorem rowMap_apply (j : ℕ) (h : K[X]) : rowMap q u E j h = row q u E j h := rfl

/-- The recursion `eq:selectorm:step`: `w_{j+1}(h) = u_j w_j(h) + w_j([h X^(2^j)]_q)`. -/
theorem row_succ (hq : q ≠ 0) (j : ℕ) (h : K[X]) :
    row q u E (j+1) h = u^(2^j) * row q u E j h + row q u E j (rem q (h * X^(2^j))) := by
  unfold row
  have e1 : rem q (rem q (h * X^(2^j)) * X^(2^j)) = rem q (h * X^(2^(j+1))) := by
    rw [rem_mul_rem hq, mul_assoc, ← pow_add, ← two_mul, ← pow_succ']
  have e2 : u^(2^(j+1)) = u^(2^j) * u^(2^j) := by rw [← pow_add, ← two_mul, pow_succ']
  rw [e1, e2]
  ring

/-- The exceptional identity `eq:selectorm:top`. -/
theorem row_top (j i : ℕ) (hi : 1 ≤ i) :
    row q u E (j+1) (X^i) = u * row q u E (j+1) (X^(i-1)) +
      E * aeval u (X * rem q (X^(i-1) * X^(2^(j+1))) - rem q (X^i * X^(2^(j+1)))) := by
  unfold row
  have e : aeval u (X^i : K[X]) = u * aeval u (X^(i-1) : K[X]) := by
    rw [aeval_X_pow, aeval_X_pow, ← pow_succ', Nat.sub_add_cancel hi]
  rw [map_sub, map_mul, aeval_X, e]
  ring

/-! ## Membership of the rows -/

theorem multiple_mem (hD : Data k d u E Cl Low q) {p : K[X]} (dvd : qm q ∣ p)
    (deg : p.natDegree ≤ q.natDegree) : E * aeval u p ∈ Cl := by
  have hq := hD.hq
  have hmod : p %ₘ qm q = 0 := (modByMonic_eq_zero_iff_dvd (qm_monic hq)).mpr dvd
  have hp : p = qm q * (p /ₘ qm q) := by
    have := modByMonic_add_div p (qm_monic hq)
    rw [hmod, zero_add] at this
    exact this.symm
  have hdeg0 : (p /ₘ qm q).natDegree = 0 := by
    rw [natDegree_divByMonic p (qm_monic hq), qm_natDegree hq]
    omega
  have hc : p /ₘ qm q = C ((p /ₘ qm q).coeff 0) := eq_C_of_natDegree_eq_zero hdeg0
  rw [hp, hc, map_mul, aeval_C, aeval_qm, Algebra.smul_def]
  have : E * (algebraMap K B (leadingCoeff q)⁻¹ * aeval u q *
      algebraMap K B ((p /ₘ qm q).coeff 0)) =
      ((leadingCoeff q)⁻¹ * (p /ₘ qm q).coeff 0) • (E * aeval u q) := by
    rw [Algebra.smul_def, map_mul]
    ring
  rw [this]
  exact Cl.smul_mem _ hD.gen

theorem low_aeval (hD : Data k d u E Cl Low q) (g : K[X]) (hg : g.natDegree < 2^d) :
    E * aeval u g ∈ Low := by
  rw [aeval_eq_sum_range, Finset.mul_sum]
  apply Low.sum_mem
  intro i hi
  rw [mul_smul_comm]
  apply Low.smul_mem
  apply hD.low
  have : i ≤ 2^d := by
    have := Finset.mem_range.mp hi
    omega
  exact weight_le_of_le_two_pow hD.hd hD.hdk this

theorem natDegree_rem_lt_two_pow (hD : Data k d u E Cl Low q) (g : K[X]) :
    (rem q g).natDegree < 2^d := by
  by_cases h0 : rem q g = 0
  · rw [h0, natDegree_zero]; positivity
  · exact (natDegree_lt_natDegree h0 (degree_rem_lt hD.hq g)).trans_le hD.hdeg

theorem natDegree_X_mul_rem_le (hq : q ≠ 0) (a : K[X]) :
    (X * rem q a).natDegree ≤ q.natDegree := by
  by_cases h0 : rem q a = 0
  · rw [h0, mul_zero, natDegree_zero]; exact Nat.zero_le _
  · have := natDegree_lt_natDegree h0 (degree_rem_lt hq a)
    refine natDegree_mul_le.trans ?_
    rw [natDegree_X]
    omega

theorem row_zero_mem (hD : Data k d u E Cl Low q) {h : K[X]} (hh : h.natDegree < q.natDegree) :
    row q u E 0 h ∈ Cl := by
  unfold row
  rw [pow_zero, pow_one, pow_one]
  have : E * (aeval u h * u - aeval u (rem q (h * X))) = E * aeval u (h * X - rem q (h * X)) := by
    rw [map_sub, map_mul, aeval_X]
  rw [this]
  apply multiple_mem hD (dvd_sub_rem hD.hq _)
  refine (natDegree_sub_le _ _).trans (max_le ?_ (natDegree_rem_le hD.hq _))
  refine natDegree_mul_le.trans ?_
  rw [natDegree_X]
  omega

/-- A non-exceptional monomial row lies in `Low`. -/
theorem row_low (hD : Data k d u E Cl Low q) {j : ℕ} (hj : j ≤ k) {i : ℕ} (hi : i < 2^d)
    (hex : ¬ (i = 2^d - 1 ∧ d ≤ j)) : row q u E j (X^i) ∈ Low := by
  unfold row
  rw [aeval_X_pow, ← pow_add, mul_sub]
  exact Low.sub_mem (hD.low _ (weight_add_two_pow_le_of_lt hD.hd hD.hdk hi hj hex))
    (low_aeval hD _ (natDegree_rem_lt_two_pow hD _))

/-- Every row up to level `k` is derivable. -/
theorem rows_mem (hD : Data k d u E Cl Low q) :
    ∀ j ≤ k, ∀ h : K[X], h.natDegree < q.natDegree → row q u E j h ∈ Cl := by
  have hd := hD.hd
  have hdk := hD.hdk
  have hdeg := hD.hdeg
  intro j
  induction j with
  | zero => intro _ h hh; exact row_zero_mem hD hh
  | succ j ih =>
    intro hj h hh
    have hjk : j < k := by omega
    have ihj := ih hjk.le
    have hδ : 0 < q.natDegree := by omega
    -- non-exceptional monomials
    have nonex : ∀ i < q.natDegree, ¬ (i = 2^d - 1 ∧ d ≤ j) → row q u E (j+1) (X^i) ∈ Cl := by
      intro i hi hex
      rw [row_succ hD.hq]
      refine Cl.add_mem (hD.mul j hjk _ (ihj _ (by rw [natDegree_X_pow]; exact hi)) ?_)
        (ihj _ (natDegree_rem_lt hD.hq hδ _))
      exact row_low hD hjk.le (lt_of_lt_of_le hi hD.hdeg) hex
    have mono : ∀ i < q.natDegree, row q u E (j+1) (X^i) ∈ Cl := by
      intro i hi
      by_cases hex : i = 2^d - 1 ∧ d ≤ j
      · obtain ⟨rfl, hdj⟩ := hex
        have two_le : 2 ≤ 2^d := by
          have := Nat.one_lt_two_pow (by omega : d ≠ 0)
          omega
        rw [row_top j (2^d - 1) (by omega)]
        apply Cl.add_mem
        · have hprev : row q u E (j+1) (X^(2^d - 1 - 1)) ∈ Cl :=
            nonex _ (by omega) (by omega)
          have hlow : row q u E (j+1) (X^(2^d - 1 - 1)) ∈ Low := by
            unfold row
            rw [aeval_X_pow, ← pow_add, mul_sub]
            refine Low.sub_mem (hD.low _ ?_) (low_aeval hD _ (natDegree_rem_lt_two_pow hD _))
            have h1 := weight_add_two_pow_le k (j+1) (2^d - 1 - 1) hj
            have h2 : weight k (2^d - 1 - 1) ≤ d - 1 :=
              weight_le_pred (by omega) (by omega) hD.hdk
            split_ifs at h1 <;> omega
          have := hD.mul 0 (by omega) _ hprev hlow
          simpa using this
        · apply multiple_mem hD
          · have hab : (X : K[X]) * (X^(2^d - 1 - 1) * X^(2^(j+1))) = X^(2^d - 1) * X^(2^(j+1)) := by
              rw [← mul_assoc, ← pow_succ', Nat.sub_add_cancel (by omega : 1 ≤ 2^d - 1)]
            have h1 := (dvd_sub_rem hD.hq (X^(2^d - 1 - 1) * X^(2^(j+1)))).mul_left (X : K[X])
            have h2 := dvd_sub_rem hD.hq (X^(2^d - 1) * X^(2^(j+1)))
            have e : (X : K[X]) * rem q (X^(2^d - 1 - 1) * X^(2^(j+1))) -
                rem q (X^(2^d - 1) * X^(2^(j+1))) =
                (X^(2^d - 1) * X^(2^(j+1)) - rem q (X^(2^d - 1) * X^(2^(j+1)))) -
                  X * (X^(2^d - 1 - 1) * X^(2^(j+1)) - rem q (X^(2^d - 1 - 1) * X^(2^(j+1)))) := by
              rw [← hab]; ring
            rw [e]
            exact dvd_sub h2 h1
          · exact (natDegree_sub_le _ _).trans
              (max_le (natDegree_X_mul_rem_le hD.hq _) (natDegree_rem_le hD.hq _))
      · exact nonex i hi hex
    -- linearity
    have expand : h = ∑ i ∈ Finset.range q.natDegree, (h.coeff i) • (X^i : K[X]) := by
      conv_lhs => rw [as_sum_range' h q.natDegree hh]
      apply Finset.sum_congr rfl
      intro i _
      rw [smul_eq_C_mul, C_mul_X_pow_eq_monomial]
    rw [expand, ← rowMap_apply, map_sum]
    apply Cl.sum_mem
    intro i hi
    rw [map_smul, rowMap_apply]
    exact Cl.smul_mem _ (mono i (Finset.mem_range.mp hi))

/-! ## Level `k`: the multiples of the gcd -/

open scoped Classical in
/-- A polynomial that vanishes on the roots of `q` among the `N`-th roots of unity is a
multiple of `gcd (q, X^N - 1)`, when the field contains a primitive `N`-th root of unity. -/
theorem gcd_dvd_of_vanish {N : ℕ} {ζ : K} (root : IsPrimitiveRoot ζ N) (hN : 0 < N)
    (q p : K[X]) (hq : q ≠ 0) (hp : ∀ β : K, β^N = 1 → q.eval β = 0 → p.eval β = 0) :
    EuclideanDomain.gcd q (X^N - 1) ∣ p := by
  classical
  by_cases hp0 : p = 0
  · rw [hp0]; exact dvd_zero _
  set z := EuclideanDomain.gcd q (X^N - 1) with hz
  have big_eq : (X^N - 1 : K[X]) = X^N - C 1 := by rw [C_1]
  have big_ne : (X^N - 1 : K[X]) ≠ 0 := by rw [big_eq]; exact X_pow_sub_C_ne_zero hN 1
  have big_roots : (X^N - 1 : K[X]).roots = nthRoots N (1 : K) := by rw [big_eq]; rfl
  have big_splits : Splits (RingHom.id K) (X^N - 1 : K[X]) := by
    rw [splits_iff_card_roots, big_roots, big_eq, natDegree_X_pow_sub_C]
    exact root.card_nthRoots_one
  have zdvd : z ∣ X^N - 1 := EuclideanDomain.gcd_dvd_right _ _
  have zq : z ∣ q := EuclideanDomain.gcd_dvd_left _ _
  have zne : z ≠ 0 := fun h => hq (EuclideanDomain.gcd_eq_zero_iff.mp h).1
  have zsplits : Splits (RingHom.id K) z := splits_of_splits_of_dvd _ big_ne big_splits zdvd
  have zcard : Multiset.card z.roots = z.natDegree := splits_iff_card_roots.mp zsplits
  have zle : z.roots ≤ (X^N - 1 : K[X]).roots := roots.le_of_dvd big_ne zdvd
  have znodup : z.roots.Nodup := by
    rw [big_roots] at zle
    exact Multiset.nodup_of_le zle root.nthRoots_one_nodup
  have sub : z.roots ≤ p.roots := by
    rw [Multiset.le_iff_subset znodup]
    intro β hβ
    have hβz : z.eval β = 0 := (mem_roots zne).mp hβ
    have hβN : β^N = 1 := by
      have h := Multiset.mem_of_le zle hβ
      rw [big_roots] at h
      exact (mem_nthRoots hN).mp h
    exact (mem_roots hp0).mpr (hp β hβN (eval_eq_zero_of_dvd_of_eval_eq_zero zq hβz))
  have prod_dvd : (z.roots.map fun a => X - C a).prod ∣ p :=
    (Multiset.prod_X_sub_C_dvd_iff_le_roots hp0 _).mpr sub
  have zeq : C z.leadingCoeff * (z.roots.map fun a => X - C a).prod = z :=
    C_leadingCoeff_mul_prod_multiset_X_sub_C zcard
  have lcne : z.leadingCoeff ≠ 0 := leadingCoeff_ne_zero.mpr zne
  have zP : z ∣ (z.roots.map fun a => X - C a).prod := by
    refine ⟨C z.leadingCoeff⁻¹, ?_⟩
    calc (z.roots.map fun a => X - C a).prod
        = C z.leadingCoeff⁻¹ * (C z.leadingCoeff * (z.roots.map fun a => X - C a).prod) := by
          rw [← mul_assoc, ← C_mul, inv_mul_cancel₀ lcne, C_1, one_mul]
      _ = z * C z.leadingCoeff⁻¹ := by rw [zeq, mul_comm]
  exact zP.trans prod_dvd

/-- Part (a) and the vanishing half of part (b) of the one-block lemma: the selector times
any polynomial of degree at most `deg q` that vanishes on the fibre of `q` is derivable. -/
theorem vanishing_mem (hD : Data k d u E Cl Low q) {ζ : K} (root : IsPrimitiveRoot ζ (2^k))
    (p : K[X]) (deg : p.natDegree ≤ q.natDegree)
    (vanish : ∀ β : K, β^2^k = 1 → q.eval β = 0 → p.eval β = 0) : E * aeval u p ∈ Cl := by
  classical
  have hq := hD.hq
  have hmon := qm_monic hq
  have split : E * aeval u p = E * aeval u (rem q p) + E * aeval u (p - rem q p) := by
    rw [← mul_add, ← map_add]
    congr 2
    ring
  rw [split]
  refine Cl.add_mem ?_ (multiple_mem hD (dvd_sub_rem hq p)
    ((natDegree_sub_le _ _).trans (max_le deg (natDegree_rem_le hq p))))
  by_cases h0 : rem q p = 0
  · rw [h0, map_zero, mul_zero]
    exact Cl.zero_mem
  set p₀ := rem q p with hp₀
  have hp₀deg : p₀.degree < (qm q).degree := degree_modByMonic_lt p hmon
  have hδ : 0 < q.natDegree := by
    have h1 : (0 : WithBot ℕ) ≤ p₀.degree := zero_le_degree_iff.mpr h0
    have h2 : (0 : WithBot ℕ) < q.degree := by
      rw [← qm_degree hq]
      exact lt_of_le_of_lt h1 hp₀deg
    exact natDegree_pos_iff_degree_pos.mpr h2
  have hvan₀ : ∀ β : K, β^2^k = 1 → (qm q).eval β = 0 → p₀.eval β = 0 := by
    intro β hβ hqβ
    have hqβ' := eval_q_of_qm hq hqβ
    rw [hp₀, eval_rem hq hqβ']
    exact vanish β hβ hqβ'
  obtain ⟨s, hs⟩ := gcd_dvd_of_vanish root (by positivity) (qm q) p₀ (qm_ne_zero hq) hvan₀
  set z := EuclideanDomain.gcd (qm q) (X^(2^k) - 1) with hz
  have bez : z = qm q * EuclideanDomain.gcdA (qm q) (X^(2^k) - 1) +
      (X^(2^k) - 1) * EuclideanDomain.gcdB (qm q) (X^(2^k) - 1) :=
    EuclideanDomain.gcd_eq_gcd_ab _ _
  set a := EuclideanDomain.gcdA (qm q) (X^(2^k) - 1)
  set b := EuclideanDomain.gcdB (qm q) (X^(2^k) - 1)
  set h' := rem q (-(b * s)) with hh'
  have key : h' - rem q (h' * X^(2^k)) = p₀ := by
    have e1 := rem_eq_sub hq (h' * X^(2^k))
    have e2 := rem_eq_sub hq (-(b * s))
    have lhs_self : rem q (h' - rem q (h' * X^(2^k))) = h' - rem q (h' * X^(2^k)) := by
      apply (modByMonic_eq_self_iff hmon).mpr
      refine lt_of_le_of_lt (degree_sub_le _ _) (max_lt ?_ ?_)
      · rw [hh']; exact degree_modByMonic_lt _ hmon
      · exact degree_modByMonic_lt _ hmon
    have rhs_self : rem q p₀ = p₀ := (modByMonic_eq_self_iff hmon).mpr hp₀deg
    rw [← lhs_self, ← rhs_self]
    apply rem_eq_of_dvd_sub hq
    refine ⟨(h' * X^(2^k) /ₘ qm q) - (-(b * s) /ₘ qm q) * (1 - X^(2^k)) - a * s, ?_⟩
    rw [← hh'] at e2
    linear_combination (-1 : K[X]) * e1 + (1 - X^(2^k)) * e2 - hs - s * bez
  have hrow := rows_mem hD k le_rfl h' (natDegree_rem_lt hq hδ _)
  have : row q u E k h' = E * aeval u p₀ := by
    unfold row
    rw [hD.period, mul_one, ← map_sub, key]
  rw [← this]
  exact hrow

/-- Part (b) of the one-block lemma: for `i < deg q`, `j < k` and any `f` of degree at most
`deg q` with `f(β) = β^(i + 2^j)` on the fibre, the correction `E (u^i u_j - f(u))` is
derivable. -/
theorem correction_mem (hD : Data k d u E Cl Low q) {ζ : K} (root : IsPrimitiveRoot ζ (2^k))
    {j : ℕ} (hj : j < k) {i : ℕ} (hi : i < q.natDegree) (f : K[X])
    (hf : f.natDegree ≤ q.natDegree)
    (hval : ∀ β : K, β^2^k = 1 → q.eval β = 0 → f.eval β = β^(i + 2^j)) :
    E * (u^i * u^(2^j) - aeval u f) ∈ Cl := by
  have hrow := rows_mem hD j hj.le (X^i) (by rw [natDegree_X_pow]; exact hi)
  have hvan := vanishing_mem hD root (rem q (X^i * X^(2^j)) - f)
    ((natDegree_sub_le _ _).trans (max_le (natDegree_rem_le hD.hq _) hf))
    (by
      intro β hβ hqβ
      rw [eval_sub, eval_rem hD.hq hqβ, hval β hβ hqβ, eval_mul, eval_pow, eval_pow, eval_X,
        ← pow_add, sub_self])
  have : E * (u^i * u^(2^j) - aeval u f) =
      row q u E j (X^i) + E * aeval u (rem q (X^i * X^(2^j)) - f) := by
    unfold row
    rw [aeval_X_pow, map_sub]
    ring
  rw [this]
  exact Cl.add_mem hrow hvan

end ICFallDegrees.SelectorOneBlock

/-
Like `ChainMonomialDegree`, this module is deliberately not in the root import or
`Audit.lean`: adding it would change the digest pinned in
`experiments/ic-lean/verification.json`. The `#print axioms` lines are kept here instead.
-/
#print axioms ICFallDegrees.SelectorOneBlock.rows_mem
#print axioms ICFallDegrees.SelectorOneBlock.vanishing_mem
#print axioms ICFallDegrees.SelectorOneBlock.correction_mem
