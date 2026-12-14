import ICFallDegrees.WitnessCheck

/-! Route checked scalar coefficients into the two-witness budget argument.
The chain-specific hypotheses are isolated in Instance. -/
namespace ICFallDegrees.CheckedDescent
open CarrySupport WitnessCheck TopStep TopStep.WitnessDescent

def Box (x y z u v : Nat) : Prop := x < 31 ∧ y < 31 ∧ z < 31 ∧ u < 17 ∧ v < 17

variable {p : Nat} {f : Tensor} {w : List Shift} {r : Bool}
variable {x y z u v : Nat}

theorem in_box (nz : convolution p f w x y z u v ≠ 0) : Box x y z u v := by
  apply Classical.byContradiction
  intro outside
  have empty : ∀ s : Shift, term f x y z u v s = 0 := by
    intro s
    have hi := s.i.isLt
    have hj := s.j.isLt
    have hk := s.k.isLt
    unfold Box at outside
    unfold term
    split
    · omega
    · rfl
  have total : ∀ l : List Shift, l.foldl (fun acc s => acc + term f x y z u v s) 0 = 0 := by
    intro l
    induction l with
    | nil => rfl
    | cons s tail ih => rw [List.foldl_cons, empty s, Nat.add_zero, ih]
  exact nz (by rw [convolution, total, Nat.zero_mod])

/-- This predicate has no box restriction. Only nonzero terms are relevant. -/
def Supported (g : Tensor) : Prop :=
  ∀ x y z u v, g x y z u v ≠ 0 → Survives x y z u v

theorem supported (ok : check (convolution p f w) r = true) :
    Supported (convolution p f w) := by
  intro x y z u v nz
  obtain ⟨hx,hy,hz,hu,hv⟩ := in_box nz
  exact survives ok hx hy hz hu hv nz

theorem degree (ok : check (convolution p f w) r = true) (n : Nat)
    (nz : convolution p f w x y z u v ≠ 0) :
    after n x y z u v ≤ 5*n + 20 :=
  (support n (supported ok _ _ _ _ _ nz)).1

/-- Read an exceptional coefficient in block T with retained bit a.
Only the two orientations in CarrySupport.projection can contribute. -/
def route (g : Tensor) (X Y L : Fin 5) (j : Option (Fin 5)) (T a : Fin 5) : Nat :=
  match j with
  | none => 0
  | some i =>
    if L = Y ∧ T = X then forward g a i
    else if L = X ∧ T = Y then WitnessCheck.reverse g a i else 0

def profile (X : Fin 5) (sel : Option (Fin 5)) (T a : Fin 5) : Nat :=
  if T = X ∧ sel = some a then 1 else 0

theorem route_eq {g : Tensor} (ok : check g r = true) (X Y L : Fin 5)
    (j : Option (Fin 5)) (T a : Fin 5) :
    route g X Y L j T a = profile X (select Y L r j) T a := by
  cases j with
  | none => by_cases h : L = Y <;> simp [route, profile, select, h]
  | some i =>
    obtain ⟨fwd,rev⟩ := responses ok a i
    by_cases h : L = Y <;> by_cases t : T = X <;>
      simp [route, profile, select, h, t, fwd, rev, expected]

variable {I K V B : Type} {A : Ops I K V} {input low inside U : V → Prop}
variable {basis : B → V} {ordinary : B → Prop}

/-- Specialization facts, independent of the outcome of the finite check.
read gives just the 25 exceptional coefficients. The two product hypotheses
apply to supported rows, without specifying any values for their responses. -/
structure Instance (A : Ops I K V) (input low : V → Prop)
    (basis : B → V) (ordinary : B → Prop) (p : Nat) (f : Tensor)
    (shifts : Bool → List Shift) where
  owner : I → Fin 5
  index : I → Option (Fin 5)
  bit : Fin 5 → Fin 5 → I
  bit_owner : ∀ Y j, owner (bit Y j) = Y
  bit_index : ∀ Y j, index (bit Y j) = some j
  exc : Fin 5 → Fin 5 → B
  classify : ∀ b, ordinary b ∨ ∃ X a, b = exc X a
  row : Fin 5 → Fin 5 → Bool → V
  read : V → Fin 5 → Fin 5 → Nat
  lift : ∀ X a, Reach A input low (basis (exc X a))
  unit : ∀ X a T b, read (basis (exc X a)) T b = profile X (some a) T b
  difference : ∀ s t, Reach A input low s → Reach A input low t →
    (∀ T a, read s T a = read t T a) →
    ∃ c, Reach A input low c ∧ (∀ T a, read c T a = 0) ∧ s = A.add t c
  ordinary_span : ∀ s, Reach A input low s → (∀ T a, read s T a = 0) →
    Correction A input low basis ordinary s
  legal : ∀ X Y, X ≠ Y → ∀ r, Supported (convolution p f (shifts r)) →
    Reach A input low (row X Y r) ∧ low (row X Y r)
  extract : ∀ X Y, X ≠ Y → ∀ r, Supported (convolution p f (shifts r)) →
    ∀ i T a, read (A.step i (row X Y r)) T a =
      route (convolution p f (shifts r)) X Y (owner i) (index i) T a

variable {shifts : Bool → List Shift}

def witnessData (d : Instance A input low basis ordinary p f shifts)
    (ok : ∀ r, check (convolution p f (shifts r)) r = true) :
    Data A input low basis ordinary where
  owner := d.owner
  index := d.index
  bit := d.bit
  bit_owner := d.bit_owner
  bit_index := d.bit_index
  exceptional := d.exc
  classify := d.classify
  row := d.row
  expansion := by
    intro X Y xy r i
    have hs := supported (ok r)
    obtain ⟨hr,hl⟩ := d.legal X Y xy r hs
    have step := Reach.step i hr hl
    have eq : ∀ T a, d.read (A.step i (d.row X Y r)) T a =
        profile X (select Y (d.owner i) r (d.index i)) T a :=
      fun T a => (d.extract X Y xy r hs i T a).trans (route_eq (ok r) X Y _ _ T a)
    cases h : select Y (d.owner i) r (d.index i) with
    | none =>
      refine ⟨_, d.ordinary_span _ step ?_, rfl⟩
      intro T a
      simpa [h,profile] using eq T a
    | some b =>
      have same : ∀ T a, d.read (A.step i (d.row X Y r)) T a =
          d.read (basis (d.exc X b)) T a := by
        intro T a
        rw [eq, h, d.unit]
      obtain ⟨c,hc,zero,e⟩ := d.difference _ _ step (d.lift X b) same
      exact ⟨c,d.ordinary_span _ hc zero,e⟩

/-- Acceptance for each of the two combinations replaces the expansion
field of WitnessDescent.Data, subject to the realization facts above. -/
theorem descend (linear : Linear A U)
    (includeW : ∀ {x}, Reach A input low x → U x)
    (intersection : ∀ {x}, U x → inside x → Reach A input low x)
    (expand : ∀ x, Reach A input low x → ∃ row, ProductDescent.Expansion A input low basis x row)
    (links : ∀ b, ordinary b → ∀ i, Link (Adj A (Reach A input low) low basis)
      (fun q => U (A.step q.1 (basis q.2))) (i,b))
    (d : Instance A input low basis ordinary p f shifts)
    (ok : ∀ r, check (convolution p f (shifts r)) r = true)
    {a} (ha : Reach A input inside a) (deg : inside a) :
    Reach A input low a :=
  WitnessDescent.descend linear includeW intersection expand links (witnessData d ok) ha deg

end ICFallDegrees.CheckedDescent

#print axioms ICFallDegrees.CheckedDescent.degree
#print axioms ICFallDegrees.CheckedDescent.descend
