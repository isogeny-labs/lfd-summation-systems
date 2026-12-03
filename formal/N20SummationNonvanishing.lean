import N17PaddedDegreeReduction
import N18S3Nonvanishing

/-!
# Polynomial nonvanishing of the canonical summation family

Every stage is nonzero over a field of characteristic different from two
when the explicit discriminant is nonzero. The proof retains actual-degree
drops through the exact padding factor, then uses literal nonzero S3 factors
in a split root product. Algebraic-closure descent uses coefficient naturality.

This is nonvanishing as a polynomial, not nonvanishing at every scalar or
root-grid value, and it assumes no geometric nonvanishing theorem.
-/

noncomputable section

open scoped BigOperators
open Polynomial

namespace HigherSummandPaddedProbe

variable {R S : Type*} [CommRing R] [CommRing S]

/-- The existing Newton prefix commutes with every coefficient homomorphism. -/
theorem map_newtonPrefix (f : R →+* S) (alpha : ℕ → R) (n : ℕ) :
    (newtonPrefix alpha n).map f = newtonPrefix (fun i => f (alpha i)) n := by
  induction n with
  | zero => simp only [newtonPrefix, Polynomial.map_one]
  | succ n ih =>
    simp only [newtonPrefix, Polynomial.map_mul, Polynomial.map_sub,
      Polynomial.map_X, Polynomial.map_C, ih]

end HigherSummandPaddedProbe

namespace HigherSummandRecursion

open HigherSummandPaddedProbe

section Ring

variable {R : Type*} [CommRing R]

/-- A tensor root factor is the literal S3 polynomial in the remaining variable. -/
theorem s3Tensor_root_factor (a b x alpha : R) :
    (paddedPolynomial 2 (interchangeQw (s3Tensor a b x))).eval
        (Polynomial.C alpha) = s3Polynomial a b x alpha := by
  have hQ : interchangeQw (s3Tensor a b x) =
      s3Coeffs (Polynomial.C a) (Polynomial.C b) (Polynomial.C x) Polynomial.X :=
    funext (interchangeQw_s3Tensor a b x)
  rw [hQ]
  change (s3Polynomial (Polynomial.C a) (Polynomial.C b)
    (Polynomial.C x) Polynomial.X).eval (Polynomial.C alpha) = _
  rw [s3Polynomial_eval, s3_swap_last, ← s3Polynomial_eval,
    ← map_s3Polynomial Polynomial.C a b x alpha,
    Polynomial.eval_map, Polynomial.eval₂_C_X]

end Ring

section Field

variable {K : Type*} [Field K]

/-- A nonzero split input gives a nonzero S3 successor, retaining all left padding. -/
theorem interchangeLeftInner_s3_ne_zero_of_splits (a b x : K) (d : ℕ)
    (P : K[X]) (hP : P ≠ 0) (hdeg : P.natDegree ≤ d)
    (hsplit : P.Splits (RingHom.id K)) (two_ne : (2 : K) ≠ 0)
    (disc : 4*a^3+27*b^2 ≠ 0) :
    interchangeLeftInner d P.coeff (s3Tensor a b x) ≠ 0 := by
  classical
  obtain ⟨alpha, hfactor⟩ := exists_newtonPrefix_factorization_of_splits
    P P.natDegree rfl hsplit
  let PC : (K[X])[X] := P.map (Polynomial.C : K →+* K[X])
  let G : ℕ → K[X] := interchangeQw (s3Tensor a b x)
  have hPCdeg : PC.natDegree ≤ P.natDegree := Polynomial.natDegree_map_le
  have hcoeff : PC.coeff = fun i => Polynomial.C (P.coeff i) := by
    funext i
    simp only [PC, Polynomial.coeff_map]
  have hfactorC : paddedPolynomial P.natDegree PC.coeff =
      Polynomial.C (Polynomial.C P.leadingCoeff) *
        newtonPrefix (fun i => Polynomial.C (alpha i)) P.natDegree := by
    rw [paddedPolynomial_reconstruct_of_natDegree PC P.natDegree hPCdeg]
    have h := congrArg (fun q : K[X] => q.map (Polynomial.C : K →+* K[X])) hfactor
    simpa only [PC, Polynomial.map_mul, Polynomial.map_C, map_newtonPrefix] using h
  have hroot : paddedResultant P.natDegree 2 PC.coeff G =
      Polynomial.C P.leadingCoeff ^ 2 *
        ∏ i : Fin P.natDegree, s3Polynomial a b x (alpha i.val) := by
    have h := paddedResultant_split_root_product (fun i => Polynomial.C (alpha i))
      PC.coeff G (Polynomial.C P.leadingCoeff) P.natDegree 2 hfactorC
    simpa only [G, s3Tensor_root_factor] using h
  have htop : G 2 ≠ 0 := by
    change interchangeQw (s3Tensor a b x) 2 ≠ 0
    rw [interchangeQw_s3Tensor]
    change (Polynomial.C x - Polynomial.X)^2 ≠ 0
    exact pow_ne_zero 2 (sub_ne_zero.mpr (Polynomial.X_ne_C x).symm)
  have hlead : (Polynomial.C P.leadingCoeff : K[X]) ≠ 0 :=
    Polynomial.C_ne_zero.mpr (Polynomial.leadingCoeff_ne_zero.mpr hP)
  have hprod : (∏ i : Fin P.natDegree, s3Polynomial a b x (alpha i.val)) ≠ 0 :=
    Finset.prod_ne_zero_iff.mpr
      (fun i _ => s3Polynomial_ne_zero a b x (alpha i.val) two_ne disc)
  change paddedResultant d 2 (fun i => Polynomial.C (P.coeff i)) G ≠ 0
  rw [← hcoeff,
    paddedResultant_coeff_padding_two P.natDegree d PC hPCdeg hdeg G, hroot]
  exact mul_ne_zero (pow_ne_zero _ htop) (mul_ne_zero (pow_ne_zero 2 hlead) hprod)

/-- Induct over the actual family after every input polynomial is known to split. -/
theorem summationPolynomial_ne_zero_of_isAlgClosed [IsAlgClosed K]
    (a b : K) (u : ℕ → K) (j : ℕ) (two_ne : (2 : K) ≠ 0)
    (disc : 4*a^3+27*b^2 ≠ 0) : summationPolynomial a b u j ≠ 0 := by
  induction j with
  | zero => exact s3Polynomial_ne_zero a b (u 0) (u 1) two_ne disc
  | succ j ih =>
    exact interchangeLeftInner_s3_ne_zero_of_splits a b (u (j+2)) (2^(j+1))
      (summationPolynomial a b u j) ih (summationPolynomial_degree a b u j)
      (IsAlgClosed.splits _) two_ne disc

/-- Every prefix and stage gives a nonzero final-coordinate polynomial.
The final theorem has no splitting or exact-degree hypothesis. -/
theorem summationPolynomial_ne_zero (a b : K) (u : ℕ → K) (j : ℕ)
    (two_ne : (2 : K) ≠ 0) (disc : 4*a^3+27*b^2 ≠ 0) :
    summationPolynomial a b u j ≠ 0 := by
  let L := AlgebraicClosure K
  let f : K →+* L := algebraMap K L
  have htwo : (2 : L) ≠ 0 := by
    simpa only [_root_.map_ofNat] using (map_ne_zero_iff f f.injective).mpr two_ne
  have hdisc : 4*(f a)^3+27*(f b)^2 ≠ 0 := by
    simpa only [map_add, map_mul, map_pow, _root_.map_ofNat] using
      (map_ne_zero_iff f f.injective).mpr disc
  have h := summationPolynomial_ne_zero_of_isAlgClosed (f a) (f b)
    (fun i => f (u i)) j htwo hdisc
  rw [← map_summationPolynomial f a b u j] at h
  intro hz
  exact h (by rw [hz, Polynomial.map_zero])

end Field

end HigherSummandRecursion

#print axioms HigherSummandPaddedProbe.map_newtonPrefix
#print axioms HigherSummandRecursion.s3Tensor_root_factor
#print axioms HigherSummandRecursion.interchangeLeftInner_s3_ne_zero_of_splits
#print axioms HigherSummandRecursion.summationPolynomial_ne_zero_of_isAlgClosed
#print axioms HigherSummandRecursion.summationPolynomial_ne_zero
