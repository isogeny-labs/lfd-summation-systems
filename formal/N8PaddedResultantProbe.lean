import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic
import ICFallDegrees.SummandGrowthTransfer

/-!
LFD-HIGHER-SUMMAND-GROWTH only: standalone qualification probe, not production.
Candidate for pinned all-file CI; local Lean and independent review unavailable.
Do not treat publication as qualification. Descending-row convention from
experiments/higher-summand-growth-20261201/universal-recursion/CHECKPOINT.md.

Checkpoint: generic coefficient matrix over CommRing; the exact existing
Mathlib law is RingHom.map_det at c44e0c8ee63ca166450922a373c7409c5d26b00b.
No degree stripping, no field or leading-coefficient hypothesis. Map each
entry by its ring-independent index guard, then use map_det. The 2,2
binding test uses the same literal matrix as the six qualified declarations
in N8S4SymmetryProbe.lean (PR #222, audit run 46802411215).
Degree bound (written only): if e F-rows have entry degrees <= a and d G-rows
have entry degrees <= b, each permutation product has degree <= e*a+d*b,
as does their signed sum. For the recursion a=0,b=2 gives 2*d.
CI 46817103486 (head 4660ebeb488db5e610f2a0e4acca1ab1be79d4c0) failed at
lines 54 and 57: unrestricted simp normalized the guards away from h'.
Use exact if_pos/if_neg rewrites and map_zero only. matrix_two_two had
clean axioms; map_paddedMatrix and its consumer had sorryAx. Repair
unqualified until a new pinned run completes. Artifact 15574609669,
SHA256 87840c701371c1f544a4173679a1e9f52c30aa72dc409995886f0a1383977a64.
Next: qualify these exact declarations, instantiate polynomial coeff_map,
formalize row-sensitive degree bound, then generic padded interchange.
No full theorem, source slice, target-existence or slope promotion.
-/

namespace HigherSummandPaddedProbe

variable {R S : Type*} [CommRing R] [CommRing S]

/-- Coefficients indexed in ascending order; prescribed degrees are fixed. -/
def paddedMatrix (d e : ℕ) (F G : ℕ → R) :
    Matrix (Fin (d + e)) (Fin (d + e)) R :=
  fun r c =>
    if r.val < e then
      if r.val ≤ c.val ∧ c.val ≤ r.val + d then
        F (d - (c.val - r.val))
      else 0
    else
      if r.val - e ≤ c.val ∧ c.val ≤ r.val then
        G (e - (c.val - (r.val - e)))
      else 0

def paddedResultant (d e : ℕ) (F G : ℕ → R) : R :=
  (paddedMatrix d e F G).det

theorem map_paddedMatrix (f : R →+* S) (d e : ℕ) (F G : ℕ → R) :
    f.mapMatrix (paddedMatrix d e F G) =
      paddedMatrix d e (fun n => f (F n)) (fun n => f (G n)) := by
  ext i j
  change f (paddedMatrix d e F G i j) =
    paddedMatrix d e (fun n => f (F n)) (fun n => f (G n)) i j
  by_cases h : i.val < e
  · by_cases h' : i.val ≤ j.val ∧ j.val ≤ i.val + d
    · simp only [paddedMatrix, if_pos h, if_pos h']
    · simp only [paddedMatrix, if_pos h, if_neg h', map_zero]
  · by_cases h' : i.val - e ≤ j.val ∧ j.val ≤ i.val
    · simp only [paddedMatrix, if_neg h, if_pos h']
    · simp only [paddedMatrix, if_neg h, if_neg h', map_zero]

theorem map_paddedResultant (f : R →+* S) (d e : ℕ) (F G : ℕ → R) :
    f (paddedResultant d e F G) =
      paddedResultant d e (fun n => f (F n)) (fun n => f (G n)) := by
  unfold paddedResultant
  rw [f.map_det, map_paddedMatrix]

def quadraticCoeffs (A B C : R) (n : ℕ) : R :=
  if n = 0 then C else if n = 1 then B else if n = 2 then A else 0

theorem matrix_two_two (A B C D E F : R) :
    paddedMatrix 2 2 (quadraticCoeffs A B C) (quadraticCoeffs D E F) =
      (!![A, B, C, 0; 0, A, B, C;
          D, E, F, 0; 0, D, E, F] : Matrix (Fin 4) (Fin 4) R) := by
  ext i j
  fin_cases i <;> fin_cases j <;> rfl

/-- Padding control: constant-constant specialization has duplicate rows.
It must not be replaced by the actual-degree-zero resultant. -/
example : paddedMatrix 2 2 (quadraticCoeffs (0 : ℤ) 0 1)
    (quadraticCoeffs 0 0 1) =
      (!![0, 0, 1, 0; 0, 0, 0, 1;
          0, 0, 1, 0; 0, 0, 0, 1] : Matrix (Fin 4) (Fin 4) ℤ) := by
  exact matrix_two_two _ _ _ _ _ _

end HigherSummandPaddedProbe

#print axioms HigherSummandPaddedProbe.map_paddedMatrix
#print axioms HigherSummandPaddedProbe.map_paddedResultant
#print axioms HigherSummandPaddedProbe.matrix_two_two
