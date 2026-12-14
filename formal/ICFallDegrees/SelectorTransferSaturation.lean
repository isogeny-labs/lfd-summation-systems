/-!
Projected closure on the active fibres. The argument below uses no rank,
root-count or field axioms. Its hypotheses separate local corrections,
degree-filtered decomposition and ordinary linear identities.
-/
namespace ICFallDegrees.SelectorTransferSaturation

structure Ops (K I V : Type) where
  zero : V
  add : V → V → V
  sub : V → V → V
  scale : K → V → V
  step : I → V → V
  wt : V → Nat
  zero_wt : wt zero = 0
  add_wt : ∀ a b, wt (add a b) ≤ max (wt a) (wt b)
  sub_wt : ∀ a b, wt (sub a b) ≤ max (wt a) (wt b)
  scale_wt : ∀ c a, wt (scale c a) ≤ wt a
  step_wt : ∀ i a, wt (step i a) ≤ wt a + 1
  cancel : ∀ a b, sub a (sub a b) = b
  restore : ∀ a b, add (sub a b) b = a
  telescope : ∀ a b c, add (sub a b) (sub b c) = sub a c
  split : ∀ a b c d, add (sub a b) (sub c d) = sub (add a c) (add b d)
  map_sub : ∀ i a b, step i (sub a b) = sub (step i a) (step i b)

variable {K I V : Type} (A : Ops K I V) (F : V → Prop)

/-- seed controls which input rows enter. room controls multiplication. -/
inductive Generate (seed room : V → Prop) : V → Prop where
  | input {a} : F a → seed a → Generate seed room a
  | zero : Generate seed room A.zero
  | add {a b} : Generate seed room a → Generate seed room b → Generate seed room (A.add a b)
  | sub {a b} : Generate seed room a → Generate seed room b → Generate seed room (A.sub a b)
  | scale (c : K) {a} : Generate seed room a → Generate seed room (A.scale c a)
  | step (i : I) {a} : Generate seed room a → room a → Generate seed room (A.step i a)

abbrev W (T : Nat) := Generate A F (fun a => A.wt a ≤ T) (fun a => A.wt a < T)
abbrev Visible (T : Nat) := Generate A F (fun a => A.wt a ≤ T) (fun _ => True)
abbrev Full := Generate A F (fun _ => True) (fun _ => True)

def Bound (d : Nat) := ∀ a, Full A F a → W A F (max d (A.wt a)) a
def Covers (T : Nat) := ∀ a, Full A F a → Visible A F T a

/-- Sum of coefficient functions times X words. Growth records adding an
unused bit. Splitting by disjoint X exponents never cancels a top term. -/
inductive Piece (base : V → Prop) : V → Prop where
  | coeff {a} : base a → Piece base a
  | grow (i : I) {a} : Piece base a → A.wt a < A.wt (A.step i a) → Piece base (A.step i a)
  | join {a b} : Piece base a → Piece base b →
      max (A.wt a) (A.wt b) ≤ A.wt (A.add a b) → Piece base (A.add a b)

structure Projector (D : Nat) where
  π : V → V
  base : V → Prop
  zero : π A.zero = A.zero
  add : ∀ a b, π (A.add a b) = A.add (π a) (π b)
  sub : ∀ a b, π (A.sub a b) = A.sub (π a) (π b)
  scale : ∀ c a, π (A.scale c a) = A.scale c (π a)
  small : ∀ a, A.wt (π a) < D
  decompose : ∀ a, Full A F a → Piece A base a
  start : ∀ a, base a → W A F D (A.sub a (π a))
  localStep : ∀ i a, W A F D (A.sub (A.step i (π a)) (π (A.step i a)))

variable {A F} {D T L : Nat} {a : V}

theorem Generate.mono {s t u v : V → Prop}
    (hs : ∀ a, s a → u a) (ht : ∀ a, t a → v a)
    (h : Generate A F s t a) : Generate A F u v a := by
  induction h with
  | input f g => exact .input f (hs _ g)
  | zero => exact .zero
  | add _ _ g h => exact .add g h
  | sub _ _ g h => exact .sub g h
  | scale c _ g => exact .scale c g
  | step i _ r g => exact .step i g (ht _ r)

theorem weaken (e : D ≤ T) (h : W A F D a) : W A F T a :=
  h.mono (fun _ b => Nat.le_trans b e) (fun _ b => Nat.lt_of_lt_of_le b e)

theorem sound (h : W A F T a) : Visible A F T a ∧ A.wt a ≤ T := by
  refine ⟨h.mono (fun _ b => b) (fun _ _ => trivial), ?_⟩
  induction h with
  | input _ g => exact g
  | zero => rw [A.zero_wt]; exact Nat.zero_le _
  | add _ _ g h => exact Nat.le_trans (A.add_wt _ _) (Nat.max_le.mpr ⟨g,h⟩)
  | sub _ _ g h => exact Nat.le_trans (A.sub_wt _ _) (Nat.max_le.mpr ⟨g,h⟩)
  | scale c _ g => exact Nat.le_trans (A.scale_wt c _) g
  | step i _ r _ => exact Nat.le_trans (A.step_wt i _) r

variable (P : Projector A F D)
include P

theorem correct (e : D ≤ T) (piece : Piece A P.base a) (fits : A.wt a ≤ T) :
    W A F T (A.sub a (P.π a)) := by
  induction piece with
  | coeff b => exact weaken e (P.start _ b)
  | @grow i a _ lt ih =>
    have room := Nat.lt_of_lt_of_le lt fits
    have src := Nat.lt_of_le_of_lt (A.sub_wt a (P.π a))
      (Nat.max_lt.mpr ⟨room,Nat.lt_of_lt_of_le (P.small a) e⟩)
    have prod := Generate.step i (ih (Nat.le_of_lt room)) src
    rw [A.map_sub] at prod
    have z := Generate.add prod (weaken e (P.localStep i a))
    rw [A.telescope] at z
    exact z
  | join _ _ bound ih jh =>
    have both := Nat.le_trans bound fits
    have z := Generate.add (ih (Nat.le_trans (Nat.le_max_left _ _) both))
      (jh (Nat.le_trans (Nat.le_max_right _ _) both))
    rw [A.split, ← P.add] at z
    exact z

theorem projected (e : D ≤ T) (h : Visible A F T a) : W A F T (P.π a) := by
  induction h with
  | @input a f fits =>
    have q := correct P e (P.decompose a (.input f trivial)) fits
    have z := Generate.sub (.input f fits) q
    rw [A.cancel] at z
    exact z
  | zero => rw [P.zero]; exact .zero
  | add _ _ g h => rw [P.add]; exact .add g h
  | sub _ _ g h => rw [P.sub]; exact .sub g h
  | scale c _ g => rw [P.scale]; exact .scale c g
  | @step i a _ _ ih =>
    have prod := Generate.step i ih (Nat.lt_of_lt_of_le (P.small a) e)
    have z := Generate.sub prod (weaken e (P.localStep i a))
    rw [A.cancel] at z
    exact z

theorem saturation (e : D ≤ T) : W A F T a ↔ Visible A F T a ∧ A.wt a ≤ T := by
  refine ⟨sound, ?_⟩
  rintro ⟨v,h⟩
  have full := v.mono (u := fun _ => True) (v := fun _ => True)
    (fun _ _ => trivial) (fun _ _ => trivial)
  have z := Generate.add (correct P e (P.decompose a full) h) (projected P e v)
  rw [A.restore] at z
  exact z

theorem upper (covers : Covers A F L) : Bound A F (max D L) := by
  intro a ha
  have e : D ≤ max (max D L) (A.wt a) := by omega
  apply (saturation P e).mpr
  refine ⟨?_, Nat.le_max_right _ _⟩
  exact (covers a ha).mono (fun _ h => Nat.le_trans h (by omega)) (fun _ h => h)

/-- The local pivots enter by D−1. For the converse it is sufficient
that the projection differences lie in the ideal visible by D−1. -/
def Early (P : Projector A F D) : Prop :=
  ∀ a, Full A F a → Visible A F (D-1) (A.sub a (P.π a))

theorem necessary (early : Early P) (h : Bound A F L) (e : D-1 ≤ T) (lt : L ≤ T) :
    Covers A F T := by
  intro a ha
  have diff := early a ha
  have g : Full A F (A.sub a (P.π a)) :=
    diff.mono (fun _ _ => trivial) (fun _ _ => trivial)
  have full := Generate.sub ha g
  rw [A.cancel] at full
  have wt := P.small a
  have visible : Visible A F T (P.π a) :=
    (sound (weaken (T := T) (by omega) (h _ full))).1
  have v : Visible A F T (A.sub a (P.π a)) :=
    diff.mono (fun _ x => Nat.le_trans x e) (fun _ x => x)
  have z := Generate.add v visible
  rw [A.restore] at z
  exact z

theorem threshold (early : Early P) (e : D ≤ T) :
    Bound A F T ↔ Covers A F T := by
  refine ⟨fun h => necessary P early h (by omega) (Nat.le_refl _), fun h => ?_⟩
  have u := upper P h
  rw [Nat.max_eq_right e] at u
  exact u

theorem exact_above (early : Early P) (e : D ≤ L) (covers : Covers A F L)
    (minimal : ∀ t, t < L → ¬ Covers A F t) :
    Bound A F L ∧ ∀ t, t < L → ¬ Bound A F t := by
  refine ⟨(threshold P early e).mpr covers, ?_⟩
  intro t lt h
  have pos := P.small A.zero
  exact minimal (L-1) (by omega) (necessary P early h (by omega) (by omega))

end ICFallDegrees.SelectorTransferSaturation

#print axioms ICFallDegrees.SelectorTransferSaturation.saturation
#print axioms ICFallDegrees.SelectorTransferSaturation.exact_above
