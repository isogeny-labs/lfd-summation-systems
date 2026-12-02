import ICFallDegrees.SummandGrowthTransfer
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic

/-!
Standalone assembly probe for the S4 adjacent swap in the higher-summand
growth proof. Not imported by the production library. The pinned all-file
audit elaborates this file because it prints its declarations.
The generic higher-degree padded interchange remains a separate obligation.
-/

namespace HigherSummandS4Probe

open ICFallDegrees.SummandGrowthTransfer

variable {K : Type*} [CommRing K]

/-- Fixed-size descending-row Sylvester matrix, with no degree stripping. -/
theorem det_quadratic_padded (A B C D E F : K) :
    Matrix.det (!![A, B, C, 0; 0, A, B, C;
                   D, E, F, 0; 0, D, E, F] : Matrix (Fin 4) (Fin 4) K) =
      quadraticSylvester A B C D E F := by
  -- Reduce each closed Fin index separately. The original large `change`
  -- exhausted the default whnf heartbeat budget in the pinned all-file audit.
  let M : Matrix (Fin 4) (Fin 4) K :=
    !![A, B, C, 0; 0, A, B, C; D, E, F, 0; 0, D, E, F]
  change M.det = quadraticSylvester A B C D E F
  have h0 : M.submatrix Fin.succ (0 : Fin 4).succAbove =
      !![A, B, C; E, F, 0; D, E, F] := by
    ext i j
    fin_cases i <;> fin_cases j <;> rfl
  have h1 : M.submatrix Fin.succ (1 : Fin 4).succAbove =
      !![0, B, C; D, F, 0; 0, E, F] := by
    ext i j
    fin_cases i <;> fin_cases j <;> rfl
  have h2 : M.submatrix Fin.succ (2 : Fin 4).succAbove =
      !![0, A, C; D, E, 0; 0, D, F] := by
    ext i j
    fin_cases i <;> fin_cases j <;> rfl
  have h3 : M.submatrix Fin.succ (3 : Fin 4).succAbove =
      !![0, A, B; D, E, F; 0, D, E] := by
    ext i j
    fin_cases i <;> fin_cases j <;> rfl
  have r0 : M 0 0 = A := rfl
  have r1 : M 0 1 = B := rfl
  have r2 : M 0 2 = C := rfl
  have r3 : M 0 3 = 0 := rfl
  rw [Matrix.det_succ_row_zero, Fin.sum_univ_four, h0, h1, h2, h3,
      r0, r1, r2, r3]
  simp [Matrix.det_fin_three, quadraticSylvester] <;> ring

/-- The existing padded scalar formula instantiated at the S3 coefficients. -/
def s4 (a b x y z w : K) : K :=
  quadraticSylvester
    ((x-y)^2) (-2*((x+y)*(x*y+a)+2*b)) ((x*y-a)^2-4*b*(x+y))
    ((z-w)^2) (-2*((z+w)*(z*w+a)+2*b)) ((z*w-a)^2-4*b*(z+w))

theorem swap_first (a b x y z w : K) :
    s4 a b x y z w = s4 a b y x z w := by
  unfold s4 quadraticSylvester
  ring

theorem swap_last (a b x y z w : K) :
    s4 a b x y z w = s4 a b x y w z := by
  unfold s4 quadraticSylvester
  ring

/-- The missing adjacent transposition; no nonsingularity or division hypotheses. -/
theorem swap_middle (a b x y z w : K) :
    s4 a b x y z w = s4 a b x z y w := by
  unfold s4 quadraticSylvester
  ring

/-- Actual row construction, matching the coefficient arrays in the Rust recursion. -/
def s4Matrix (a b x y z w : K) : Matrix (Fin 4) (Fin 4) K :=
  let A := (x-y)^2
  let B := -2*((x+y)*(x*y+a)+2*b)
  let C := (x*y-a)^2-4*b*(x+y)
  let D := (z-w)^2
  let E := -2*((z+w)*(z*w+a)+2*b)
  let F := (z*w-a)^2-4*b*(z+w)
  !![A, B, C, 0; 0, A, B, C; D, E, F, 0; 0, D, E, F]

theorem matrix_eq_s4 (a b x y z w : K) :
    Matrix.det (s4Matrix a b x y z w) = s4 a b x y z w := by
  unfold s4Matrix s4
  exact det_quadratic_padded _ _ _ _ _ _

theorem matrix_swap_middle (a b x y z w : K) :
    Matrix.det (s4Matrix a b x y z w) =
      Matrix.det (s4Matrix a b x z y w) := by
  rw [matrix_eq_s4, matrix_eq_s4, swap_middle]

/-- Integer controls for the unmutated sign and for padding. -/
example : s4 (0 : ℤ) (-1) 0 1 2 3 = 29584 := by
  norm_num [s4, quadraticSylvester]

example : s4 (0 : ℤ) (-1) 0 2 1 3 = 29584 := by
  norm_num [s4, quadraticSylvester]

example : quadraticSylvester (0 : ℤ) 0 1 0 0 1 = 0 := by
  norm_num [quadraticSylvester]

/-- Wrong sign in the formula must not satisfy the same swap. -/
example : ((56 - 4 : ℤ)^2 + (-56 - 4)*(4*56 - 4*(-56))) ≠
    ((100 - 32 : ℤ)^2 + (-80 - 16)*(100 + 160)) := by
  norm_num

end HigherSummandS4Probe

#print axioms HigherSummandS4Probe.det_quadratic_padded
#print axioms HigherSummandS4Probe.swap_first
#print axioms HigherSummandS4Probe.swap_last
#print axioms HigherSummandS4Probe.swap_middle
#print axioms HigherSummandS4Probe.matrix_eq_s4
#print axioms HigherSummandS4Probe.matrix_swap_middle
