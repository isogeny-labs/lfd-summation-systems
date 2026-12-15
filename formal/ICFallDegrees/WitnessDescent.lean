import ICFallDegrees.ProductDescent

/-!
Direct form of the two-witness descent. The finite response table specifies
which exceptional lift is left after a selected multiplication. The instance
must supply the expansions and links for the ordinary lifts. The argument
uses no quotient representation, field operations or matrix rank.
-/
namespace ICFallDegrees.TopStep.WitnessDescent

open ProductDescent

/-- Columns of the two forward responses in witnesses.md.
A blank column has no exceptional term. -/
def response (r : Bool) (j : Fin 5) : Option (Fin 5) :=
  match r, j.val with
  | false, 2 => some 0
  | false, 3 => some 1
  | false, 4 => some 2
  | true, 2 => some 3
  | true, 3 => some 4
  | _, _ => none

theorem coverage : ∀ a : Fin 5, ∃ r j, response r j = some a := by
  intro a
  match a with
  | ⟨0,_⟩ => exact ⟨false,2,rfl⟩
  | ⟨1,_⟩ => exact ⟨false,3,rfl⟩
  | ⟨2,_⟩ => exact ⟨false,4,rfl⟩
  | ⟨3,_⟩ => exact ⟨true,2,rfl⟩
  | ⟨4,_⟩ => exact ⟨true,3,rfl⟩
  | ⟨_+5,h⟩ => exact False.elim (Nat.not_lt_of_ge (Nat.le_add_left 5 _) h)

/-- X is the block of the exceptional set, L the multiplier's block.
The auxiliary block works also when X = L. -/
theorem auxiliary : ∀ X L : Fin 5, ∃ Y : Fin 5, X ≠ Y ∧ L ≠ Y := by
  intro X L
  by_cases x : X = 0
  · subst X
    by_cases l : L = 1
    · subst L; exact ⟨2, by decide, by decide⟩
    · exact ⟨1, by decide, l⟩
  by_cases l : L = 0
  · subst L
    by_cases x' : X = 1
    · subst X; exact ⟨2, by decide, by decide⟩
    · exact ⟨1, x', by decide⟩
  exact ⟨0, x, l⟩

variable {K I V B : Type} {A : Ops I K V} {input low inside U : V → Prop}

/-- All terms that can be discarded in an exceptional expansion. -/
inductive Correction (A : Ops I K V) (input low : V → Prop)
    (basis : B → V) (ordinary : B → Prop) : V → Prop where
  | zero : Correction A input low basis ordinary A.zero
  | lower {x} : Reach A input low x → low x → Correction A input low basis ordinary x
  | lift (b) : ordinary b → Correction A input low basis ordinary (basis b)
  | add {x y} : Correction A input low basis ordinary x →
      Correction A input low basis ordinary y → Correction A input low basis ordinary (A.add x y)
  | scale (c) {x} : Correction A input low basis ordinary x →
      Correction A input low basis ordinary (A.scale c x)

variable {basis : B → V} {ordinary : B → Prop}

theorem controlled (linear : Linear A U)
    (includeW : ∀ {x}, Reach A input low x → U x)
    (known : ∀ b, ordinary b → ∀ i, U (A.step i (basis b)))
    {x} (h : Correction A input low basis ordinary x) (i : I) :
    U (A.step i x) := by
  induction h with
  | zero => rw [A.zero_map]; exact linear.zero
  | lower hx l => exact includeW (.step i hx l)
  | lift b hb => exact known b hb i
  | add _ _ h k => rw [A.add_map]; exact linear.add h k
  | scale c _ h => rw [A.scale_map]; exact linear.scale c h

/-- An exceptional term can remain only on filling the single hole
in Y. A high multiplier has no low index. -/
def select (Y L : Fin 5) (r : Bool) (j : Option (Fin 5)) : Option (Fin 5) :=
  if L = Y then j.bind (response r) else none

/-- A retained bit a labels the complement of a four-set in X.
The expansion is the instance-specific response and support calculation.
The correction may depend on the multiplier; it need not be zero. -/
structure Data (A : Ops I K V) (input low : V → Prop)
    (basis : B → V) (ordinary : B → Prop) where
  owner : I → Fin 5
  index : I → Option (Fin 5)
  bit : Fin 5 → Fin 5 → I
  bit_owner : ∀ Y j, owner (bit Y j) = Y
  bit_index : ∀ Y j, index (bit Y j) = some j
  exceptional : Fin 5 → Fin 5 → B
  classify : ∀ b, ordinary b ∨ ∃ X a, b = exceptional X a
  row : Fin 5 → Fin 5 → Bool → V
  expansion : ∀ X Y, X ≠ Y → ∀ r i,
    ∃ c, Correction A input low basis ordinary c ∧
      A.step i (row X Y r) =
        match select Y (owner i) r (index i) with
        | none => c
        | some a => A.add (basis (exceptional X a)) c

/-- Pick Y after the multiplier is given. Thus the reverse order
contains only a correction, even for a multiplier in X. -/
theorem all_products (linear : Linear A U)
    (includeW : ∀ {x}, Reach A input low x → U x)
    (known : ∀ b, ordinary b → ∀ i, U (A.step i (basis b)))
    (d : Data A input low basis ordinary) (b : B) (i : I) :
    U (A.step i (basis b)) := by
  rcases d.classify b with hb | ⟨X,a,rfl⟩
  · exact known b hb i
  obtain ⟨r,j,sel⟩ := coverage a
  obtain ⟨Y,xy,iy⟩ := auxiliary X (d.owner i)
  obtain ⟨c,hc,h⟩ := d.expansion X Y xy r (d.bit Y j)
  obtain ⟨e,he,g⟩ := d.expansion X Y xy r i
  have fwd : select Y (d.owner (d.bit Y j)) r (d.index (d.bit Y j)) = some a := by
    rw [d.bit_owner, d.bit_index, select, if_pos rfl]
    exact sel
  rw [fwd] at h
  rw [select, if_neg iy] at g
  have q : Correction A input low basis ordinary (A.step i (d.row X Y r)) := by
    rw [g]
    exact he
  have t := controlled linear includeW known q (d.bit Y j)
  rw [A.commute (d.bit Y j) i, h, A.add_map] at t
  exact linear.sub_add t (controlled linear includeW known hc i)

/-- Expansion in all the lifts up to a legal residual implies the
spanning hypothesis of the budget lemma. -/
theorem span_of_expansion
    (expand : ∀ x, Reach A input low x → ∃ row, Expansion A input low basis x row)
    (T : V → Prop) (linear : Linear A T)
    (lower : ∀ x, Reach A input low x → low x → T x)
    (lifts : ∀ b, T (basis b)) (x : V) (hx : Reach A input low x) : T x := by
  obtain ⟨row,a,ha,la,rfl⟩ := expand x hx
  apply linear.add _ (lower a ha la)
  clear hx
  induction row with
  | nil => exact linear.zero
  | cons c tail ih =>
    obtain ⟨k,b⟩ := c
    exact linear.add (linear.scale k (lifts b)) ih

theorem descend (linear : Linear A U)
    (includeW : ∀ {x}, Reach A input low x → U x)
    (intersection : ∀ {x}, U x → inside x → Reach A input low x)
    (expand : ∀ x, Reach A input low x → ∃ row, Expansion A input low basis x row)
    (links : ∀ b, ordinary b → ∀ i, Link (Adj A (Reach A input low) low basis)
      (fun q => U (A.step q.1 (basis q.2))) (i,b))
    (d : Data A input low basis ordinary)
    {x} (hx : Reach A input inside x) (deg : inside x) :
    Reach A input low x := by
  have known := fun b hb i => linked_product linear includeW (links b hb i)
  exact lower_step basis U linear includeW intersection (span_of_expansion expand)
    (fun p => .root p (all_products linear includeW known d p.2 p.1)) hx deg

end ICFallDegrees.TopStep.WitnessDescent

#print axioms ICFallDegrees.TopStep.WitnessDescent.descend
