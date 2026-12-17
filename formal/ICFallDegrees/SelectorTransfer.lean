/-!
The budget-sensitive part of the higher-summand univariate selector proof.
V models the cyclic algebra and R the algebra modulo the fibre polynomial.
The two spaces have genuinely different multiplication operators.
-/
namespace ICFallDegrees.SelectorTransfer

/-- Number of ones in the low r digits. -/
def cost : Nat → Nat → Nat
  | 0, _ => 0
  | r+1, j => cost r (j/2) + j%2

theorem cost_le (r j : Nat) : cost r j ≤ r := by
  induction r generalizing j with
  | zero => exact Nat.le_refl 0
  | succ r ih =>
    rw [cost]
    have := ih (j/2)
    omega

theorem cost_full {r j : Nat} (small : j < 2^r) (full : cost r j = r) :
    j+1 = 2^r := by
  induction r generalizing j with
  | zero =>
    rw [Nat.pow_zero] at *
    omega
  | succ r ih =>
    rw [Nat.pow_succ] at small ⊢
    rw [cost] at full
    have := cost_le r (j/2)
    have prev := ih (j := j/2) (by omega) (by omega)
    omega

/-- The source in a horizontal step cannot contain every low bit. -/
theorem room {r d j : Nat} (bound : d ≤ 2^r) (next : j+1 < d) :
    cost r j + 1 ≤ r := by
  have cap := cost_le r j
  by_cases eq : cost r j = r
  · have bad := cost_full (j := j) (r := r) (by omega) eq
    omega
  omega

/-- Linear extension from a list of powers, given as a generation rule.
This avoids choosing coordinates for the coefficient field. -/
inductive Span {K R : Type} (zero : R) (add : R → R → R) (scale : K → R → R)
    (basis : Nat → R) (d : Nat) : R → Prop where
  | nil : Span zero add scale basis d zero
  | gen (j) : j < d → Span zero add scale basis d (basis j)
  | plus {a b} : Span zero add scale basis d a → Span zero add scale basis d b →
      Span zero add scale basis d (add a b)
  | mul (c) {a} : Span zero add scale basis d a → Span zero add scale basis d (scale c a)

structure Ops (K R V : Type) (r d k : Nat) where
  zero : R
  add : R → R → R
  scale : K → R → R
  power : Nat → R
  rep : R → V
  bit : Nat → V → V
  act : Nat → R → R
  weight : V → Nat
  /- Rel v w means v−w belongs to the closure at local budget r+1. -/
  Rel : V → V → Prop
  trans : ∀ {a b c}, Rel a b → Rel b c → Rel a c
  charge : ∀ {a b}, Rel a b → weight a ≤ r → weight b ≤ r →
    ∀ i, i < k → Rel (bit i a) (bit i b)
  low : ∀ a, weight (rep a) ≤ r
  unit_cost : ∀ i, i < k → weight (bit i (rep (power 0))) ≤ 1
  power_cost : ∀ i, i ≤ k → ∀ j, j < d →
    weight (bit i (rep (power j))) ≤ cost r j + 1
  /- Cyclic powers, including the wrap to identity for bit k. -/
  commute : ∀ i, i ≤ k → ∀ v, bit 0 (bit i v) = bit i (bit 0 v)
  twice : ∀ i, i < k → ∀ v, bit i (bit i v) = bit (i+1) v
  wrap : ∀ v, bit k v = v
  /- Remainder powers do not wrap at k. -/
  commuteR : ∀ i, i ≤ k → ∀ a, act 0 (act i a) = act i (act 0 a)
  twiceR : ∀ i, i < k → ∀ a, act i (act i a) = act (i+1) a
  shift : ∀ j, j+1 < d → bit 0 (rep (power j)) = rep (power (j+1))
  shiftR : ∀ j, j+1 < d → act 0 (power j) = power (j+1)
  /- The only polynomial division premise. For degree < d, the correction
  on multiplying by X is a scalar multiple of the monic generator. -/
  base : ∀ a, Rel (bit 0 (rep a)) (rep (act 0 a))
  /- Elementary linearity and spanning of the remainder basis. -/
  span : ∀ a, Span zero add scale power d a
  linearZero : ∀ i, Rel (bit i (rep zero)) (rep (act i zero))
  linearAdd : ∀ i a b,
    Rel (bit i (rep a)) (rep (act i a)) → Rel (bit i (rep b)) (rep (act i b)) →
    Rel (bit i (rep (add a b))) (rep (act i (add a b)))
  linearScale : ∀ i c a, Rel (bit i (rep a)) (rep (act i a)) →
    Rel (bit i (rep (scale c a))) (rep (act i (scale c a)))

variable {K R V : Type} {r d k : Nat} (A : Ops K R V r d k)

def Good (i : Nat) (a : R) : Prop := A.Rel (A.bit i (A.rep a)) (A.rep (A.act i a))

/-- Only the source of a horizontal step must have room. -/
theorem across (depth : 0 < k) (bound : d ≤ 2^r) (i : Nat) (hi : i ≤ k)
    (first : Good A i (A.power 0)) :
    ∀ j, j < d → Good A i (A.power j) := by
  intro j
  induction j with
  | zero => exact fun _ => first
  | succ j ih =>
    intro hj
    have before := Nat.lt_trans (Nat.lt_succ_self j) hj
    have wt := Nat.le_trans (A.power_cost i hi j before) (room bound hj)
    have z := A.charge (ih before) wt (A.low _) 0 depth
    have h := A.trans z (A.base _)
    rw [A.commute i hi, A.shift j hj, A.commuteR i hi, A.shiftR j hj] at h
    exact h

theorem entire (depth : 0 < k) (bound : d ≤ 2^r) (i : Nat) (hi : i ≤ k)
    (first : Good A i (A.power 0)) (a : R) : Good A i a := by
  induction A.span a with
  | nil => exact A.linearZero i
  | gen j hj => exact across A depth bound i hi first j hj
  | plus _ _ h g => exact A.linearAdd i _ _ h g
  | mul c _ h => exact A.linearScale i c _ h

/-- Squaring charges only the first column. The second correction uses
linearity at the same index, even when the final column has weight r+1. -/
theorem all_bits (positive : 0 < r) (depth : 0 < k) (bound : d ≤ 2^r) :
    ∀ i, i ≤ k → ∀ a, Good A i a := by
  intro i
  induction i with
  | zero => exact fun _ a => A.base a
  | succ i ih =>
    intro hi
    have prev := ih (Nat.le_of_succ_le hi)
    have wt := Nat.le_trans (A.unit_cost i hi) positive
    have z := A.charge (prev (A.power 0)) wt (A.low _) i hi
    have h := A.trans z (prev (A.act i (A.power 0)))
    rw [A.twice i hi, A.twiceR i hi] at h
    exact entire A depth bound (i+1) hi h

theorem terminal (positive : 0 < r) (depth : 0 < k) (bound : d ≤ 2^r) (a : R) :
    A.Rel (A.rep a) (A.rep (A.act k a)) := by
  have h := all_bits A positive depth bound k (Nat.le_refl _) a
  unfold Good at h
  rw [A.wrap] at h
  exact h

/-- In the specialization, P takes the remainder modulo the fibre gcd.
The image premise is Bézout in R, not a closure hypothesis. -/
structure Residues (A : Ops K R V r d k) where
  P : R → R
  image : ∀ a, ∃ b, A.add a (A.act k b) = A.add (P a) b
  transfer : ∀ a b c e, A.add a e = A.add b c →
    A.Rel (A.rep c) (A.rep e) → A.Rel (A.rep a) (A.rep b)

variable (G : Residues A)

theorem project (positive : 0 < r) (depth : 0 < k) (bound : d ≤ 2^r) (a : R) :
    A.Rel (A.rep a) (A.rep (G.P a)) := by
  obtain ⟨b,h⟩ := G.image a
  exact G.transfer _ _ _ _ h (terminal A positive depth bound b)

theorem correction (positive : 0 < r) (depth : 0 < k) (bound : d ≤ 2^r)
    (i : Nat) (hi : i < k) (a : R) :
    A.Rel (A.bit i (A.rep a)) (A.rep (G.P (A.act i a))) :=
  A.trans (all_bits A positive depth bound i (Nat.le_of_lt hi) a)
    (project A G positive depth bound _)

end ICFallDegrees.SelectorTransfer

#print axioms ICFallDegrees.SelectorTransfer.room
#print axioms ICFallDegrees.SelectorTransfer.all_bits
#print axioms ICFallDegrees.SelectorTransfer.terminal
#print axioms ICFallDegrees.SelectorTransfer.correction
