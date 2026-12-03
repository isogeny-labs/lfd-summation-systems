import N10PaddedInterchangeProbe
import Mathlib.FieldTheory.IsAlgClosed.AlgebraicClosure
import Mathlib.RingTheory.Localization.FractionRing

/-!
# Universal descent for canonical padded interchange

The final identity is over an arbitrary commutative ring, with the original
prescribed matrix dimensions. Splitting and nonzero top coefficients are used
only over the universal coefficient domain and its algebraic closure.
-/

noncomputable section

open scoped BigOperators
open Polynomial

namespace HigherSummandPaddedProbe

section Naturality

variable {R S : Type*} [CommRing R] [CommRing S]

/-- Finite padded coefficient polynomials commute with every coefficient map. -/
theorem map_paddedPolynomial (f : R →+* S) (n : ℕ) (F : ℕ → R) :
    (paddedPolynomial n F).map f = paddedPolynomial n (fun k => f (F k)) := by
  simp only [paddedPolynomial, Polynomial.map_sum, Polynomial.map_mul,
    Polynomial.map_C, Polynomial.map_pow, Polynomial.map_X]

theorem map_interchangeQw (f : R →+* S) (Q : ℕ → ℕ → R) (i : ℕ) :
    (interchangeQw Q i).map f = interchangeQw (fun i j => f (Q i j)) i :=
  map_paddedPolynomial f 2 (Q i)

theorem map_interchangeQz (f : R →+* S) (Q : ℕ → ℕ → R) (j : ℕ) :
    (interchangeQz Q j).map f = interchangeQz (fun i j => f (Q i j)) j :=
  map_paddedPolynomial f 2 (fun i => Q i j)

theorem map_interchangeLeftInner (f : R →+* S) (d : ℕ)
    (F : ℕ → R) (Q : ℕ → ℕ → R) :
    (interchangeLeftInner d F Q).map f =
      interchangeLeftInner d (fun i => f (F i)) (fun i j => f (Q i j)) := by
  change (Polynomial.mapRingHom f)
      (paddedResultant d 2 (fun i => Polynomial.C (F i)) (interchangeQw Q)) = _
  rw [map_paddedResultant]
  simp only [Polynomial.coe_mapRingHom, Polynomial.map_C, map_interchangeQw,
    interchangeLeftInner]

theorem map_interchangeRightInner (f : R →+* S)
    (L : ℕ → R) (Q : ℕ → ℕ → R) :
    (interchangeRightInner L Q).map f =
      interchangeRightInner (fun j => f (L j)) (fun i j => f (Q i j)) := by
  change (Polynomial.mapRingHom f)
      (paddedResultant 2 2 (fun j => Polynomial.C (L j)) (interchangeQz Q)) = _
  rw [map_paddedResultant]
  simp only [Polynomial.coe_mapRingHom, Polynomial.map_C, map_interchangeQz,
    interchangeRightInner]

/-- Naturality in the canonical orientation: Qz is the first input. -/
theorem map_interchangeCanonicalInner (f : R →+* S)
    (L : ℕ → R) (Q : ℕ → ℕ → R) :
    (paddedResultant 2 2 (interchangeQz Q) (fun j => Polynomial.C (L j))).map f =
      paddedResultant 2 2 (interchangeQz (fun i j => f (Q i j)))
        (fun j => Polynomial.C (f (L j))) := by
  change (Polynomial.mapRingHom f)
      (paddedResultant 2 2 (interchangeQz Q) (fun j => Polynomial.C (L j))) = _
  rw [map_paddedResultant]
  simp only [Polynomial.coe_mapRingHom, Polynomial.map_C, map_interchangeQz]

theorem map_interchangeLeft (f : R →+* S) (d : ℕ)
    (F L : ℕ → R) (Q : ℕ → ℕ → R) :
    f (paddedResultant (2*d) 2 (interchangeLeftInner d F Q).coeff L) =
      paddedResultant (2*d) 2
        (interchangeLeftInner d (fun i => f (F i)) (fun i j => f (Q i j))).coeff
        (fun j => f (L j)) := by
  rw [map_paddedResultant, ← map_interchangeLeftInner f d F Q]
  simp only [Polynomial.coeff_map_eq_comp, Function.comp_def]

theorem map_interchangeCanonicalRight (f : R →+* S) (d : ℕ)
    (F L : ℕ → R) (Q : ℕ → ℕ → R) :
    f (paddedResultant d 4 F
      (paddedResultant 2 2 (interchangeQz Q) (fun j => Polynomial.C (L j))).coeff) =
      paddedResultant d 4 (fun i => f (F i))
        (paddedResultant 2 2 (interchangeQz (fun i j => f (Q i j)))
          (fun j => Polynomial.C (f (L j)))).coeff := by
  rw [map_paddedResultant, ← map_interchangeCanonicalInner f L Q]
  simp only [Polynomial.coeff_map_eq_comp, Function.comp_def]

end Naturality

section RootIndexing

variable {R : Type*} [CommRing R]

/-- The existing Newton prefix is the finite product with its given indices. -/
theorem newtonPrefix_eq_prod (alpha : ℕ → R) (d : ℕ) :
    newtonPrefix alpha d =
      ∏ i : Fin d, (Polynomial.X - Polynomial.C (alpha i.val)) := by
  rw [Fin.prod_univ_eq_prod_range (fun i => Polynomial.X - Polynomial.C (alpha i)) d]
  induction d with
  | zero => simp [newtonPrefix]
  | succ d ih =>
    simp only [newtonPrefix, Finset.prod_range_succ, ih]
    exact mul_comm _ _

/-- A nonzero prescribed top coefficient gives the prescribed degree. -/
theorem paddedPolynomial_natDegree_of_top_ne_zero (n : ℕ) (F : ℕ → R)
    (hF : F n ≠ 0) : (paddedPolynomial n F).natDegree = n := by
  apply le_antisymm (paddedPolynomial_natDegree_bound n F)
  apply Polynomial.le_natDegree_of_ne_zero
  simpa only [coeff_paddedPolynomial, le_refl, ite_true] using hF

end RootIndexing

section SplitAdapter

variable {K : Type*} [Field K]

/-- Reindex Mathlib's root-multiset factorization into the existing Newton API. -/
theorem exists_newtonPrefix_factorization_of_splits (p : K[X]) (d : ℕ)
    (hd : p.natDegree = d) (hs : p.Splits (RingHom.id K)) :
    ∃ alpha : ℕ → K,
      p = Polynomial.C p.leadingCoeff * newtonPrefix alpha d := by
  classical
  have hcard : p.roots.toEnumFinset.card = d := by
    rw [Multiset.card_toEnumFinset, Polynomial.splits_iff_card_roots.mp hs, hd]
  let e : Fin d ≃ p.roots.toEnumFinset := (Finset.equivFinOfCardEq hcard).symm
  let alpha : ℕ → K := fun i => if h : i < d then (e ⟨i, h⟩).val.1 else 0
  have halpha (i : Fin d) : alpha i.val = (e i).val.1 := by
    simp only [alpha, dif_pos i.isLt]
  refine ⟨alpha, ?_⟩
  rw [newtonPrefix_eq_prod]
  refine (Polynomial.eq_prod_roots_of_splits_id hs).trans ?_
  congr 1
  calc
    (p.roots.map (fun a => Polynomial.X - Polynomial.C a)).prod =
        ∏ i : p.roots.toEnumFinset, (Polynomial.X - Polynomial.C i.val.1) := by
      rw [Finset.prod_coe_sort (f := fun x : K × ℕ => Polynomial.X - Polynomial.C x.1),
        Finset.prod_eq_multiset_prod,
        ← Function.comp_def (fun a : K => Polynomial.X - Polynomial.C a) Prod.fst,
        ← Multiset.map_map, Multiset.map_toEnumFinset_fst]
    _ = ∏ i : Fin d, (Polynomial.X - Polynomial.C (alpha i.val)) := by
      rw [← e.prod_comp]
      simp only [halpha]

end SplitAdapter

section DomainDescent

variable {R : Type*} [CommRing R] [IsDomain R]

/-- Reflect split interchange through the fraction field and its algebraic closure.
The top-coefficient assumptions belong only to this intermediate domain lemma. -/
theorem interchange_canonical_of_top_ne_zero (d : ℕ) (F L : ℕ → R)
    (Q : ℕ → ℕ → R) (hF : F d ≠ 0) (hL : L 2 ≠ 0) :
    paddedResultant (2*d) 2 (interchangeLeftInner d F Q).coeff L =
      paddedResultant d 4 F
        (paddedResultant 2 2 (interchangeQz Q)
          (fun j => Polynomial.C (L j))).coeff := by
  let K := AlgebraicClosure (FractionRing R)
  let f : R →+* K :=
    (algebraMap (FractionRing R) K).comp (algebraMap R (FractionRing R))
  have hf : Function.Injective f :=
    (algebraMap (FractionRing R) K).injective.comp
      (IsFractionRing.injective R (FractionRing R))
  have hFd : (paddedPolynomial d (fun i => f (F i))).natDegree = d :=
    paddedPolynomial_natDegree_of_top_ne_zero d _ ((map_ne_zero_iff f hf).mpr hF)
  have hL2 : (paddedPolynomial 2 (fun j => f (L j))).natDegree = 2 :=
    paddedPolynomial_natDegree_of_top_ne_zero 2 _ ((map_ne_zero_iff f hf).mpr hL)
  obtain ⟨alpha, ha⟩ := exists_newtonPrefix_factorization_of_splits
    (paddedPolynomial d (fun i => f (F i))) d hFd (IsAlgClosed.splits _)
  obtain ⟨beta, hb⟩ := exists_newtonPrefix_factorization_of_splits
    (paddedPolynomial 2 (fun j => f (L j))) 2 hL2 (IsAlgClosed.splits _)
  apply hf
  rw [map_interchangeLeft, map_interchangeCanonicalRight]
  exact interchange_canonical_split d (fun i => f (F i)) (fun j => f (L j))
    (fun i j => f (Q i j)) _ _ alpha beta ha hb

end DomainDescent

section UniversalDescent

variable {R : Type*} [CommRing R]

/-- Canonical interchange for prescribed padded degrees over every commutative ring.
The universal integer coefficient ring carries all generic nonzero assumptions;
specialization leaves no degree, splitting, characteristic, or domain hypothesis. -/
theorem interchange_canonical (d : ℕ) (F L : ℕ → R) (Q : ℕ → ℕ → R) :
    paddedResultant (2*d) 2 (interchangeLeftInner d F Q).coeff L =
      paddedResultant d 4 F
        (paddedResultant 2 2 (interchangeQz Q)
          (fun j => Polynomial.C (L j))).coeff := by
  let U := MvPolynomial (ℕ ⊕ (ℕ ⊕ (ℕ × ℕ))) ℤ
  let Fu : ℕ → U := fun i => MvPolynomial.X (Sum.inl i)
  let Lu : ℕ → U := fun j => MvPolynomial.X (Sum.inr (Sum.inl j))
  let Qu : ℕ → ℕ → U := fun i j => MvPolynomial.X (Sum.inr (Sum.inr (i, j)))
  have hu := interchange_canonical_of_top_ne_zero d Fu Lu Qu
    (MvPolynomial.X_ne_zero _) (MvPolynomial.X_ne_zero _)
  let f : U →+* R := MvPolynomial.eval₂Hom (Int.castRingHom R)
    (Sum.elim F (Sum.elim L (fun ij => Q ij.1 ij.2)))
  have hFu (i : ℕ) : f (Fu i) = F i :=
    MvPolynomial.eval₂Hom_X' _ _ (Sum.inl i)
  have hLu (j : ℕ) : f (Lu j) = L j :=
    MvPolynomial.eval₂Hom_X' _ _ (Sum.inr (Sum.inl j))
  have hQu (i j : ℕ) : f (Qu i j) = Q i j :=
    MvPolynomial.eval₂Hom_X' _ _ (Sum.inr (Sum.inr (i, j)))
  have h := congrArg f hu
  rw [map_interchangeLeft, map_interchangeCanonicalRight] at h
  simpa only [hFu, hLu, hQu] using h

end UniversalDescent

end HigherSummandPaddedProbe

#print axioms HigherSummandPaddedProbe.map_paddedPolynomial
#print axioms HigherSummandPaddedProbe.map_interchangeQw
#print axioms HigherSummandPaddedProbe.map_interchangeQz
#print axioms HigherSummandPaddedProbe.map_interchangeLeftInner
#print axioms HigherSummandPaddedProbe.map_interchangeRightInner
#print axioms HigherSummandPaddedProbe.map_interchangeCanonicalInner
#print axioms HigherSummandPaddedProbe.map_interchangeLeft
#print axioms HigherSummandPaddedProbe.map_interchangeCanonicalRight
#print axioms HigherSummandPaddedProbe.newtonPrefix_eq_prod
#print axioms HigherSummandPaddedProbe.paddedPolynomial_natDegree_of_top_ne_zero
#print axioms HigherSummandPaddedProbe.exists_newtonPrefix_factorization_of_splits
#print axioms HigherSummandPaddedProbe.interchange_canonical_of_top_ne_zero
#print axioms HigherSummandPaddedProbe.interchange_canonical
