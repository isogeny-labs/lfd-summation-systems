/-!
A budget lemma for linear closures. No dependency on a particular choice of
normal forms. The operations in a chain quotient are addition, scalar action,
and multiplication by a coordinate. The predicates describe degree filters.
-/
namespace ICFallDegrees.TopStep
universe u v w

structure Ops (I : Type u) (K : Type v) (V : Type w) where
  zero : V
  add : V → V → V
  scale : K → V → V
  step : I → V → V
  zero_map : ∀ i, step i zero = zero
  add_map : ∀ i a b, step i (add a b) = add (step i a) (step i b)
  scale_map : ∀ i c a, step i (scale c a) = scale c (step i a)
  commute : ∀ i j a, step i (step j a) = step j (step i a)
  square : ∀ i, (∀ a, step i (step i a) = a) ∨
    ∃ j, ∀ a, step i (step i a) = step j a
  restore : ∀ c, ∃ d, ∀ a b, add (add a (scale c b)) (scale d b) = a

variable {I : Type u} {K : Type v} {V : Type w} (A : Ops I K V)

/-- Inputs are already reduced. Only the coordinate rule checks a budget. -/
inductive Reach (input low : V → Prop) : V → Prop where
  | inputRow {a} : input a → Reach input low a
  | zero : Reach input low A.zero
  | add {a b} : Reach input low a → Reach input low b → Reach input low (A.add a b)
  | scale (c : K) {a} : Reach input low a → Reach input low (A.scale c a)
  | step (i : I) {a} : Reach input low a → low a → Reach input low (A.step i a)

variable {A} {input low : V → Prop}

/-- If the filter has a single top coordinate, cancel it against any pivot.
In the squarefree basis this is elimination on the full product coefficient. -/
theorem unrestricted
    (start : ∀ a, input a → low a)
    (pivot : ∀ a b, ¬ low b → ∃ c, low (A.add a (A.scale c b)))
    {a} (ha : Reach A input low a) (i : I) : Reach A input low (A.step i a) := by
  induction ha with
  | inputRow h => exact .step i (.inputRow h) (start _ h)
  | zero => rw [A.zero_map]; exact .zero
  | add _ _ h k => rw [A.add_map]; exact .add h k
  | scale c _ h => rw [A.scale_map]; exact .scale c h
  | @step j y hy ly _ =>
    by_cases h : low (A.step i y)
    · rw [A.commute]; exact .step j (.step i hy ly) h
    have sq : Reach A input low (A.step i (A.step i y)) := by
      rcases A.square i with hsq | ⟨l, hsq⟩
      · rw [hsq]; exact hy
      · rw [hsq]; exact .step l hy ly
    obtain ⟨c, hc⟩ := pivot (A.step j y) _ h
    obtain ⟨d, hd⟩ := A.restore c
    have z : Reach A input low (A.step i (A.add (A.step j y) (A.scale c (A.step i y)))) :=
      .step i (.add (.step j hy ly) (.scale c (.step i hy ly))) hc
    rw [A.add_map, A.scale_map] at z
    have r := Reach.add z (.scale d sq)
    rw [hd] at r
    exact r

theorem collapse
    (start : ∀ a, input a → low a)
    (pivot : ∀ a b, ¬ low b → ∃ c, low (A.add a (A.scale c b)))
    {a} (ha : Reach A input (fun _ => True) a) : Reach A input low a := by
  induction ha with
  | inputRow h => exact .inputRow h
  | zero => exact .zero
  | add _ _ h k => exact .add h k
  | scale c _ h => exact .scale c h
  | step i _ _ h => exact unrestricted start pivot h i

end ICFallDegrees.TopStep

namespace ICFallDegrees.TopStep
variable {I K V B : Type} {A : Ops I K V}
variable {input low inside : V → Prop}

/-- A subspace closed under the two linear operations used by Reach. -/
structure Linear (A : Ops I K V) (W : V → Prop) : Prop where
  zero : W A.zero
  add : ∀ {x y}, W x → W y → W (A.add x y)
  scale : ∀ c {x}, W x → W (A.scale c x)
  sub_add : ∀ {x y}, W (A.add x y) → W y → W x

/-- A leg (i,b) denotes the formal product of variable i with a lift of
degree-D monomial b. Two legs are adjacent when a common row one degree
lower realizes them in opposite orders, up to lower-degree residuals. -/
def Adj (A : Ops I K V) (W low : V → Prop) (basis : B → V) (p q : I × B) : Prop :=
  ∃ y a b, W y ∧ low y ∧ W a ∧ low a ∧ W b ∧ low b ∧
    basis p.2 = A.add (A.step q.1 y) a ∧ basis q.2 = A.add (A.step p.1 y) b

inductive Link (rel : (I × B) → (I × B) → Prop) (s : I × B → Prop) : I × B → Prop where
  | root (p : I × B) (h : s p) : Link rel s p
  | next {p q} : rel p q → Link rel s q → Link rel s p

/-- Transport a product along a chain of equal leading
monomials, using a legal residual at both ends of each edge. -/
theorem linked_product {basis : B → V} (linear : Linear A U)
    (includeW : ∀ {x}, Reach A input low x → U x) {p : I × B}
    (h : Link (Adj A (Reach A input low) low basis)
      (fun q => U (A.step q.1 (basis q.2))) p) :
    U (A.step p.1 (basis p.2)) := by
  induction h with
  | root _ h => exact h
  | @next p q edge _ ih =>
    obtain ⟨y, a, b, _, _, ha, la, hb, lb, ep, eq⟩ := edge
    rw [eq, A.add_map, A.commute q.1 p.1] at ih
    rw [ep, A.add_map]
    exact linear.add (linear.sub_add ih (includeW (.step q.1 hb lb)))
      (includeW (.step p.1 ha la))

/-- To lower a budget, it suffices to check lifts of one representative per
link component. W is the closure at D and U adds the chosen D+1 pivots.
The intersection and spanning hypotheses are ordinary echelon conditions. -/
theorem lower_step
    (basis : B → V) (U : V → Prop)
    (linear : Linear A U)
    (includeW : ∀ {x}, Reach A input low x → U x)
    (intersection : ∀ {x}, U x → inside x → Reach A input low x)
    (spanning : ∀ P : V → Prop, Linear A P →
      (∀ x, Reach A input low x → low x → P x) →
      (∀ b, P (basis b)) → ∀ x, Reach A input low x → P x)
    (links : ∀ p, Link (Adj A (Reach A input low) low basis)
      (fun q => U (A.step q.1 (basis q.2))) p)
    {x} (hx : Reach A input inside x) (deg : inside x) :
    Reach A input low x := by
  have legs : ∀ p : I × B, U (A.step p.1 (basis p.2)) := by
    exact fun p => linked_product linear includeW (links p)
  have step : ∀ i x, Reach A input low x → U (A.step i x) := by
    intro i
    apply spanning (fun x => U (A.step i x))
    · constructor
      · rw [A.zero_map]; exact linear.zero
      · intro x y h k; rw [A.add_map]; exact linear.add h k
      · intro c x h; rw [A.scale_map]; exact linear.scale c h
      · intro x y h k; rw [A.add_map] at h; exact linear.sub_add h k
    · intro x h l; exact includeW (.step i h l)
    · intro b; exact legs (i,b)
  apply intersection _ deg
  clear deg
  induction hx with
  | inputRow h => exact includeW (.inputRow h)
  | zero => exact linear.zero
  | add _ _ h k => exact linear.add h k
  | scale c _ h => exact linear.scale c h
  | step i _ l h => exact step i _ (intersection h l)

end ICFallDegrees.TopStep

#print axioms ICFallDegrees.TopStep.collapse
#print axioms ICFallDegrees.TopStep.lower_step
