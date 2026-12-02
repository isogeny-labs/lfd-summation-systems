import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.Algebra.Polynomial.BigOperators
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


/-!
## Weighted determinant degree adapter (2026-12-02)
Uncompiled candidate, successor to #241 and tracking-only frozen #250.
Structure: Matrix over Polynomial R, CommRing R (zero divisors allowed).
Reuse pinned Mathlib Polynomial.natDegree_prod_le, natDegree_sum_le_of_forall_le,
natDegree_mul_le_of_le, natDegree_intCast, Matrix.det_apply', Equiv.sum_comp.
Pinned Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b:
BigOperators.lean d36053a924df8f4cd78d7da2888f6d692227cebc;
Degree/Definitions ec0045975d450fa4b5fc7320622ceaecc3527bef;
determinant c09346a7bda5e066e0bfc29379af5f2f26316251;
Finset Defs 54b068b17542ec5c0a74dc585543568f2f96178f;
Finset Basic 2a517def13c09d33db7ab7262df75f78dbd0a233.
Do not redo finite-product or sum inductions; existing library laws suffice.
Generic weighted determinant bound is upstream candidate; instance obligations
are row entry guards and row partition; endpoint is padded resultant bound.
Inheritance: polynomial ring operations by instance, determinant by Matrix.det,
row permutation by Equiv, row weights by qualified paddedMatrix convention.
All rows/columns quantified, no nonzero leading coefficients, no field or
nonempty-block assumption. Assembly probe in this module pending pinned CI.
Written controls: d=0,e=2 yields 2*a; d=3,e=0 yields 3*b;
d=3,e=2,a=0,b=2 yields 6; zero determinant degree 0. No RNG or timing.
Startup main db54ccfc4093c0e12eeeea7e95560b7e4dc8ffb1; successor base
38e7aef21b01c02a04a85866eb7460919ccf5179. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615;
goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; scoped formal/docs/experiments
AGENTS 404. #45/#163/#171/#241 merged; #241 released; #250 became ready
before source push; no source write to frozen branch. Same bounded writer.
KB sources c35589d6b4295774af0b2ff3b7eae32c135da9c1 inspected; atlas read
UnicodeDecodeError; no KB/LSP/delegation tool exposed. Workspace #264 open,
prior component index pending integration. This unqualified candidate is
not a new result-index standing; handoff only pending CI.
Lean 4.19.0 pinned; command -v lean/lake/elan/rustc/cargo/gh absent.
No kernel execution, independent review, paid compute or new scientific result.
GPT-6.2 exact version/effort unknown, cap unknown, peak one coordinator.
Next: retrieve exact pinned CI logs and qualify/repair four declarations.
Then generic elimination interchange, canonical recursion, actual normalized
source specialization, prime-field target existence and independent review.
Written slope 1/14; sharp 1/4 conjecture; no full theorem claim.
-/

open scoped BigOperators Polynomial

theorem natDegree_det_le_rowWeight {ι : Type*} [Fintype ι] [DecidableEq ι]
    (M : Matrix ι ι R[X]) (W : ι → ℕ)
    (h : ∀ i j, (M i j).natDegree ≤ W i) :
    M.det.natDegree ≤ ∑ i, W i := by
  classical
  rw [Matrix.det_apply']
  refine Polynomial.natDegree_sum_le_of_forall_le _ _ ?_
  intro σ _
  have hp : (∏ i, M (σ i) i).natDegree ≤ ∑ i, W i := calc
    (∏ i, M (σ i) i).natDegree ≤ ∑ i, (M (σ i) i).natDegree :=
      Polynomial.natDegree_prod_le _ _
    _ ≤ ∑ i, W (σ i) := Finset.sum_le_sum fun i _ => h (σ i) i
    _ = ∑ i, W i := Equiv.sum_comp σ W
  have hs : (((Equiv.Perm.sign σ : ℤ) : R[X])).natDegree ≤ 0 := by simp
  simpa only [zero_add] using Polynomial.natDegree_mul_le_of_le hs hp

theorem sum_rowWeight (d e a b : ℕ) :
    (∑ i : Fin (d + e), if i.val < e then a else b) = e*a + d*b := by
  rw [Fin.sum_univ_eq_sum_range (fun i : ℕ => if i < e then a else b)]
  rw [Nat.add_comm d e, Finset.sum_range_add]
  have ha : (∑ i ∈ Finset.range e, if i < e then a else b) = e*a := by
    calc
      _ = ∑ _i ∈ Finset.range e, a := by
        apply Finset.sum_congr rfl
        intro i hi
        rw [if_pos (Finset.mem_range.mp hi)]
      _ = _ := by simp [nsmul_eq_mul]
  have hb : (∑ i ∈ Finset.range d, if e+i < e then a else b) = d*b := by
    calc
      _ = ∑ _i ∈ Finset.range d, b := by
        apply Finset.sum_congr rfl
        intro i _
        rw [if_neg (by omega)]
      _ = _ := by simp [nsmul_eq_mul]
  rw [ha, hb]

theorem paddedMatrix_degree_entry (d e a b : ℕ) (F G : ℕ → R[X])
    (hF : ∀ n, (F n).natDegree ≤ a) (hG : ∀ n, (G n).natDegree ≤ b)
    (i j : Fin (d + e)) :
    (paddedMatrix d e F G i j).natDegree ≤ (if i.val < e then a else b) := by
  by_cases h : i.val < e
  · by_cases h' : i.val ≤ j.val ∧ j.val ≤ i.val + d
    · simp only [paddedMatrix, if_pos h, if_pos h']
      exact hF _
    · simp only [paddedMatrix, if_pos h, if_neg h', Polynomial.natDegree_zero]
      exact Nat.zero_le _
  · by_cases h' : i.val - e ≤ j.val ∧ j.val ≤ i.val
    · simp only [paddedMatrix, if_neg h, if_pos h']
      exact hG _
    · simp only [paddedMatrix, if_neg h, if_neg h', Polynomial.natDegree_zero]
      exact Nat.zero_le _

theorem natDegree_paddedResultant_le (d e a b : ℕ) (F G : ℕ → R[X])
    (hF : ∀ n, (F n).natDegree ≤ a) (hG : ∀ n, (G n).natDegree ≤ b) :
    (paddedResultant d e F G).natDegree ≤ e*a + d*b := by
  unfold paddedResultant
  calc
    _ ≤ ∑ i : Fin (d + e), if i.val < e then a else b :=
      natDegree_det_le_rowWeight _ _ (paddedMatrix_degree_entry d e a b F G hF hG)
    _ = _ := sum_rowWeight d e a b


/-!
## Newton recurrence adapter (2026-12-02)
LFD-HIGHER-SUMMAND-GROWTH only. Uncompiled proof candidate for the
division-free root-product assembly in experiments/higher-summand-growth-20261201/root-product/CHECKPOINT.md
(blob 8e44d2abf386035d445efaa9c1815201039b1366).
Relative coefficient t corresponds to basis index j+t. The recurrence
branches on the first multiplication by X: either advance the starting
basis index or stay and multiply by alpha_j. It requires no distinctness,
division, or domain assumption. All k,j,t quantified, including k=0.
For matrix dimension N=d+e restrict j+k<N after the generic identity.
Next after kernel qualification: sum over Q coefficients to obtain
B_j Q with diagonal Q(alpha_j), construct U/H/T and prove UM=HT.
No resultant root-product, generic interchange or full growth promotion.
-/

noncomputable def newtonPrefix (α : ℕ → R) : ℕ → R[X]
  | 0 => 1
  | n + 1 => (Polynomial.X - Polynomial.C (α n)) * newtonPrefix α n

theorem X_mul_newtonPrefix (α : ℕ → R) (j : ℕ) :
    Polynomial.X * newtonPrefix α j =
      newtonPrefix α (j+1) + Polynomial.C (α j) * newtonPrefix α j := by
  simp only [newtonPrefix]
  ring

/-- Expansion coefficient at relative basis index t after k multiplications. -/
def newtonCoeff (α : ℕ → R) : ℕ → ℕ → ℕ → R
  | 0, _, 0 => 1
  | 0, _, _+1 => 0
  | k+1, j, 0 => α j * newtonCoeff α k j 0
  | k+1, j, t+1 =>
      newtonCoeff α k (j+1) t + α j * newtonCoeff α k j (t+1)

theorem newtonCoeff_outside (α : ℕ → R) (k j t : ℕ) (h : k < t) :
    newtonCoeff α k j t = 0 := by
  induction k generalizing j t with
  | zero =>
    cases t with
    | zero => omega
    | succ t => rfl
  | succ k ih =>
    cases t with
    | zero => omega
    | succ t =>
      simp only [newtonCoeff, ih (j+1) t (by omega),
        ih j (t+1) (by omega), mul_zero, add_zero]

theorem newtonCoeff_diagonal (α : ℕ → R) (k j : ℕ) :
    newtonCoeff α k j 0 = (α j)^k := by
  induction k with
  | zero => simp [newtonCoeff]
  | succ k ih => simp only [newtonCoeff, ih, pow_succ']

noncomputable def newtonTerm (α : ℕ → R) (k j t : ℕ) : R[X] :=
  Polynomial.C (newtonCoeff α k j t) * newtonPrefix α (j+t)

theorem newtonTerm_zero (α : ℕ → R) (k j : ℕ) :
    newtonTerm α (k+1) j 0 =
      Polynomial.C (α j) * newtonTerm α k j 0 := by
  simp only [newtonTerm, newtonCoeff, map_mul, mul_assoc]

theorem newtonTerm_succ (α : ℕ → R) (k j t : ℕ) :
    newtonTerm α (k+1) j (t+1) =
      newtonTerm α k (j+1) t +
        Polynomial.C (α j) * newtonTerm α k j (t+1) := by
  simp only [newtonTerm, newtonCoeff, map_add, map_mul]
  have h : j + (t+1) = j+1+t := by omega
  rw [h]
  ring

theorem newton_sum_step (α : ℕ → R) (k j : ℕ) :
    (∑ t ∈ Finset.range (k+2), newtonTerm α (k+1) j t) =
      (∑ t ∈ Finset.range (k+1), newtonTerm α k (j+1) t) +
        Polynomial.C (α j) *
          (∑ t ∈ Finset.range (k+1), newtonTerm α k j t) := by
  have hlast : newtonTerm α k j (k+1) = 0 := by
    simp only [newtonTerm, newtonCoeff_outside α k j (k+1) (by omega),
      map_zero, zero_mul]
  have hs : (∑ t ∈ Finset.range (k+2), newtonTerm α k j t) =
      ∑ t ∈ Finset.range (k+1), newtonTerm α k j t := by
    rw [Finset.sum_range_succ, hlast, add_zero]
  rw [← hs]
  rw [Finset.sum_range_succ' (newtonTerm α (k+1) j) (k+1),
    Finset.sum_range_succ' (newtonTerm α k j) (k+1)]
  simp only [newtonTerm_succ, newtonTerm_zero, Finset.sum_add_distrib,
    mul_add, Finset.mul_sum]
  ring

theorem newton_power_expand (α : ℕ → R) (k j : ℕ) :
    (Polynomial.X : R[X])^k * newtonPrefix α j =
      ∑ t ∈ Finset.range (k+1), newtonTerm α k j t := by
  induction k generalizing j with
  | zero => simp [newtonTerm, newtonCoeff]
  | succ k ih =>
    calc
      _ = (Polynomial.X : R[X])^k *
          (Polynomial.X * newtonPrefix α j) := by rw [pow_succ, mul_assoc]
      _ = (Polynomial.X : R[X])^k * newtonPrefix α (j+1) +
          Polynomial.C (α j) *
            ((Polynomial.X : R[X])^k * newtonPrefix α j) := by
              rw [X_mul_newtonPrefix, mul_add]
              ring
      _ = _ := by rw [newton_sum_step, ← ih (j+1), ← ih j]

/-!
### Producer-side checks and run record
Hand controls: k=0 coefficient vector [1]; k=1 [alpha_j,1];
k=2 [alpha_j^2,alpha_j+alpha_(j+1),1];
k=3 [alpha_j^3,alpha_j^2+alpha_j*alpha_(j+1)+alpha_(j+1)^2,
alpha_j+alpha_(j+1)+alpha_(j+2),1].
For alpha=(2,3,5), j=0, k=3: [8,19,10,1].
With B1=X-2, B2=X^2-5X+6, B3=X^3-10X^2+31X-30,
8+19B1+10B2+B3=X^3. Mutation 19 -> 18 leaves -(X-2).
Repeated alpha_j=2 produces [8,12,6,1] for k=3 (binomial control).
These are handwritten algebra checks, not executable tests.
Pinned Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b,
Finset Basic blob 2a517def13c09d33db7ab7262df75f78dbd0a233:
sum_range_succ and sum_range_succ' generated by to_additive,
latter isolates index zero after shifted sum. Existing polynomial
BigOperators blob d36053a924df8f4cd78d7da2888f6d692227cebc.
Startup main a310d5a251f17c1d032b161e92f25c247f3af49f;
root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615;
goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd.
#45/#163/#171/#262/#263 merged; #262 and #263 explicitly released;
stale ACTIVE root-product line reconciled. Open PR search empty at startup;
#269 tracking-first dedicated branch. Scoped formal/docs/experiments/lead
AGENTS and Dec2 daily session log returned 404. Live padded source blob
3c5c996fd77cc1fb32c6853477670b05fb0b3c70 and root-product checkpoint read.
Knowledge ACTIVE blob 2469b9719705453bce0166975726a6915b80882b; workspace
main index blob a8b9ddad2e5abc39e3c6ae04df3097d7540188ae did not contain
the lead by text match; prior #264 index handoff remains qualification-only.
No new qualified result to index.
Commands: command -v lean lake elan rustc cargo git gh (only git);
git ls-remote https://github.com/isogeny-labs/lfd-summation-systems.git HEAD
failed DNS (Could not resolve host: github.com). Connector reads and
tracking writes succeeded; no local Lean/Rust, RNG, timing, paid compute or
independent review. GPT-6.2, exact build/effort and concurrency cap unknown;
no delegation interface exposed, peak one coordinator. Pinned Lean 4.19.0
from prior qualified checkpoint. All new declarations pending kernel check.
Lead remains active; bounded writer releases after verified publication.
Written slope 1/14, conjectured sharp slope 1/4; no full theorem claim.
-/


/-!
## Polynomial-weighted Newton adapter (2026-12-02)
Uncompiled candidate; depends on the seven qualified recurrence declarations
in #278, CI 46881906493. Use a finite coefficient array with prescribed degree
e, not actual degree stripping. The following four statements do not need a
field, nonzero leading coefficient, or distinct roots. No matrix theorem yet.
-/

theorem newton_power_expand_padded (α : ℕ → R) (k j e : ℕ) (h : k ≤ e) :
    (Polynomial.X : R[X])^k * newtonPrefix α j =
      ∑ t ∈ Finset.range (e+1), newtonTerm α k j t := by
  induction e with
  | zero =>
    have hk : k = 0 := by omega
    subst k
    exact newton_power_expand α 0 j
  | succ e ih =>
    by_cases hk : k = e+1
    · subst k
      exact newton_power_expand α (e+1) j
    · have hk' : k ≤ e := by omega
      have hz : newtonTerm α k j (e+1) = 0 := by
        simp only [newtonTerm, newtonCoeff_outside α k j (e+1) (by omega),
          map_zero, zero_mul]
      rw [Finset.sum_range_succ, hz, add_zero]
      exact ih hk'

noncomputable def paddedPolynomial (e : ℕ) (G : ℕ → R) : R[X] :=
  ∑ k ∈ Finset.range (e+1), Polynomial.C (G k) * Polynomial.X^k

def weightedNewtonCoeff (α : ℕ → R) (G : ℕ → R) (e j t : ℕ) : R :=
  ∑ k ∈ Finset.range (e+1), G k * newtonCoeff α k j t

theorem weightedNewtonCoeff_outside (α : ℕ → R) (G : ℕ → R)
    (e j t : ℕ) (ht : e < t) : weightedNewtonCoeff α G e j t = 0 := by
  unfold weightedNewtonCoeff
  apply Finset.sum_eq_zero
  intro k hk
  have hkt : k < t := by have := Finset.mem_range.mp hk; omega
  rw [newtonCoeff_outside α k j t hkt, mul_zero]

theorem weightedNewtonCoeff_diagonal (α : ℕ → R) (G : ℕ → R) (e j : ℕ) :
    weightedNewtonCoeff α G e j 0 = (paddedPolynomial e G).eval (α j) := by
  simp only [weightedNewtonCoeff, paddedPolynomial, newtonCoeff_diagonal,
    Polynomial.eval_finset_sum, Polynomial.eval_mul, Polynomial.eval_C,
    Polynomial.eval_pow, Polynomial.eval_X]

theorem paddedPolynomial_mul_newtonPrefix (α : ℕ → R) (G : ℕ → R)
    (e j : ℕ) :
    paddedPolynomial e G * newtonPrefix α j =
      ∑ t ∈ Finset.range (e+1),
        Polynomial.C (weightedNewtonCoeff α G e j t) * newtonPrefix α (j+t) := by
  calc
    _ = ∑ k ∈ Finset.range (e+1),
        Polynomial.C (G k) *
          ((Polynomial.X : R[X])^k * newtonPrefix α j) := by
            simp only [paddedPolynomial, Finset.sum_mul, mul_assoc]
    _ = ∑ k ∈ Finset.range (e+1),
        ∑ t ∈ Finset.range (e+1),
          Polynomial.C (G k) * newtonTerm α k j t := by
            apply Finset.sum_congr rfl
            intro k hk
            have hk' : k ≤ e := by have := Finset.mem_range.mp hk; omega
            rw [newton_power_expand_padded α k j e hk', Finset.mul_sum]
    _ = ∑ t ∈ Finset.range (e+1),
        ∑ k ∈ Finset.range (e+1),
          Polynomial.C (G k) * newtonTerm α k j t := by
            exact Finset.sum_comm
    _ = _ := by
      apply Finset.sum_congr rfl
      intro t _
      simp only [weightedNewtonCoeff, map_sum, map_mul, newtonTerm,
        Finset.sum_mul, mul_assoc]

/-!
### Q-weighted checkpoint
Proof strategy: pad the power expansion by induction on e, adding zero
terms by newtonCoeff_outside; distribute coefficient multiplication,
exchange finite sums, then factor the common B_(j+t). Diagonal by
eval_finset_sum, eval_mul, eval_C, eval_pow, eval_X. All statements quantify
over arbitrary CommRing, including repeated roots, e=0 and zero Q.
Hand controls (not executed): e=0 gives G0*B_j; e=2, j=0,
alpha=(2,3), G=(7,-1,0) gives (5,-1,0), Q(2)=5 and
5 B0 - B1 = 7-X. Mutation diagonal 7 instead of 5 leaves constant
error 2. For e=2, G=(1,0,1), repeated alpha=(2,2) gives (5,4,1),
5+4(X-2)+(X-2)^2=1+X^2. Zero coefficients give all zeros.
No random experiment or benchmark.
Pinned Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b:
Eval/Defs blob 2ba050083966e8b1e4b0505114dc0014eb3e3d6d;
Ring/Finset blob c73dd83fb59e99e8c7029d9f176ce82d564b8cc4;
Basic polynomial blob 27b1aeef8692ddacaf15cfcebeef5ea4034c18bf.
Inspected exact evaluation and distribution signatures, not a Lean run.
Source base a9b4b87820a390e6c70866c10d9b2a67addcd5be; prior source blob
8c3243be4697bb65895cd94ba9ae7e8800a637b4. Root AGENTS
16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief
3a3e94b050f1960a7ea721aea729f582f8885dfd, ACTIVE
cbf0228cf27a5d5d7c13ef0ecde18fb2a7acaa34. Scoped formal/docs/experiments/
lead AGENTS and daily Dec1/Dec2 session logs returned 404. #45/#163/#171/
#201/#278 merged; #201 and #278 explicit writer release; open same-lead PR
search empty. Tracking-first #284. Knowledge ACTIVE
2469b9719705453bce0166975726a6915b80882b no lead match; KB/workspace code
search no matches. Workspace #264 open, previous 122 qualified index entries
reported in live PR, no new qualified record yet. Dedicated atlas read
not established. No foreign Conductor requirement.
GPT-6.2 exact build and thinking unknown; no delegation or effort control
exposed, concurrency cap unknown, peak one coordinator.
No local Lean execution or independent review; pending pinned CI 4.19.0.
Next: qualify four statements; use paddedPolynomial with exact coefficient
rows to assemble U/H/T and descending triangular determinant binding.
Root-product, interchange, arbitrary-summand recursion, actual normalized
source specialization and prime-field target existence remain open.
Written slope 1/14; sharp 1/4 conjectural; no full theorem promotion.
-/


/-!
## Descending coefficient-row adapter (2026-12-02)
Uncompiled candidates following #294 weighted Newton qualification,
checkpoint blob e3db29090b725f63787eac0b05d2e71395671559.
Arbitrary CommRing; prescribed degree, never actual-degree stripping.
-/
theorem coeff_paddedPolynomial (e : ℕ) (G : ℕ → R) (n : ℕ) :
    (paddedPolynomial e G).coeff n = if n ≤ e then G n else 0 := by
  rw [paddedPolynomial, Polynomial.finset_sum_coeff]
  simp only [Polynomial.coeff_C_mul_X_pow]
  by_cases hn : n ≤ e
  · rw [if_pos hn]
    calc
      _ = (if n = n then G n else 0) := by
        apply Finset.sum_eq_single n
        · intro b _ hb
          rw [if_neg (Ne.symm hb)]
        · intro h
          exact (h (Finset.mem_range.mpr (by omega))).elim
      _ = _ := by simp
  · rw [if_neg hn]
    apply Finset.sum_eq_zero
    intro b hb
    have hbr := Finset.mem_range.mp hb
    rw [if_neg (show n ≠ b by omega)]

theorem newtonPrefix_coeff_above (α : ℕ → R) (j n : ℕ) (h : j < n) :
    (newtonPrefix α j).coeff n = 0 := by
  induction j generalizing n with
  | zero =>
    simp only [newtonPrefix, Polynomial.coeff_one, if_neg (show n ≠ 0 by omega)]
  | succ j ih =>
    have hx : (Polynomial.X * newtonPrefix α j).coeff n =
        (newtonPrefix α j).coeff (n-1) := by
      simpa only [pow_one, if_pos (show 1 ≤ n by omega)] using
        (Polynomial.coeff_X_pow_mul' (newtonPrefix α j) 1 n)
    rw [newtonPrefix, sub_mul, Polynomial.coeff_sub, hx, Polynomial.coeff_C_mul,
      ih (n-1) (by omega), ih n (by omega), mul_zero, sub_zero]

theorem newtonPrefix_coeff_diagonal (α : ℕ → R) (j : ℕ) :
    (newtonPrefix α j).coeff j = 1 := by
  induction j with
  | zero => simp [newtonPrefix]
  | succ j ih =>
    rw [newtonPrefix, sub_mul, Polynomial.coeff_sub, Polynomial.coeff_X_mul,
      Polynomial.coeff_C_mul, ih,
      newtonPrefix_coeff_above α j (j+1) (by omega), mul_zero, sub_zero]

theorem paddedMatrix_top_coeff (d e : ℕ) (F G : ℕ → R)
    (i c : Fin (d+e)) (hi : i.val < e) :
    paddedMatrix d e F G i c =
      ((Polynomial.X : R[X])^(e-1-i.val) * paddedPolynomial d F).coeff
        (d+e-1-c.val) := by
  have hc := c.isLt
  rw [paddedMatrix, if_pos hi, Polynomial.coeff_X_pow_mul', coeff_paddedPolynomial]
  by_cases hg : i.val ≤ c.val ∧ c.val ≤ i.val+d
  · have hs : e-1-i.val ≤ d+e-1-c.val := by omega
    have hd : d+e-1-c.val-(e-1-i.val) ≤ d := by omega
    have he : d-(c.val-i.val) = d+e-1-c.val-(e-1-i.val) := by omega
    simp only [if_pos hg, if_pos hs, if_pos hd, he]
  · rw [if_neg hg]
    by_cases hs : e-1-i.val ≤ d+e-1-c.val
    · have hd : ¬ d+e-1-c.val-(e-1-i.val) ≤ d := by omega
      simp only [if_pos hs, if_neg hd]
    · simp only [if_neg hs]

theorem paddedMatrix_bottom_coeff (d e : ℕ) (F G : ℕ → R)
    (i c : Fin (d+e)) (hi : ¬ i.val < e) :
    paddedMatrix d e F G i c =
      ((Polynomial.X : R[X])^(d-1-(i.val-e)) * paddedPolynomial e G).coeff
        (d+e-1-c.val) := by
  have hc := c.isLt
  have hir := i.isLt
  rw [paddedMatrix, if_neg hi, Polynomial.coeff_X_pow_mul', coeff_paddedPolynomial]
  by_cases hg : i.val-e ≤ c.val ∧ c.val ≤ i.val
  · have hs : d-1-(i.val-e) ≤ d+e-1-c.val := by omega
    have hd : d+e-1-c.val-(d-1-(i.val-e)) ≤ e := by omega
    have he : e-(c.val-(i.val-e)) =
        d+e-1-c.val-(d-1-(i.val-e)) := by omega
    simp only [if_pos hg, if_pos hs, if_pos hd, he]
  · rw [if_neg hg]
    by_cases hs : d-1-(i.val-e) ≤ d+e-1-c.val
    · have hd : ¬ d+e-1-c.val-(d-1-(i.val-e)) ≤ e := by omega
      simp only [if_pos hs, if_neg hd]
    · simp only [if_neg hs]

/-!
### Bounded checkpoint
Five candidates: padded coefficient support, Newton prefix upper support
and diagonal, top and bottom descending coefficient rows. Guard cases
separated before comparing shifted indices; omega uses inhabited Fin bounds.
Hand controls, not executed: d=2,e=1 rows (F2,F1,F0),(G1,G0,0),(0,G1,G0).
d=0,e=2: F0 times identity; d=2,e=0: G0 times identity; d=e=0 no indices.
Alpha=(2,3): B2=X^2-5X+6, coefficient at 2 is 1, at 3 is 0.
Incorrect first bottom shift d instead of d-1, d=2,e=1,Q=X,
gives truncated row (0,0,0) instead of (1,0,0).
Pinned Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b:
Basic blob 27b1aeef8692ddacaf15cfcebeef5ea4034c18bf;
Coeff blob 0f8054b4278b699efce06cbd87862732cba4049b.
Inspected finset_sum_coeff, coeff_C_mul_X_pow, coeff_X_pow_mul',
coeff_X_mul, coeff_C_mul, coeff_sub, coeff_one.
Startup main c065aa43c82563808a9fd0e45ba69de53a042c05;
AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615;
goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd;
ACTIVE 364168414b7b8e49f48104dccdfda515474f3c95.
#45/#163/#171/#201/#294 merged; #201/#294 writers released.
No open same-lead search hits at startup. Tracking-first #302/#303 became
ready externally before substantive write; freezes respected, same writer.
Scoped formal/docs/experiments AGENTS and Dec2 daily log 404.
Knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b no lead match;
research-kb/docs/lead-atlas.md and knowledge/docs/lead-atlas.md 404.
Workspace main index a8b9ddad2e5abc39e3c6ae04df3097d7540188ae stale,
live draft #264 at 75f5621db8ef0b754d0ad919d8197927bdd5ac25 retains prior
qualification; no newly qualified entry. No foreign Conductor gate.
Local command -v lean lake elan rustc cargo git gh: only git;
git ls-remote DNS failure exit 128. Connector publication.
No new Lean run, RNG, scientific computation, benchmark, paid compute
or independent review. GPT-6.2 exact build/effort unknown; no delegation
or effort control exposed, cap unknown, peak one coordinator.
Next qualify five declarations in pinned Lean 4.19.0, then define T and
prove diagonal and below-diagonal zeros, assemble U*M=H*T with exact
finite reindexing. Root-product, interchange, source specialization,
prime-field target existence and independent review remain open.
Written slope 1/14; sharp 1/4 conjectural. No full theorem promotion.
-/


/-!
## Descending Newton matrices (2026-12-02)
Candidate only, conditional on the five still-unqualified row declarations
from #304. No claim of the matrix product equality. All three matrices
share the exact Fin (d+e) index convention of paddedMatrix.
-/

noncomputable def newtonBasisMatrix (α : ℕ → R) (N : ℕ) :
    Matrix (Fin N) (Fin N) R :=
  fun i c => (newtonPrefix α (N-1-i.val)).coeff (N-1-c.val)

theorem newtonBasisMatrix_upper (α : ℕ → R) (N : ℕ) :
    (newtonBasisMatrix α N).BlockTriangular id := by
  intro i c hc
  change c.val < i.val at hc
  have hi := i.isLt
  have hj := c.isLt
  change (newtonPrefix α (N-1-i.val)).coeff (N-1-c.val) = 0
  exact newtonPrefix_coeff_above α _ _ (by omega)

theorem newtonBasisMatrix_diag (α : ℕ → R) (N : ℕ) (i : Fin N) :
    newtonBasisMatrix α N i i = 1 := by
  exact newtonPrefix_coeff_diagonal α (N-1-i.val)

theorem newtonBasisMatrix_det (α : ℕ → R) (N : ℕ) :
    (newtonBasisMatrix α N).det = 1 := by
  rw [Matrix.det_of_upperTriangular (newtonBasisMatrix_upper α N)]
  simp only [newtonBasisMatrix_diag, Finset.prod_const_one]

noncomputable def newtonRowMatrix (α : ℕ → R) (d e : ℕ) :
    Matrix (Fin (d+e)) (Fin (d+e)) R :=
  fun i c => if i.val < e then (if i = c then 1 else 0)
    else if c.val < e then 0 else newtonBasisMatrix α (d+e) i c

theorem newtonRowMatrix_upper (α : ℕ → R) (d e : ℕ) :
    (newtonRowMatrix α d e).BlockTriangular id := by
  intro i c hc
  have hn : i ≠ c := by
    intro h
    subst c
    exact (lt_irrefl _ hc)
  by_cases hi : i.val < e
  · simp only [newtonRowMatrix, if_pos hi, if_neg hn]
  · by_cases hj : c.val < e
    · simp only [newtonRowMatrix, if_neg hi, if_pos hj]
    · simp only [newtonRowMatrix, if_neg hi, if_neg hj]
      exact newtonBasisMatrix_upper α (d+e) hc

theorem newtonRowMatrix_diag (α : ℕ → R) (d e : ℕ) (i : Fin (d+e)) :
    newtonRowMatrix α d e i i = 1 := by
  by_cases hi : i.val < e
  · simp [newtonRowMatrix, hi]
  · simp only [newtonRowMatrix, if_neg hi, newtonBasisMatrix_diag]

theorem newtonRowMatrix_det (α : ℕ → R) (d e : ℕ) :
    (newtonRowMatrix α d e).det = 1 := by
  rw [Matrix.det_of_upperTriangular (newtonRowMatrix_upper α d e)]
  simp only [newtonRowMatrix_diag, Finset.prod_const_one]

noncomputable def newtonProductMatrix (α : ℕ → R) (G : ℕ → R)
    (a : R) (d e : ℕ) : Matrix (Fin (d+e)) (Fin (d+e)) R :=
  fun i c => if i.val < e then (if i = c then a else 0)
    else if c.val ≤ i.val ∧ i.val-c.val ≤ e then
      weightedNewtonCoeff α G e (d+e-1-i.val) (i.val-c.val)
    else 0

theorem newtonProductMatrix_lower (α : ℕ → R) (G : ℕ → R)
    (a : R) (d e : ℕ) :
    (newtonProductMatrix α G a d e).BlockTriangular
      (fun i : Fin (d+e) => (OrderDual.toDual i : OrderDual (Fin (d+e)))) := by
  intro i c hc
  change i.val < c.val at hc
  have hn : i ≠ c := by
    intro h
    subst c
    omega
  have hg : ¬ (c.val ≤ i.val ∧ i.val-c.val ≤ e) := by omega
  by_cases hi : i.val < e
  · simp only [newtonProductMatrix, if_pos hi, if_neg hn]
  · simp only [newtonProductMatrix, if_neg hi, if_neg hg]

theorem newtonProductMatrix_diag (α : ℕ → R) (G : ℕ → R)
    (a : R) (d e : ℕ) (i : Fin (d+e)) :
    newtonProductMatrix α G a d e i i =
      if i.val < e then a
      else (paddedPolynomial e G).eval (α (d+e-1-i.val)) := by
  by_cases hi : i.val < e
  · simp [newtonProductMatrix, hi]
  · simp only [newtonProductMatrix, if_neg hi, Nat.sub_self,
      le_refl, Nat.zero_le, and_self, if_true, weightedNewtonCoeff_diagonal]

theorem newtonProductMatrix_det (α : ℕ → R) (G : ℕ → R)
    (a : R) (d e : ℕ) :
    (newtonProductMatrix α G a d e).det =
      ∏ i : Fin (d+e), if i.val < e then a
      else (paddedPolynomial e G).eval (α (d+e-1-i.val)) := by
  rw [Matrix.det_of_lowerTriangular _ (newtonProductMatrix_lower α G a d e)]
  simp only [newtonProductMatrix_diag]

/-- The determinant consequence is conditional on the actual matrix
factorization. This does not supply the missing factorization hypothesis. -/
theorem paddedResultant_of_newton_factorization (α : ℕ → R) (F G : ℕ → R)
    (a : R) (d e : ℕ)
    (h : newtonRowMatrix α d e * paddedMatrix d e F G =
      newtonProductMatrix α G a d e * newtonBasisMatrix α (d+e)) :
    paddedResultant d e F G =
      ∏ i : Fin (d+e), if i.val < e then a
      else (paddedPolynomial e G).eval (α (d+e-1-i.val)) := by
  have hd := congrArg Matrix.det h
  rw [Matrix.det_mul, Matrix.det_mul, newtonRowMatrix_det,
      newtonBasisMatrix_det, one_mul, mul_one, newtonProductMatrix_det] at hd
  exact hd

/-!
### Matrix triangularity checkpoint
T uses descending coefficient indices; U is a top identity and the
bottom restriction of T (no separate Fin cast); H uses guarded i-c
weighted coefficients. Ten candidate theorem declarations (T/U/H triangularity, diagonal,
determinant, and conditional determinant consequence); three new definitions.
The hypothesis of paddedResultant_of_newton_factorization is NOT proved.
Next prove coefficient reconstruction and exact finite reindexing for
U*M=H*T, split/reverse the product, and require pinned qualification.
Hand control (not executed): d=2,e=1, alpha=(2,3), Q=7-X,
P=a(X^2-5X+6). T=[[1,-5,6],[0,1,-2],[0,0,1]],
U=[[1,0,0],[0,1,-2],[0,0,1]], H=[[a,0,0],[-1,4,0],[0,-1,5]].
Both product matrices have rows (a,-5a,6a),(-1,9,-14),(0,-1,7);
det=20a. Negative control using transposed H violates the second row
and produces an upper-right nonzero entry over the integers; no distinct-root
or leading-unit assumption. For N=0 all statements are empty-index
or empty-product cases. For e=0, H is diagonal with G0; for d=0,
U is identity and H=a identity; no inhabited invalid Fin index.
Pinned Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b:
Block.lean blob 78acd25b711fea2454b610b5467d2861991b81eb:
BlockTriangular definition, det_of_upperTriangular and det_of_lowerTriangular
inspected. Determinant/Basic blob c09346a7bda5e066e0bfc29379af5f2f26316251.
Startup main 1efb80dfa185e7f463df4da83406d6a8a37c9fcb, source
c4c95870c84c22ac3f43d4a13378d2a395c4bccd; #45/#163/#171/#201/#304 merged,
#201/#304 explicitly released, open same-lead search no results. Root AGENTS
and goal_brief read, ACTIVE blob 4d749fbf6d387947bc8836e9ece109a38d27b4a0.
Scoped formal/docs/experiments AGENTS and daily Dec2 log returned 404;
knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b no lead match,
knowledge and research-kb docs/lead-atlas.md returned 404.
Workspace #264 open draft at 75f5621db8ef0b754d0ad919d8197927bdd5ac25,
prior 123 entries recorded; no new qualified result, index unchanged.
Qualification check: exact #304 final head 8c0f4889187e84f8c3d4e6023e3c34dd827fc938,
substantive head 27dd788c65ef3712ae1ccacf7241aa9afd85975e and merge
417ef852192c98affcc0768fb5ed895efed3dd1e returned no matching workflow runs
for queried pull_request/push events (no qualification inferred).
Combined status for final head empty. Local command -v lean lake elan rustc
cargo git gh returned git only; git ls-remote DNS failed exit 128.
No Lean execution, RNG, scientific computation, timing, paid compute,
or independent reviewer. Candidate proofs checked by hand against source
signatures only. GPT-6.2, exact build/effort unknown, worker cap not exposed,
peak one coordinator, zero delegated workers.
Written lower slope 1/14, sharp 1/4 conjectural; source specialization,
prime-field target existence, independent review remain open.
-/


/-!
## Shifted Newton row correction (2026-12-02)
Preserve the qualified original U and its conditional theorem verbatim.
The top identity block is refuted by the #321 written counterexample.
The corrected U is a separate definition; no unconditional matrix
factorization or root-product theorem is claimed here.
-/

/-- Concatenation of a prefix and a prefix starting at the next root. -/
theorem newtonPrefix_append (α : ℕ → R) (d s : ℕ) :
    newtonPrefix α d * newtonPrefix (fun n => α (d+n)) s =
      newtonPrefix α (d+s) := by
  induction s with
  | zero => simp [newtonPrefix]
  | succ s ih =>
    rw [show d + (s+1) = d+s+1 by omega]
    change newtonPrefix α d *
      ((Polynomial.X - Polynomial.C (α (d+s))) *
        newtonPrefix (fun n => α (d+n)) s) =
      (Polynomial.X - Polynomial.C (α (d+s))) * newtonPrefix α (d+s)
    rw [← ih]
    ring

/-- The upper block changes the monomial shifts of P to shifted Newton
prefixes. The bottom block is unchanged. Both off-blocks vanish. -/
noncomputable def shiftedNewtonRowMatrix (α : ℕ → R) (d e : ℕ) :
    Matrix (Fin (d+e)) (Fin (d+e)) R :=
  fun i c => if i.val < e then
    if c.val < e then
      (newtonPrefix (fun n => α (d+n)) (e-1-i.val)).coeff (e-1-c.val)
    else 0
  else if c.val < e then 0 else newtonBasisMatrix α (d+e) i c

theorem shiftedNewtonRowMatrix_upper (α : ℕ → R) (d e : ℕ) :
    (shiftedNewtonRowMatrix α d e).BlockTriangular id := by
  intro i c hc
  change c.val < i.val at hc
  by_cases hi : i.val < e
  · have hj : c.val < e := by omega
    simp only [shiftedNewtonRowMatrix, if_pos hi, if_pos hj]
    exact newtonPrefix_coeff_above (fun n => α (d+n)) _ _ (by omega)
  · by_cases hj : c.val < e
    · simp only [shiftedNewtonRowMatrix, if_neg hi, if_pos hj]
    · simp only [shiftedNewtonRowMatrix, if_neg hi, if_neg hj]
      exact newtonBasisMatrix_upper α (d+e) hc

theorem shiftedNewtonRowMatrix_diag (α : ℕ → R) (d e : ℕ)
    (i : Fin (d+e)) : shiftedNewtonRowMatrix α d e i i = 1 := by
  by_cases hi : i.val < e
  · simp only [shiftedNewtonRowMatrix, if_pos hi]
    exact newtonPrefix_coeff_diagonal (fun n => α (d+n)) _
  · simp only [shiftedNewtonRowMatrix, if_neg hi, newtonBasisMatrix_diag]

theorem shiftedNewtonRowMatrix_det (α : ℕ → R) (d e : ℕ) :
    (shiftedNewtonRowMatrix α d e).det = 1 := by
  rw [Matrix.det_of_upperTriangular (shiftedNewtonRowMatrix_upper α d e)]
  simp only [shiftedNewtonRowMatrix_diag, Finset.prod_const_one]

/-- Conditional only: the corrected product equality is still an obligation. -/
theorem paddedResultant_of_shifted_newton_factorization
    (α : ℕ → R) (F G : ℕ → R) (a : R) (d e : ℕ)
    (h : shiftedNewtonRowMatrix α d e * paddedMatrix d e F G =
      newtonProductMatrix α G a d e * newtonBasisMatrix α (d+e)) :
    paddedResultant d e F G =
      ∏ i : Fin (d+e), if i.val < e then a
      else (paddedPolynomial e G).eval (α (d+e-1-i.val)) := by
  have hd := congrArg Matrix.det h
  rw [Matrix.det_mul, Matrix.det_mul, shiftedNewtonRowMatrix_det,
      newtonBasisMatrix_det, one_mul, mul_one, newtonProductMatrix_det] at hd
  exact hd

/-- Regression for the old top identity block, with prescribed degrees 1,2.
The first row's second coefficient is -2 on the left and -5 on the right. -/
theorem old_newton_factorization_counterexample :
    newtonRowMatrix (fun n => if n = 0 then (2 : ℤ) else 3) 1 2 *
      paddedMatrix 1 2
        (fun n => if n = 0 then (-2 : ℤ) else if n = 1 then 1 else 0)
        (fun n => if n = 0 then (1 : ℤ) else 0) ≠
      newtonProductMatrix (fun n => if n = 0 then (2 : ℤ) else 3)
        (fun n => if n = 0 then (1 : ℤ) else 0) 1 1 2 *
      newtonBasisMatrix (fun n => if n = 0 then (2 : ℤ) else 3) 3 := by
  intro h
  have hc := congrArg (fun M : Matrix (Fin 3) (Fin 3) ℤ => M 0 1) h
  norm_num [Matrix.mul_apply, Fin.sum_univ_succ, newtonRowMatrix,
    paddedMatrix, newtonProductMatrix, newtonBasisMatrix, newtonPrefix,
    sub_mul, Polynomial.coeff_sub, Polynomial.coeff_X_mul,
    Polynomial.coeff_C_mul] at hc

/-!
### Durable checkpoint: shifted row adapter
Lead LFD-HIGHER-SUMMAND-GROWTH only; predecessor #321 and canonical
#45/#163/#171 merged; #201/#321 bounded writers released. Startup main
b19ddcfbf43e0ba55d093bc24eaeeefc8b24cf1e; original formal source
efdfc7fad10c8cb884982413b928afe3b5691e3a, qualification checkpoint
724b47c67d66ed7c1f4a15c99ce888c5afe7f892. No open same-lead PR found.
AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; goal_brief
3a3e94b050f1960a7ea721aea729f582f8885dfd. Tracking-first draft #324;
no foreign Conductor gate. Scoped formal/docs/experiments AGENTS and
Dec2 daily log return 404. research-kb README b4b845e3151e764c7542c0b82c29b13f653b236c
explains live catalog is git-ignored; docs/lead-atlas.md returned 404.
Knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b no lead match.
Workspace main results index 127827fd385d9d7466f2b650b3f0478671c04584
stale; live #264 e31930e61206ac38058012f61744233be0364321 retains 124
records and exact #321 evidence. No new qualified result; index unchanged.
Six new theorem candidates and one definition. All old declarations
retained, including conditional determinant reduction. Prefix concatenation
by induction on s, no distinct-root, field or leading-unit hypotheses.
Hand control d=1,e=2, a=1, roots 2,3, P=X-2, Q=1 padded to 2:
old U row (1,0,0) gives (-2) at column 1; shifted U row (1,-3,0)
gives -5, and corrected top row (1,-5,6). For alpha_1=0 the old
top row agrees, a matched positive hand control. d=0 gives U=T;
e=0 gives U=T on the bottom block only. These are written checks,
not executed tests. Negative regression tactic also awaits kernel check.
No new Lean execution: command -v lean lake elan rustc cargo git gh
found only git; git ls-remote github.com failed DNS exit 128. No scientific
computation, RNG, timing, paid compute or independent review. GPT-6.2,
exact build/effort unknown; no exposed effort or worker controls, cap
unknown, peak one coordinator. Source-only candidate, not qualified.
Next: qualify six declarations in pinned Lean 4.19.0, repair exact
diagnostics (especially finite numeral reduction in regression), prove
coefficient reconstruction and the two finite-index row bindings for
corrected U*M=H*T; split product and check generic elimination interchange.
Arbitrary-m source specialization, prime-field target existence and
independent review remain open. Written slope 1/14; sharp 1/4 conjectural.
-/

end HigherSummandPaddedProbe

#print axioms HigherSummandPaddedProbe.map_paddedMatrix
#print axioms HigherSummandPaddedProbe.map_paddedResultant
#print axioms HigherSummandPaddedProbe.matrix_two_two

#print axioms HigherSummandPaddedProbe.natDegree_det_le_rowWeight
#print axioms HigherSummandPaddedProbe.sum_rowWeight
#print axioms HigherSummandPaddedProbe.paddedMatrix_degree_entry
#print axioms HigherSummandPaddedProbe.natDegree_paddedResultant_le

#print axioms HigherSummandPaddedProbe.X_mul_newtonPrefix
#print axioms HigherSummandPaddedProbe.newtonCoeff_outside
#print axioms HigherSummandPaddedProbe.newtonCoeff_diagonal
#print axioms HigherSummandPaddedProbe.newtonTerm_zero
#print axioms HigherSummandPaddedProbe.newtonTerm_succ
#print axioms HigherSummandPaddedProbe.newton_sum_step
#print axioms HigherSummandPaddedProbe.newton_power_expand

/-!
## Newton recurrence compiler repair checkpoint (2026-12-02)
LFD-HIGHER-SUMMAND-GROWTH only. #269 merged and explicitly released.
Run 46872039722 cancelled. Successor CI 46872589249, tested head
6c06ea5ce071738f5580147d0367b77feaf18b72: Python self-tests passed, Lean audit
and aggregate check failed. Artifact 15601580579 archive SHA256
85f280ba70af42e13c546d636d163526a67025054db352d50604c56f43d32b89 verified.
Fresh _temp/lean-check/axioms.log SHA256
4235e423930f9a8d403646a13cb543e441d1a9d802ed52228b3facac54186cb1;
build.log SHA256 f6d28bb20f145db204cb3f1b51d029c2b4dc1bd7eab3c535f018bb46fc6b88ff.
Do not use the stale repository-path logs included in that archive.
Actual lake env lean N8PaddedResultantProbe.lean exited 1 in 3 s.
Two diagnostics at 209:4 and 247:4: failed to compile definition, consider
noncomputable because Polynomial.mul' does not have executable code.
Seven Newton theorem axiom lists were printed: newtonCoeff_diagonal
[propext]; X_mul_newtonPrefix, newtonCoeff_outside, newtonTerm_zero,
newtonTerm_succ, newton_sum_step, newton_power_expand each
[propext, Classical.choice, Quot.sound]. No proof-goal failure reported.
Module failed; not a qualified module result.
Repair only: mark newtonPrefix and newtonTerm noncomputable. Statements,
recurrence, imports and heartbeat limits unchanged. Reverse both token
edits to recover original source, ignoring this comment. Tested source
blob and live main source blob 0acc2d22aae50cd6fceb1b5f3c60f421ec695a9f.
Startup base 5121b2966ccedee50beed574cda4b9edeb6c9cc3; root AGENTS
16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief
3a3e94b050f1960a7ea721aea729f582f8885dfd, ACTIVE
e9f9be7506d0d5dad43cf8d916f8160a27692702. Scoped formal/docs/experiments/lead
AGENTS and Dec1/Dec2 daily logs returned 404. #45/#163/#171/#269 merged;
#269 and #262/#263 released; no same-lead open draft at startup.
#273 tracking-first became ready before repair push (first write attempt
rejected INVALID_ARGUMENT, no remote source changes). Respect freeze;
same bounded writer focused successor. No foreign Conductor gate.
Knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b and workspace main
index a8b9ddad2e5abc39e3c6ae04df3097d7540188ae no lead match; workspace
#264 open at 83986dbd2f644934a1e90e3dee306555aa9fb16d, prior qualified
components preserved, no new qualification to promote. Root-product
checkpoint 8e44d2abf386035d445efaa9c1815201039b1366 read.
Checks: sha256sum archive, unzip -l, unzip -p '*axioms.log', Python
zipfile/hashlib fresh log digest, source blob identity and reversible edit.
command -v lean lake elan rustc cargo git gh: only git; git ls-remote DNS
failure. GitHub connector worked. Lean 4.19.0 pinned, no new Lean execution,
Rust, RNG, paid compute or independent reviewer. GPT-6.2; exact build/effort,
cap unknown; peak one coordinator; no delegation interface. Next retrieve
repaired audit and require zero exit with seven allowed axiom lists before
Q-weighted expansion and triangular determinant binding. Source
specialization, target existence and independent review remain open.
Written slope 1/14; sharp 1/4 conjectural; no full theorem claim.
-/

#print axioms HigherSummandPaddedProbe.newton_power_expand_padded
#print axioms HigherSummandPaddedProbe.weightedNewtonCoeff_outside
#print axioms HigherSummandPaddedProbe.weightedNewtonCoeff_diagonal
#print axioms HigherSummandPaddedProbe.paddedPolynomial_mul_newtonPrefix

#print axioms HigherSummandPaddedProbe.coeff_paddedPolynomial
#print axioms HigherSummandPaddedProbe.newtonPrefix_coeff_above
#print axioms HigherSummandPaddedProbe.newtonPrefix_coeff_diagonal
#print axioms HigherSummandPaddedProbe.paddedMatrix_top_coeff
#print axioms HigherSummandPaddedProbe.paddedMatrix_bottom_coeff

#print axioms HigherSummandPaddedProbe.newtonBasisMatrix_upper
#print axioms HigherSummandPaddedProbe.newtonBasisMatrix_diag
#print axioms HigherSummandPaddedProbe.newtonBasisMatrix_det
#print axioms HigherSummandPaddedProbe.newtonRowMatrix_upper
#print axioms HigherSummandPaddedProbe.newtonRowMatrix_diag
#print axioms HigherSummandPaddedProbe.newtonRowMatrix_det
#print axioms HigherSummandPaddedProbe.newtonProductMatrix_lower
#print axioms HigherSummandPaddedProbe.newtonProductMatrix_diag
#print axioms HigherSummandPaddedProbe.newtonProductMatrix_det
#print axioms HigherSummandPaddedProbe.paddedResultant_of_newton_factorization

/-!
## Newton matrix diagnostic repair (2026-12-02)
LFD-HIGHER-SUMMAND-GROWTH only. #45/#163/#171/#308 merged, #308 body
explicitly releases bounded writer despite stale ACTIVE line; no open same-lead
search hits. Main ddd227d132b4826f0ff415ccbf56e36757359dc0; tested merge
7cadaa9911c094e0ebab5745f852dd2949f8b6df and main and #308 head all use
source blob d6a375ccff79a896be50e444d08b00b7a909eb6e. #304 run 46927649068
cancelled before Lean audit; #308 merge push run 46933702447 failed.
Python self-tests passed, Lean build/audit job failed at per-module checks.
Artifact 15637442974 archive SHA256
14d4eda50e026ffe94eac2cc1663eee10bedf31071c55ddfbf9ffd17548cda37 verified.
Fresh _temp/lean-check/axioms.log SHA256
 deec871534d098ad32de651f9e385e744898cfa791d9aa5e59298f562c240632;
 fresh build.log SHA256 3f91b48c4bdb90273f205fffc477b9fd62fd15d7c267c56064df3dc4a64458fb.
Do not use stale experiments/ic-lean log copies in the archive.
lake env lean N8PaddedResultantProbe.lean exit 1 (6 s). All five #304 row
lemmas and T upper/diag/det and U upper printed permitted axiom lists.
U diag line 632 and H diag line 667 left if True goals. U diag/det and H
diag/det/conditional determinant printed sorryAx; H lower line 649 stuck LT
metavariable, with downstream unknown identifier at 676 and 823. No module
qualification. Repair just two positive diagonal simp branches and explicit
OrderDual codomain on H lower, matching pinned Mathlib Block.lean's
BlockTriangular and det_of_lowerTriangular signatures. No semantic statement,
heartbeat, import, or axiom allowance changes. Reverse the three replacements
recovers the original source byte-for-byte (excluding this checkpoint).
No new Lean run or independent review; local command -v lean lake elan rustc
cargo git gh found only git. No new scientific compute, RNG or paid compute.
AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief
3a3e94b050f1960a7ea721aea729f582f8885dfd re-read; formal/AGENTS and daily Dec2
log 404. Knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b no lead match;
research-kb/docs/lead-atlas.md 404. Workspace main index
 a8b9ddad2e5abc39e3c6ae04df3097d7540188ae stale; #264 draft at
75f5621db8ef0b754d0ad919d8197927bdd5ac25 unchanged, no qualification to add.
GPT-6.2, exact build/effort unknown; no worker or effort controls exposed,
cap unknown, peak one coordinator. Next obtain pinned successful module exit
and all fifteen permitted axiom lists; if failure, repair exact diagnostics.
Only then assemble U*M=H*T and split/reverse the diagonal product. Source
specialization and prime-field target existence and independent review open.
Written lower slope 1/14; sharp 1/4 conjectural. No full theorem promotion.
-/

/-!
## Newton matrix OrderDual namespace repair (2026-12-02)
Lead LFD-HIGHER-SUMMAND-GROWTH only. #45/#163/#171/#315 merged; #315
bounded writer explicitly released. No open same-lead search results before
tracking #318. Main 8c79eee26f179867a144d426448ea677e5205615.
Source blob 8b53b7be51422e3e8ecc5caf5833bfb6e18d5c3a identical at #315
head 3188a7996928756a0c36280ac9b51cc7848807e4, merge
ca70aaf561208b6fee4ef57ae581e0ce09a9d1c5 and #318 pre-edit head.
Exact PR CI 46953110250: Python job 143719984318 passed; Lean job
143719984776 failed at per-module audit; aggregate 143752152831 failed.
Merge push CI 46952756008 Lean job 143725198187 also reports N8 module
exit 1. Artifact 15649537812 downloaded for PR CI; SHA256
8077e0d7f70be86e07d1a97f7a01d044222d6edee65a2ecee301c7ba825f8374
equals advertised digest. Fresh _temp/lean-check/axioms.log SHA256
5fb7a43decc23ae06398e878e30c7600991f8e08f2bc0cf1cd0b802a63e769aa;
build.log SHA256 309fa9dc0ef6d3e1be6035bd5e313a95a70926e66354647c1f16aa4371ae5eee.
Do not use stale repository-path logs. lake env lean
N8PaddedResultantProbe.lean exit 1 in 8 s. Line 650:6 type mismatch,
toDual has metavariable Sort type, expected Fin (d+e) → (Fin (d+e))ᵒᵈ.
Downstream unknown lower theorem and unsolved determinant at 677/676.
Of fifteen pending declarations, twelve print only permitted axioms
(all five row lemmas; T upper/diag/det; U upper/diag/det; H diag).
H lower missing; H det and conditional determinant depend on sorryAx.
This is not successful qualification.
Root cause candidate: unqualified toDual outside the OrderDual namespace.
Pinned Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b:
Matrix/Block.lean blob 78acd25b711fea2454b610b5467d2861991b81eb explicitly
opens OrderDual and det_of_lowerTriangular expects BlockTriangular toDual.
Order/Synonym.lean blob 21096b3cf031b30c68e8f28d5093772ba5b28e40 defines
OrderDual.toDual : α ≃ αᵒᵈ := Equiv.refl _; toDual_lt_toDual is Iff.rfl.
Replace exactly the failed ascription by a typed lambda with fully qualified
OrderDual.toDual. It is definitionally the intended coerced equivalence;
no hypothesis, guard, import, heartbeat or axiom allowance change. Reverse
the single replacement recovers the original source (excluding this comment).
No new Lean execution or independent review; no claim the repair compiles.
Validation: sha256sum archive, unzip -l, Python zipfile/hashlib fresh log
extraction and axiom inspection, pinned Mathlib source, source identity,
reversible single replacement. command -v lean lake elan rustc cargo git gh
found git only. No scientific computation, RNG, timing or paid compute.
Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief
3a3e94b050f1960a7ea721aea729f582f8885dfd read; formal/docs AGENTS and daily
Dec2 log 404; knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b
no match, research-kb/docs/lead-atlas.md 404. Latest Q-weighted checkpoint
e3db29090b725f63787eac0b05d2e71395671559 read. Workspace #264 draft
75f5621db8ef0b754d0ad919d8197927bdd5ac25 released, index unchanged pending
successful qualification. No foreign Conductor gate.
GPT-6.2, exact build/effort unknown; no exposed effort or delegated worker
controls, cap unknown, peak one coordinator. Next retrieve fresh pinned CI,
require module exit 0 and all fifteen permitted axiom lists before
assembling U*M=H*T and splitting the diagonal product. Source specialization,
prime-field target existence and independent review still open.
Written lower slope 1/14, sharp 1/4 conjectural; no full theorem promotion.
-/

#print axioms HigherSummandPaddedProbe.newtonPrefix_append
#print axioms HigherSummandPaddedProbe.shiftedNewtonRowMatrix_upper
#print axioms HigherSummandPaddedProbe.shiftedNewtonRowMatrix_diag
#print axioms HigherSummandPaddedProbe.shiftedNewtonRowMatrix_det
#print axioms HigherSummandPaddedProbe.paddedResultant_of_shifted_newton_factorization
#print axioms HigherSummandPaddedProbe.old_newton_factorization_counterexample
