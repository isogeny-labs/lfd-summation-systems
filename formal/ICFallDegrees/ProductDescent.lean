import ICFallDegrees.TopStep

/-!
A linear version of the last step of the budget argument. Work with a map
whose kernel is U, so the elements of the quotient need no coordinate
representation. Reconstruction is a left inverse on arbitrary assignments
of classes to products. No rank oracle or field axioms are built in.
-/
namespace ICFallDegrees.TopStep.ProductDescent

variable {K I V B Q : Type} {A : Ops I K V}
variable {input low inside U : V → Prop}

/-- The fragment of a quotient map needed for the product argument. -/
structure Projection (A : Ops I K V) (U : V → Prop) (Q : Type) where
  zero : Q
  add : Q → Q → Q
  scale : K → Q → Q
  π : V → Q
  kernel : ∀ x, π x = zero ↔ U x
  map_zero : π A.zero = zero
  map_add : ∀ x y, π (A.add x y) = add (π x) (π y)
  map_scale : ∀ c x, π (A.scale c x) = scale c (π x)
  add_zero : ∀ x, add x zero = x
  cancel : ∀ x y, add x y = y → x = zero

/-- Sparse linear combinations. Repetitions and the empty row are allowed. -/
def lin {T J : Type} (z : T) (add : T → T → T) (scale : K → T → T)
    (f : J → T) : List (K × J) → T
  | [] => z
  | (c,j) :: tail => add (scale c (f j)) (lin z add scale f tail)

variable (P : Projection A U Q) (basis : B → V)

def productClass (p : I × B) := P.π (A.step p.1 (basis p.2))

/-- A measured row is expanded into degree-D lifts up to a residual
that may legally be multiplied once more. -/
def Expansion (A : Ops I K V) (input low : V → Prop) (basis : B → V)
    (v : V) (row : List (K × B)) : Prop :=
  ∃ a, Reach A input low a ∧ low a ∧
    v = A.add (lin A.zero A.add A.scale basis row) a

theorem project_expansion (includeW : ∀ {x}, Reach A input low x → U x)
    (i : I) {v : V} {row : List (K × B)}
    (h : Expansion A input low basis v row) :
    P.π (A.step i v) =
      lin P.zero P.add P.scale (fun b => productClass P basis (i,b)) row := by
  obtain ⟨a,ha,la,rfl⟩ := h
  rw [A.add_map, P.map_add, (P.kernel _).mpr (includeW (.step i ha la)), P.add_zero]
  induction row with
  | nil => rw [lin, A.zero_map, P.map_zero, lin]
  | cons c tail ih =>
    obtain ⟨k,b⟩ := c
    rw [lin, A.add_map, A.scale_map, P.map_add, P.map_scale, ih, lin]
    rfl

/-- Each equation is either one known product or the two expansions
obtained by starting from the same lower row in opposite orders. -/
inductive Equation (A : Ops I K V) (input low U : V → Prop) (basis : B → V) where
  | known (p : I × B) (h : U (A.step p.1 (basis p.2)))
  | swap (i j : I) (y : V) (left right : List (K × B))
      (hj : Expansion A input low basis (A.step j y) left)
      (hi : Expansion A input low basis (A.step i y) right)

abbrev Rows (A : Ops I K V) (input low U : V → Prop) (basis : B → V) :=
  List (K × Equation A input low U basis)

def sides (f : I × B → Q) : Equation A input low U basis → Q × Q
  | .known p _ => (f p, P.zero)
  | .swap i j _ l r _ _ =>
    (lin P.zero P.add P.scale (fun b => f (i,b)) l,
     lin P.zero P.add P.scale (fun b => f (j,b)) r)

theorem valid (includeW : ∀ {x}, Reach A input low x → U x)
    (e : Equation A input low U basis) :
    (sides P basis (productClass P basis) e).1 =
    (sides P basis (productClass P basis) e).2 := by
  cases e with
  | known p h => exact (P.kernel _).mpr h
  | swap i j y l r hj hi =>
    exact (project_expansion P basis includeW i hj).symm.trans
      ((congrArg P.π (A.commute i j y)).trans (project_expansion P basis includeW j hi))

def total (f : I × B → Q) (side : Q × Q → Q) (w : Rows A input low U basis) :=
  lin P.zero P.add P.scale (fun e => side (sides P basis f e)) w

/-- A sparse row of a left inverse for each product. The identity must
hold for every assignment, independently of the actual product classes. -/
def Reconstruct (input low : V → Prop) : Prop :=
  ∀ p : I × B, ∃ w : Rows A input low U basis, ∀ f : I × B → Q,
    total P basis f Prod.fst w = P.add (f p) (total P basis f Prod.snd w)

theorem total_valid (includeW : ∀ {x}, Reach A input low x → U x)
    (w : Rows A input low U basis) :
    total P basis (productClass P basis) Prod.fst w =
    total P basis (productClass P basis) Prod.snd w := by
  unfold total
  induction w with
  | nil => rfl
  | cons c tail ih =>
    obtain ⟨k,e⟩ := c
    have h := congr (congrArg P.add (congrArg (P.scale k) (valid P basis includeW e))) ih
    exact h

theorem products (includeW : ∀ {x}, Reach A input low x → U x)
    (cert : Reconstruct P basis input low) (p : I × B) :
    U (A.step p.1 (basis p.2)) := by
  obtain ⟨w,hw⟩ := cert p
  have eq := total_valid P basis includeW w
  apply (P.kernel _).mp
  exact P.cancel _ _ ((hw (productClass P basis)).symm.trans eq)

/-- Linear product equations discharge the product hypothesis in lower_step. -/
theorem descend
    (linear : Linear A U)
    (includeW : ∀ {x}, Reach A input low x → U x)
    (intersection : ∀ {x}, U x → inside x → Reach A input low x)
    (spanning : ∀ T : V → Prop, Linear A T →
      (∀ x, Reach A input low x → low x → T x) →
      (∀ b, T (basis b)) → ∀ x, Reach A input low x → T x)
    (cert : Reconstruct P basis input low)
    {x} (hx : Reach A input inside x) (deg : inside x) :
    Reach A input low x :=
  lower_step basis U linear includeW intersection spanning
    (fun p => .root p (products P basis includeW cert p)) hx deg

end ICFallDegrees.TopStep.ProductDescent

#print axioms ICFallDegrees.TopStep.ProductDescent.descend
