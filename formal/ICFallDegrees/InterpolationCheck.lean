import ICFallDegrees.WitnessTensor

/-!
Kernel checks of the same interpolation matrices used by WitnessTensor.
The (i,j) entry is the recovered coefficient i on the monomial T^j.
-/
namespace ICFallDegrees.InterpolationCheck
open WitnessTensor

def entry (p n : Nat) (m : Mat) (i j : Nat) : Nat :=
  ((List.range n).foldl (fun s k => s + m[i]![k]! * k^j) 0) % p

def valid (p n : Nat) (m : Mat) : Bool :=
  m.size == n && (List.range n).all fun i =>
    m[i]!.size == n && (List.range n).all fun j =>
      entry p n m i j == (if i = j then 1 else 0)

def checked (p n : Nat) := valid p n (interpolation p n)

def Identity (p n : Nat) (m : Mat) : Prop :=
  m.size = n ∧ ∀ i, i < n → m[i]!.size = n ∧
    ∀ j, j < n → entry p n m i j = if i = j then 1 else 0

theorem sound {p n : Nat} {m : Mat} (h : valid p n m = true) : Identity p n m := by
  simp only [valid, List.all_eq_true, List.mem_range, Bool.and_eq_true, beq_iff_eq] at h
  exact h

-- Check one matrix per declaration to bound peak kernel memory.
set_option Elab.async false
set_option maxRecDepth 8192
set_option maxHeartbeats 4000000

private theorem p97_5 : checked 97 5 = true := by decide +kernel
private theorem p97_9 : checked 97 9 = true := by decide +kernel
private theorem p97_17 : checked 97 17 = true := by decide +kernel

private theorem p257_5 : checked 257 5 = true := by decide +kernel
private theorem p257_9 : checked 257 9 = true := by decide +kernel
private theorem p257_17 : checked 257 17 = true := by decide +kernel

private theorem p7681_5 : checked 7681 5 = true := by decide +kernel
private theorem p7681_9 : checked 7681 9 = true := by decide +kernel
private theorem p7681_17 : checked 7681 17 = true := by decide +kernel

private theorem p12289_5 : checked 12289 5 = true := by decide +kernel
private theorem p12289_9 : checked 12289 9 = true := by decide +kernel
private theorem p12289_17 : checked 12289 17 = true := by decide +kernel

private theorem p65537_5 : checked 65537 5 = true := by decide +kernel
private theorem p65537_9 : checked 65537 9 = true := by decide +kernel
private theorem p65537_17 : checked 65537 17 = true := by decide +kernel

/-- Every prime and every grid size in the eight-input computation. -/
theorem certified {p n : Nat}
    (hp : p = 97 ∨ p = 257 ∨ p = 7681 ∨ p = 12289 ∨ p = 65537)
    (hn : n = 5 ∨ n = 9 ∨ n = 17) :
    Identity p n (interpolation p n) := by
  apply sound
  rcases hp with rfl | rfl | rfl | rfl | rfl <;> rcases hn with rfl | rfl | rfl
  · exact p97_5
  · exact p97_9
  · exact p97_17
  · exact p257_5
  · exact p257_9
  · exact p257_17
  · exact p7681_5
  · exact p7681_9
  · exact p7681_17
  · exact p12289_5
  · exact p12289_9
  · exact p12289_17
  · exact p65537_5
  · exact p65537_9
  · exact p65537_17

/-- Negative control. A changed constant coefficient breaks the identity. -/
theorem changed_rejected :
    let m := interpolation 97 5
    valid 97 5 (m.set! 0 (m[0]!.set! 0 2)) = false := by decide +kernel

end ICFallDegrees.InterpolationCheck

#print axioms ICFallDegrees.InterpolationCheck.certified
#print axioms ICFallDegrees.InterpolationCheck.changed_rejected
