/-!
Binary-weight calculation for the two-witness construction.
n counts the bits above the first five. All inputs are exponents before
the final multiplications. No field or coefficient assumptions are needed.
-/
namespace ICFallDegrees.CarrySupport

def width (n : Nat) : Nat := 2 ^ (5+n)

theorem twice (n) : width (n+1) = width n * 2 := by
  unfold width
  rw [← Nat.add_assoc, Nat.pow_succ]

theorem enough (n) : 32 ≤ width n := by
  induction n with
  | zero => exact Nat.le_refl 32
  | succ n ih => rw [twice]; omega

/-- Hamming weight of the five low bits. -/
def low (x : Nat) : Nat :=
  x % 2 + x / 2 % 2 + x / 4 % 2 + x / 8 % 2 + x / 16 % 2

/-- Count the bits of an exponent in [0, width n). -/
def wt : Nat → Nat → Nat
  | 0, x => low x
  | n+1, x => wt n (x % width n) + x / width n

theorem small (n x : Nat) (h : x < 32) : wt n x = low x := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have lt := Nat.lt_of_lt_of_le h (enough n)
    rw [wt, Nat.mod_eq_of_lt lt, Nat.div_eq_of_lt lt, ih, Nat.add_zero]

theorem high (n x : Nat) (h : x < 32) :
    wt n (width n - 32 + x) = n + low x := by
  induction n with
  | zero => rw [wt, show width 0 - 32 = 0 from rfl, Nat.zero_add, Nat.zero_add]
  | succ n ih =>
    have hn := enough n
    have lt : width n - 32 + x < width n := by omega
    have split : width (n+1) - 32 + x = (width n - 32 + x) + width n := by
      rw [twice]; omega
    rw [split, wt, Nat.add_mod_right, Nat.mod_eq_of_lt lt,
      Nat.add_div_right _ (by omega), Nat.div_eq_of_lt lt, ih]
    omega

/-- Add all higher bits and a further low increment, modulo the block order. -/
def filled (n x inc : Nat) : Nat :=
  wt n ((width n - 32 + x + inc) % width n)

theorem plain (n x : Nat) (h : x < 32) :
    filled n x 0 = n + low x := by
  have hn := enough n
  rw [filled, Nat.add_zero, Nat.mod_eq_of_lt (by omega), high n x h]

/-- Use kernel reduction for the small five-bit facts only. -/
private theorem finiteCheck (P : Nat → Prop) [DecidablePred P] (m : Nat)
    (check : (List.range m).all (fun x => decide (P x)) = true)
    (x : Nat) (hx : x < m) : P x :=
  of_decide_eq_true (List.all_eq_true.mp check x (List.mem_range.mpr hx))

theorem add16 (n x : Nat) (h : x < 16) :
    filled n x 16 = n + low x + 1 := by
  have hn := enough n
  have up := finiteCheck (fun u => low (u+16) = low u + 1) 16 (by decide) x h
  rw [filled, Nat.add_assoc, Nat.mod_eq_of_lt (by omega), high n (x+16) (by omega), up]
  omega

/-- An already-present bit of value 16 carries through all the high bits. -/
theorem carry (n x : Nat) (h : 16 ≤ x) (l : x < 32) :
    filled n x 16 + 1 = low x := by
  have hn := enough n
  have split : width n - 32 + x + 16 = x - 16 + width n := by omega
  rw [filled, split, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega),
    small n (x-16) (by omega)]
  exact finiteCheck (fun u => 16 ≤ u → low (u-16) + 1 = low u) 32 (by decide) x l h

theorem cap (x : Nat) (h : x < 31) : low x ≤ 4 :=
  finiteCheck (fun u => low u ≤ 4) 31 (by decide) x h

theorem top (x : Nat) (h : x < 16) (e : low x = 4) : x = 15 :=
  finiteCheck (fun u => low u = 4 → u = 15) 16 (by decide) x h e

theorem estimate (n x : Nat) (h : x < 31) :
    filled n x 16 ≤ n + low x + 1 ∧
    (16 ≤ x → filled n x 16 + 1 = low x) := by
  by_cases e : x < 16
  · rw [add16 n x e]
    omega
  · have c := carry n x (by omega) (by omega)
    omega

def before (x y z u v : Nat) := low x + low y + low z + low u + low v

def after (n x y z u v : Nat) :=
  filled n x 0 + filled n y 0 + filled n z 16 + filled n u 16 + filled n v 16

/-- The two cancellations required of a shift combination. -/
structure Survives (x y z u v : Nat) : Prop where
  hx : x < 31
  hy : y < 31
  hz : z < 31
  hu : u < 31
  hv : v < 31
  degree : before x y z u v ≤ 18
  highBit : before x y z u v = 18 → 16 ≤ z

variable {x y z u v : Nat}

/-- A term that reaches the leading layer started at weight 17 and
had a free bit of value 16 in each of the last three blocks. -/
theorem support (n : Nat) (s : Survives x y z u v) :
    after n x y z u v ≤ 5*n + 20 ∧
    (after n x y z u v = 5*n + 20 ↔
      before x y z u v = 17 ∧ z < 16 ∧ u < 16 ∧ v < 16) := by
  obtain ⟨hx,hy,hz,hu,hv,d,o⟩ := s
  have ez := estimate n z hz
  have eu := estimate n u hu
  have ev := estimate n v hv
  rw [after, plain n x (by omega), plain n y (by omega)]
  unfold before at *
  constructor
  · omega
  constructor
  · omega
  · rintro ⟨e,lz,lu,lv⟩
    rw [add16 n z lz, add16 n u lu, add16 n v lv]
    omega

/-- At least four holes in one block of a degree-(5n+20) term. -/
def concentrated (n x y z u v : Nat) : Prop :=
  filled n x 0 ≤ n+1 ∨ filled n y 0 ≤ n+1 ∨ filled n z 16 ≤ n+1 ∨
    filled n u 16 ≤ n+1 ∨ filled n v 16 ≤ n+1

def single (e : Nat) : Prop :=
  e = 1 ∨ e = 2 ∨ e = 4 ∨ e = 8 ∨ e = 16

def four (e : Nat) : Prop :=
  e = 30 ∨ e = 29 ∨ e = 27 ∨ e = 23 ∨ e = 15

theorem single_bits (x : Nat) (h : x < 31) : low x = 1 ↔ single x := by
  unfold single
  exact finiteCheck (fun u => low u = 1 ↔
    u = 1 ∨ u = 2 ∨ u = 4 ∨ u = 8 ∨ u = 16) 31 (by decide) x h

theorem four_bits (x : Nat) (h : x < 31) : low x = 4 ↔ four x := by
  unfold four
  exact finiteCheck (fun u => low u = 4 ↔
    u = 30 ∨ u = 29 ∨ u = 27 ∨ u = 23 ∨ u = 15) 31 (by decide) x h

/-- Precisely the two 5-by-5 projections inspected by verify_witnesses.py. -/
theorem orientations (n : Nat) (s : Survives x y z u v)
    (lead : after n x y z u v = 5*n + 20) :
    concentrated n x y z u v ↔ z = 15 ∧ u = 15 ∧ v = 15 ∧
      ((single x ∧ four y) ∨ (four x ∧ single y)) := by
  obtain ⟨d,lz,lu,lv⟩ := (support n s).2.mp lead
  have cx := cap x s.hx
  have cy := cap y s.hy
  have cz := cap z s.hz
  have cu := cap u s.hu
  have cv := cap v s.hv
  unfold before at d
  rw [concentrated, plain n x (by have := s.hx; omega),
    plain n y (by have := s.hy; omega), add16 n z lz, add16 n u lu, add16 n v lv,
    ← single_bits x s.hx, ← single_bits y s.hy, ← four_bits x s.hx, ← four_bits y s.hy]
  constructor
  · intro h
    exact ⟨top z lz (by omega), top u lu (by omega), top v lv (by omega), by omega⟩
  · omega

/-- The converse checks that every entry we read actually reaches the
leading layer. No other starting tuple contributes an exceptional term. -/
theorem projection (n : Nat) (s : Survives x y z u v) :
    (after n x y z u v = 5*n + 20 ∧ concentrated n x y z u v) ↔
    z = 15 ∧ u = 15 ∧ v = 15 ∧ ((single x ∧ four y) ∨ (four x ∧ single y)) := by
  constructor
  · rintro ⟨lead,h⟩
    exact (orientations n s lead).mp h
  · intro h
    have lead : after n x y z u v = 5*n + 20 := by
      apply (support n s).2.mpr
      obtain ⟨rfl,rfl,rfl,bits⟩ := h
      rw [← single_bits x s.hx, ← single_bits y s.hy,
        ← four_bits x s.hx, ← four_bits y s.hy] at bits
      rw [before, show low 15 = 4 from rfl]
      omega
    exact ⟨lead,(orientations n s lead).mpr h⟩

/-- Coordinatewise injectivity of the actual exponent transformation,
including wraparound. Applying this in all five blocks excludes collisions. -/
theorem no_alias (n x y inc : Nat) (hx : x < 31) (hy : y < 31)
    (hi : inc ≤ 16)
    (eq : (width n - 32 + x + inc) % width n =
      (width n - 32 + y + inc) % width n) : x = y := by
  have hn := enough n
  have reduce : ∀ t : Nat, t < 31 →
      (width n - 32 + t + inc) % width n =
        if t + inc < 32 then width n - 32 + t + inc else t + inc - 32 := by
    intro t ht
    split
    · exact Nat.mod_eq_of_lt (by omega)
    · rw [show width n - 32 + t + inc = t + inc - 32 + width n by omega,
        Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
  rw [reduce x hx, reduce y hy] at eq
  split at eq <;> split at eq <;> omega

/-- A weight-18 bound alone would allow a term one degree too high,
even for arbitrarily many higher bits. -/
theorem sharp (n : Nat) :
    before 7 7 15 15 15 = 18 ∧ after n 7 7 15 15 15 = 5*n + 21 := by
  constructor
  · rfl
  · unfold after
    rw [plain n 7 (by decide), add16 n 15 (by decide),
      show low 7 = 3 from rfl, show low 15 = 4 from rfl]
    omega

end ICFallDegrees.CarrySupport

#print axioms ICFallDegrees.CarrySupport.support
#print axioms ICFallDegrees.CarrySupport.projection
#print axioms ICFallDegrees.CarrySupport.no_alias
