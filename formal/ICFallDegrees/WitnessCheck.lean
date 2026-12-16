import ICFallDegrees.CarrySupport
import ICFallDegrees.WitnessDescent

/-!
Finite checks for a single shift combination. The coefficient function
is an argument so the soundness statements are independent of file formats.
-/
namespace ICFallDegrees.WitnessCheck
open CarrySupport TopStep.WitnessDescent

abbrev Tensor := Nat → Nat → Nat → Nat → Nat → Nat

structure Shift where
  i : Fin 15
  j : Fin 15
  k : Fin 15
  c : Nat

/-- A shifted copy of the input tensor, extended by zero on all sides. -/
def term (f : Tensor) (x y z u v : Nat) (s : Shift) : Nat :=
  if u < 17 ∧ v < 17 ∧ s.i.val ≤ x ∧ x ≤ s.i.val + 16 ∧ s.j.val ≤ y ∧ y ≤ s.j.val + 16 ∧
      s.k.val ≤ z ∧ z ≤ s.k.val + 16 then
    s.c * f (x-s.i.val) (y-s.j.val) (z-s.k.val) u v
  else 0

def convolution (p : Nat) (f : Tensor) (w : List Shift) : Tensor :=
  fun x y z u v => (w.foldl (fun acc s => acc + term f x y z u v s) 0) % p

def high (g : Tensor) : Bool :=
  (List.range 17).all fun u =>
  (List.range 17).all fun v =>
    if low u + low v < 6 then true else
    (List.range 31).all fun x =>
    (List.range 31).all fun y =>
    (List.range 31).all fun z =>
      let d := before x y z u v
      if d > 18 ∨ (d = 18 ∧ z < 16) then g x y z u v == 0 else true

def bits : List (Fin 5) := [0,1,2,3,4]

private theorem bit_mem (a : Fin 5) : a ∈ bits := by
  match a with
  | ⟨0,_⟩ => change (0 : Fin 5) ∈ bits; decide
  | ⟨1,_⟩ => change (1 : Fin 5) ∈ bits; decide
  | ⟨2,_⟩ => change (2 : Fin 5) ∈ bits; decide
  | ⟨3,_⟩ => change (3 : Fin 5) ∈ bits; decide
  | ⟨4,_⟩ => change (4 : Fin 5) ∈ bits; decide
  | ⟨_+5,h⟩ => exact False.elim (Nat.not_lt_of_ge (Nat.le_add_left 5 _) h)

def forward (g : Tensor) (a j : Fin 5) := g (2^a.val) (31-2^j.val) 15 15 15

def reverse (g : Tensor) (a j : Fin 5) := g (31-2^j.val) (2^a.val) 15 15 15

def expected (r : Bool) (a j : Fin 5) : Nat := if response r j = some a then 1 else 0

def check (g : Tensor) (r : Bool) : Bool :=
  high g && bits.all fun a => bits.all fun j =>
    (forward g a j == expected r a j) && (reverse g a j == 0)

/-- The weight-six shortcut omits no high constraint. -/
theorem survives {g : Tensor} {r : Bool} (h : check g r = true)
    {x y z u v : Nat} (hx : x < 31) (hy : y < 31) (hz : z < 31)
    (hu : u < 17) (hv : v < 17) (nz : g x y z u v ≠ 0) :
    Survives x y z u v := by
  have ok := ((Bool.and_eq_true _ _).mp h).1
  simp only [high, List.all_eq_true, List.mem_range] at ok
  specialize ok u hu v hv
  have good : ¬ (before x y z u v > 18 ∨ (before x y z u v = 18 ∧ z < 16)) := by
    intro bad
    by_cases skip : low u + low v < 6
    · have ax := cap x hx
      have ay := cap y hy
      have az := cap z hz
      unfold before at bad
      omega
    rw [if_neg skip] at ok
    simp only [List.all_eq_true, List.mem_range] at ok
    specialize ok x hx y hy z hz
    rw [if_pos bad] at ok
    exact nz (beq_iff_eq.mp ok)
  exact ⟨hx,hy,hz,by omega,by omega,by omega,by omega⟩

theorem responses {g : Tensor} {r : Bool} (h : check g r = true)
    (a j : Fin 5) : forward g a j = expected r a j ∧ reverse g a j = 0 := by
  have cols := ((Bool.and_eq_true _ _).mp h).2
  simp only [List.all_eq_true, Bool.and_eq_true, beq_iff_eq] at cols
  exact cols a (bit_mem a) j (bit_mem j)

end ICFallDegrees.WitnessCheck

#print axioms ICFallDegrees.WitnessCheck.survives
#print axioms ICFallDegrees.WitnessCheck.responses
