import ICFallDegrees.InterpolationCheck

/-!
From a monomial identity to arbitrary coefficients. Work over natural
representatives modulo p, using the executable dot product from WitnessTensor.
-/
namespace ICFallDegrees.CoefficientRecovery
open WitnessTensor InterpolationCheck

def total (n : Nat) (f : Nat → Nat) :=
  (List.range n).foldl (fun s k => s + f k) 0

theorem next (n : Nat) (f : Nat → Nat) : total (n+1) f = total n f + f n := by
  unfold total
  rw [List.range_succ, List.foldl_append]
  rfl

theorem dot_eq (p : Nat) (x y : Vec) :
    dot p x y = total x.size (fun k => x[k]! * y[k]!) % p := by
  unfold dot total
  simp [Std.Range.forIn_eq_forIn_range', Std.Range.size, List.range_eq_range']
  rfl

theorem linear (n c : Nat) (f g : Nat → Nat) :
    total n (fun k => f k + c*g k) = total n f + c*total n g := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    rw [next, next n f, next n g, ih, Nat.mul_add]
    exact Nat.add_add_add_comm _ _ _ _

theorem mod_congr (n p : Nat) (f g : Nat → Nat)
    (h : ∀ k, k < n → f k % p = g k % p) :
    total n f % p = total n g % p := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [next, next n g, Nat.add_mod, Nat.add_mod (total n g),
      ih (fun k hk => h k (by omega)), h n (by omega)]

def evaluate (d : Nat) (c : Nat → Nat) (k : Nat) :=
  total d (fun j => c j * k^j)

def action (n : Nat) (row : Vec) (values : Nat → Nat) :=
  total n (fun k => row[k]! * values k)

theorem action_next (d n : Nat) (row : Vec) (c : Nat → Nat) :
    action n row (evaluate (d+1) c) =
    action n row (evaluate d c) + c d * total n (fun k => row[k]! * k^d) := by
  unfold action evaluate
  rw [← linear]
  apply congrArg (total n)
  funext k
  rw [next, Nat.mul_add, Nat.mul_left_comm (row[k]!) (c d)]

theorem polynomial {p n : Nat} {m : Mat} (h : Identity p n m)
    {i : Nat} (hi : i < n) (c : Nat → Nat) (d : Nat) (hd : d ≤ n) :
    action n m[i]! (evaluate d c) % p = (if i < d then c i else 0) % p := by
  induction d with
  | zero =>
    have z : ∀ t, action t m[i]! (evaluate 0 c) = 0 := by
      intro t
      induction t with
      | zero => rfl
      | succ t ih =>
        unfold action at *
        rw [next, ih]
        simp [evaluate, total]
    rw [z, if_neg (Nat.not_lt_zero i)]
  | succ d ih =>
    have mon := (h.2 i hi).2 d hd
    change total n (fun k => m[i]![k]! * k^d) % p = _ at mon
    rw [action_next, Nat.add_mod, ih (by omega), Nat.mul_mod, mon]
    by_cases eq : i = d
    · subst i
      simp [Nat.mod_mod]
    · have iff : i < d+1 ↔ i < d := by omega
      simp [eq, iff, Nat.mod_mod]

/-- Any sample representatives congruent to the polynomial evaluations
give the same recovered coefficient. This is the actual map used by extend. -/
theorem recover {p n : Nat} {m : Mat} (h : Identity p n m)
    (c : Nat → Nat) (values : Vec) (size : values.size = n)
    (samples : ∀ k, k < n → values[k]! % p = evaluate n c k % p)
    (i : Nat) (hi : i < n) :
    (m.map (dot p values))[i]! = c i % p := by
  have mi : i < m.size := by rw [h.1]; exact hi
  have li : i < (m.map (dot p values)).size := by rw [Array.size_map]; exact mi
  rw [getElem!_pos (m.map (dot p values)) i li, Array.getElem_map, ← getElem!_pos m i mi, dot_eq, size]
  have poly := polynomial h hi c n (Nat.le_refl n)
  rw [if_pos hi] at poly
  refine Eq.trans (mod_congr n p _ (fun k => m[i]![k]! * evaluate n c k) ?_) poly
  intro k hk
  rw [Nat.mul_comm, Nat.mul_mod, samples k hk, ← Nat.mul_mod]

theorem certified_recovery {p n : Nat}
    (hp : p = 97 ∨ p = 257 ∨ p = 7681 ∨ p = 12289 ∨ p = 65537)
    (hn : n = 5 ∨ n = 9 ∨ n = 17)
    (c : Nat → Nat) (values : Vec) (size : values.size = n)
    (samples : ∀ k, k < n → values[k]! % p = evaluate n c k % p)
    (i : Nat) (hi : i < n) :
    ((interpolation p n).map (dot p values))[i]! = c i % p :=
  recover (certified hp hn) c values size samples i hi

/-- Two coefficient lists giving the same samples agree modulo p. -/
theorem unique {p n : Nat} {m : Mat} (h : Identity p n m)
    (a b : Nat → Nat)
    (samples : ∀ k, k < n → evaluate n a k % p = evaluate n b k % p)
    (i : Nat) (hi : i < n) : a i % p = b i % p := by
  have ha := polynomial h hi a n (Nat.le_refl n)
  have hb := polynomial h hi b n (Nat.le_refl n)
  rw [if_pos hi] at ha hb
  rw [← ha, ← hb]
  unfold action
  apply mod_congr
  intro k hk
  rw [Nat.mul_mod, samples k hk, ← Nat.mul_mod]

end ICFallDegrees.CoefficientRecovery

#print axioms ICFallDegrees.CoefficientRecovery.certified_recovery
