import ICFallDegrees.GrowthEllipticNormFiber
import Mathlib.FieldTheory.IsAlgClosed.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-!
# Actual curve points, finite fibers, and the coordinate product formula

The place family is indexed by the existing standard curve Point type.
Its finite fibers come from the roots of the actual ordinate quadratic.
Exact local norm-fiber identities and polynomial root multiplicities give
the coordinate product formula, with the existing infinity valuation.
-/

noncomputable section

namespace ICFallDegrees.GrowthEllipticPlaces

open Polynomial WeierstrassCurve.Affine
open GrowthSecant GrowthNonTorsionInfinity GrowthNonTorsionInfinitySecant
open GrowthNonTorsionTargetSecant GrowthEllipticConjugationValuation
open GrowthEllipticNormFiber
open scoped BigOperators Multiplicative

variable {K : Type*} [Field K]

local instance : DecidableEq K := Classical.decEq K
local instance (a b : K) : DecidableEq (shortCurve a b).Point := Classical.decEq _

/-- The existing infinity and finite point valuations on one actual Point carrier. -/
def pointValuation (a b : K) (h2 : (2 : K) ≠ 0) :
    (shortCurve a b).Point → Valuation (shortCurve a b).FunctionField ℤₘ₀
  | .zero => infinityValuation (shortCurve a b)
  | @Point.some _ _ _ t Y hns => finitePointValuation a b t Y hns h2

theorem pointValuation_zero (a b : K) (h2 : (2 : K) ≠ 0) :
    pointValuation a b h2 0 = infinityValuation (shortCurve a b) := rfl

theorem pointValuation_some (a b t Y : K) (h2 : (2 : K) ≠ 0)
    (hns : (shortCurve a b).Nonsingular t Y) :
    pointValuation a b h2 (Point.some hns) = finitePointValuation a b t Y hns h2 := rfl

theorem short_equation_iff_square (a b t Y : K) :
    (shortCurve a b).Equation t Y ↔ Y^2 = cubic a b t := by
  simp only [equation_iff, shortCurve, cubic, zero_mul, add_zero]

/-- A root ordinate gives an actual nonsingular point using the existing discriminant law. -/
theorem nonsingularOfSquare (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (t Y : K) (hR : Y^2 = cubic a b t) : (shortCurve a b).Nonsingular t Y :=
  ((shortCurve a b).equation_iff_nonsingular_of_Δ_ne_zero hΔ).mp
    (target_equation a b t Y hR)

def pointOfSquare (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (t Y : K) (hR : Y^2 = cubic a b t) : (shortCurve a b).Point :=
  Point.some (nonsingularOfSquare a b hΔ t Y hR)

theorem pointOfSquare_ne_zero (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (t Y : K) (hR : Y^2 = cubic a b t) : pointOfSquare a b hΔ t Y hR ≠ 0 :=
  Point.some_ne_zero _

private theorem some_eq_some_iff (W : WeierstrassCurve.Affine K)
    {x y t Y : K} (h : W.Nonsingular x y) (h' : W.Nonsingular t Y) :
    Point.some h = Point.some h' ↔ x = t ∧ y = Y := by
  constructor
  · intro he
    cases he
    exact ⟨rfl, rfl⟩
  · rintro ⟨rfl, rfl⟩
    rfl

/-- Distinct ordinate roots of the literal degree-two polynomial. -/
def ordinateRoots (a b t : K) : Finset K :=
  ((X^2 - C (cubic a b t) : K[X]).roots).toFinset

theorem mem_ordinateRoots (a b t Y : K) :
    Y ∈ ordinateRoots a b t ↔ Y^2 = cubic a b t := by
  simp only [ordinateRoots, Multiset.mem_toFinset,
    Polynomial.mem_roots (Polynomial.X_pow_sub_C_ne_zero (by decide : 0 < 2) _),
    Polynomial.IsRoot.def, Polynomial.eval_sub, Polynomial.eval_pow,
    Polynomial.eval_X, Polynomial.eval_C, sub_eq_zero]

/-- The actual finite fiber is roots, attachment, and the existing Point.some constructor. -/
def fiber (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0) (t : K) :
    Finset (shortCurve a b).Point :=
  (ordinateRoots a b t).attach.image fun Y =>
    pointOfSquare a b hΔ t Y.val ((mem_ordinateRoots a b t Y.val).mp Y.property)

theorem zero_not_mem_fiber (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0) (t : K) :
    (0 : (shortCurve a b).Point) ∉ fiber a b hΔ t := by
  intro hz
  obtain ⟨Y, -, hY⟩ := Finset.mem_image.mp hz
  exact pointOfSquare_ne_zero a b hΔ t Y.val _ hY

/-- Fiber membership remembers the actual abscissa and every possible ordinate. -/
theorem mem_fiber_some (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0) (t x y : K)
    (hns : (shortCurve a b).Nonsingular x y) :
    Point.some hns ∈ fiber a b hΔ t ↔ x = t := by
  constructor
  · intro hp
    obtain ⟨Y, -, hY⟩ := Finset.mem_image.mp hp
    exact ((some_eq_some_iff (shortCurve a b) _ _).mp hY).1.symm
  · intro hx
    subst x
    have hy : y ∈ ordinateRoots a b t :=
      (mem_ordinateRoots a b t y).mpr ((short_equation_iff_square a b t y).mp hns.1)
    exact Finset.mem_image.mpr ⟨⟨y, hy⟩, Finset.mem_attach _ _, rfl⟩

theorem exists_mem_fiber (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (P : (shortCurve a b).Point) (hP : P ≠ 0) : ∃ t, P ∈ fiber a b hΔ t := by
  cases P with
  | zero => exact False.elim (hP rfl)
  | @some x y hns => exact ⟨x, (mem_fiber_some a b hΔ x x y hns).mpr rfl⟩

theorem fiber_disjoint (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (s t : K) (hst : s ≠ t) : Disjoint (fiber a b hΔ s) (fiber a b hΔ t) := by
  apply Finset.disjoint_left.mpr
  intro P hPs hPt
  cases P with
  | zero => exact zero_not_mem_fiber a b hΔ s hPs
  | @some x y hns =>
      exact hst (((mem_fiber_some a b hΔ s x y hns).mp hPs).symm.trans
        ((mem_fiber_some a b hΔ t x y hns).mp hPt))

/-- A branch fiber contains its point exactly once. -/
theorem fiber_eq_singleton (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (t : K) (hroot : cubic a b t = 0) :
    fiber a b hΔ t = {pointOfSquare a b hΔ t 0 (by simpa using hroot.symm)} := by
  ext P
  cases P with
  | zero =>
      simp only [Finset.mem_singleton]
      exact iff_of_false (zero_not_mem_fiber a b hΔ t)
        (pointOfSquare_ne_zero a b hΔ t 0 _).symm
  | @some x y hns =>
      rw [mem_fiber_some, Finset.mem_singleton]
      constructor
      · intro hx
        subst x
        have hy2 : y^2 = 0 := ((short_equation_iff_square a b t y).mp hns.1).trans hroot
        have hy : y = 0 := pow_eq_zero hy2
        subst y
        rfl
      · intro hp
        exact ((some_eq_some_iff (shortCurve a b) _ _).mp hp).1

/-- For any chosen square root, the fiber is its pair with its negative. -/
theorem fiber_eq_pair (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (t Y : K) (hR : Y^2 = cubic a b t) :
    fiber a b hΔ t =
      {pointOfSquare a b hΔ t Y hR,
        pointOfSquare a b hΔ t (-Y) (by simpa only [neg_sq] using hR)} := by
  ext P
  cases P with
  | zero =>
      simp only [Finset.mem_insert, Finset.mem_singleton]
      apply iff_of_false (zero_not_mem_fiber a b hΔ t)
      rintro (hp | hp)
      · exact (pointOfSquare_ne_zero a b hΔ t Y hR).symm hp
      · exact (pointOfSquare_ne_zero a b hΔ t (-Y) _).symm hp
  | @some x y hns =>
      rw [mem_fiber_some]
      simp only [Finset.mem_insert, Finset.mem_singleton]
      constructor
      · intro hx
        subst x
        have hs : y^2 = Y^2 := ((short_equation_iff_square a b t y).mp hns.1).trans hR.symm
        rcases sq_eq_sq_iff_eq_or_eq_neg.mp hs with hy | hy
        · left
          subst y
          rfl
        · right
          subst y
          rfl
      · rintro (hp | hp)
        · exact ((some_eq_some_iff (shortCurve a b) _ _).mp hp).1
        · exact ((some_eq_some_iff (shortCurve a b) _ _).mp hp).1

theorem point_pair_ne (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (t Y : K) (hR : Y^2 = cubic a b t) (hY : Y ≠ 0) :
    pointOfSquare a b hΔ t Y hR ≠
      pointOfSquare a b hΔ t (-Y) (by simpa only [neg_sq] using hR) := by
  intro hp
  have hy : Y = -Y := ((some_eq_some_iff (shortCurve a b) _ _).mp hp).2
  have hz : Y + Y = 0 := calc
    Y + Y = (-Y) + Y := congrArg (fun z : K => z + Y) hy
    _ = 0 := neg_add_cancel Y
  exact (mul_ne_zero h2 hY) (by simpa only [two_mul] using hz)

/-- The finite support enclosure uses the actual norm's distinct roots as abscissas. -/
def finiteCoordinateSupport (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (u : (shortCurve a b).CoordinateRing) : Finset (shortCurve a b).Point :=
  (Algebra.norm K[X] u).roots.toFinset.biUnion (fiber a b hΔ)

def coordinateSupport (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (u : (shortCurve a b).CoordinateRing) : Finset (shortCurve a b).Point :=
  insert 0 (finiteCoordinateSupport a b hΔ u)

theorem zero_not_mem_finiteCoordinateSupport (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (u : (shortCurve a b).CoordinateRing) :
    (0 : (shortCurve a b).Point) ∉ finiteCoordinateSupport a b hΔ u := by
  intro hz
  obtain ⟨t, -, ht⟩ := Finset.mem_biUnion.mp hz
  exact zero_not_mem_fiber a b hΔ t ht

theorem mem_finiteCoordinateSupport_some (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (u : (shortCurve a b).CoordinateRing) (t Y : K)
    (hns : (shortCurve a b).Nonsingular t Y) :
    Point.some hns ∈ finiteCoordinateSupport a b hΔ u ↔
      t ∈ (Algebra.norm K[X] u).roots.toFinset := by
  simp only [finiteCoordinateSupport, Finset.mem_biUnion, mem_fiber_some]
  constructor
  · rintro ⟨s, hs, hts⟩
    simpa only [hts] using hs
  · intro ht
    exact ⟨t, ht, rfl⟩

/-- Every actual valuation outside the finite norm-root enclosure has value one. -/
theorem pointValuation_coordinate_eq_one_of_not_mem (a b : K)
    (hΔ : (shortCurve a b).Δ ≠ 0) (h2 : (2 : K) ≠ 0)
    (u : (shortCurve a b).CoordinateRing) (hu : u ≠ 0)
    (P : (shortCurve a b).Point) (hP : P ∉ coordinateSupport a b hΔ u) :
    pointValuation a b h2 P
      (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u) = 1 := by
  cases P with
  | zero => exact False.elim (hP (Finset.mem_insert_self _ _))
  | @some t Y hns =>
      have hnot : t ∉ (Algebra.norm K[X] u).roots.toFinset := by
        intro ht
        apply hP
        exact Finset.mem_insert_of_mem
          ((mem_finiteCoordinateSupport_some a b hΔ u t Y hns).mpr ht)
      have hn : Algebra.norm K[X] u ≠ 0 :=
        (Algebra.norm_ne_zero_iff_of_basis (CoordinateRing.basis (shortCurve a b))).2 hu
      have heval : (Algebra.norm K[X] u).eval t ≠ 0 := by
        intro hz
        exact hnot (Multiset.mem_toFinset.mpr ((Polynomial.mem_roots hn).mpr hz))
      exact finitePointValuation_norm_eval_ne_zero a b t Y hns h2 u heval

theorem coordinate_nonunit_mem_support (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (u : (shortCurve a b).CoordinateRing) (hu : u ≠ 0)
    (P : (shortCurve a b).Point)
    (hP : pointValuation a b h2 P
      (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u) ≠ 1) :
    P ∈ coordinateSupport a b hΔ u := by
  by_contra hn
  exact hP (pointValuation_coordinate_eq_one_of_not_mem a b hΔ h2 u hu P hn)

section AlgebraicallyClosed

variable [IsAlgClosed K]

theorem fiber_nonempty (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0) (t : K) :
    (fiber a b hΔ t).Nonempty := by
  obtain ⟨Y, hY⟩ := IsAlgClosed.exists_pow_nat_eq (cubic a b t) (by decide : 0 < 2)
  exact ⟨pointOfSquare a b hΔ t Y hY,
    (mem_fiber_some a b hΔ t t Y (nonsingularOfSquare a b hΔ t Y hY)).mpr rfl⟩

/-- The actual product over one fiber counts the branch point once. -/
theorem fiber_product (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (t : K) (u : (shortCurve a b).CoordinateRing) (hu : u ≠ 0) :
    (∏ P ∈ fiber a b hΔ t, pointValuation a b h2 P
      (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u)) =
      ↑(Multiplicative.ofAdd (-((Algebra.norm K[X] u).rootMultiplicity t : ℤ))) := by
  by_cases ht : cubic a b t = 0
  · rw [fiber_eq_singleton a b hΔ t ht, Finset.prod_singleton]
    exact norm_fiber_branch a b t
      (nonsingularOfSquare a b hΔ t 0 (by simpa using ht.symm)) h2 u hu
  · obtain ⟨Y, hY⟩ := IsAlgClosed.exists_pow_nat_eq (cubic a b t) (by decide : 0 < 2)
    have hY0 : Y ≠ 0 := by
      intro hz
      apply ht
      simpa only [hz, zero_pow (by decide : 2 ≠ 0)] using hY.symm
    rw [fiber_eq_pair a b hΔ t Y hY,
      Finset.prod_pair (point_pair_ne a b hΔ h2 t Y hY hY0)]
    exact norm_fiber_nonbranch a b t Y (nonsingularOfSquare a b hΔ t Y hY) h2 hY0 u hu

/-- Taking distinct roots does not discard their actual multiplicities. -/
theorem sum_rootMultiplicity_eq_natDegree (P : K[X]) :
    (∑ t ∈ P.roots.toFinset, P.rootMultiplicity t) = P.natDegree := by
  have hd : P.natDegree = P.roots.card := by
    simpa only [Polynomial.map_id] using
      (Polynomial.natDegree_eq_card_roots (IsAlgClosed.splits P))
  calc
    _ = ∑ t ∈ P.roots.toFinset, P.roots.count t := by simp only [Polynomial.count_roots]
    _ = P.roots.card := Multiset.toFinset_sum_count_eq P.roots
    _ = P.natDegree := hd.symm

private theorem exp_neg_nat_pow (m : ℕ) :
    (↑(Multiplicative.ofAdd (-1 : ℤ)) : ℤₘ₀)^m =
      ↑(Multiplicative.ofAdd (-(m : ℤ))) := by
  rw [← WithZero.coe_pow, ← ofAdd_nsmul]
  congr 1
  simp only [nsmul_eq_mul, mul_neg, mul_one]

private theorem prod_exp_neg_rootMultiplicity (P : K[X]) :
    (∏ t ∈ P.roots.toFinset,
      (↑(Multiplicative.ofAdd (-(P.rootMultiplicity t : ℤ))) : ℤₘ₀)) =
      ↑(Multiplicative.ofAdd (-(P.natDegree : ℤ))) := by
  calc
    _ = ∏ t ∈ P.roots.toFinset,
        (↑(Multiplicative.ofAdd (-1 : ℤ)) : ℤₘ₀)^(P.rootMultiplicity t) := by
      apply Finset.prod_congr rfl
      intro t ht
      exact (exp_neg_nat_pow _).symm
    _ = (↑(Multiplicative.ofAdd (-1 : ℤ)) : ℤₘ₀)^P.natDegree := by
      rw [Finset.prod_pow_eq_pow_sum, sum_rootMultiplicity_eq_natDegree]
    _ = _ := exp_neg_nat_pow _

/-- Exact product of the finite point values over the norm-root fibers. -/
theorem finiteCoordinateSupport_product (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (u : (shortCurve a b).CoordinateRing) (hu : u ≠ 0) :
    (∏ P ∈ finiteCoordinateSupport a b hΔ u, pointValuation a b h2 P
      (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u)) =
      ↑(Multiplicative.ofAdd (-((Algebra.norm K[X] u).natDegree : ℤ))) := by
  have hdisj : Set.PairwiseDisjoint (↑(Algebra.norm K[X] u).roots.toFinset)
      (fiber a b hΔ) := by
    intro s hs t ht hst
    exact fiber_disjoint a b hΔ s t hst
  calc
    _ = ∏ t ∈ (Algebra.norm K[X] u).roots.toFinset,
        ∏ P ∈ fiber a b hΔ t, pointValuation a b h2 P
          (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u) :=
      Finset.prod_biUnion hdisj
    _ = ∏ t ∈ (Algebra.norm K[X] u).roots.toFinset,
        (↑(Multiplicative.ofAdd (-((Algebra.norm K[X] u).rootMultiplicity t : ℤ))) : ℤₘ₀) := by
      apply Finset.prod_congr rfl
      intro t ht
      exact fiber_product a b hΔ h2 t u hu
    _ = _ := prod_exp_neg_rootMultiplicity _

/-- The actual coordinate product formula, including the existing infinity place. -/
theorem coordinate_product_formula (a b : K) (hΔ : (shortCurve a b).Δ ≠ 0)
    (h2 : (2 : K) ≠ 0) (u : (shortCurve a b).CoordinateRing) (hu : u ≠ 0) :
    (∏ P ∈ coordinateSupport a b hΔ u, pointValuation a b h2 P
      (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u)) = 1 := by
  rw [coordinateSupport,
    Finset.prod_insert (zero_not_mem_finiteCoordinateSupport a b hΔ u),
    pointValuation_zero, infinityValuation_map, coordinateValue, if_neg hu,
    finiteCoordinateSupport_product a b hΔ h2 u hu]
  simp only [← WithZero.coe_mul, ← ofAdd_add, add_neg_cancel,
    ofAdd_zero, WithZero.coe_one]

end AlgebraicallyClosed

end ICFallDegrees.GrowthEllipticPlaces

#print axioms ICFallDegrees.GrowthEllipticPlaces.pointValuation_zero
#print axioms ICFallDegrees.GrowthEllipticPlaces.pointValuation_some
#print axioms ICFallDegrees.GrowthEllipticPlaces.nonsingularOfSquare
#print axioms ICFallDegrees.GrowthEllipticPlaces.pointOfSquare_ne_zero
#print axioms ICFallDegrees.GrowthEllipticPlaces.mem_ordinateRoots
#print axioms ICFallDegrees.GrowthEllipticPlaces.zero_not_mem_fiber
#print axioms ICFallDegrees.GrowthEllipticPlaces.mem_fiber_some
#print axioms ICFallDegrees.GrowthEllipticPlaces.exists_mem_fiber
#print axioms ICFallDegrees.GrowthEllipticPlaces.fiber_disjoint
#print axioms ICFallDegrees.GrowthEllipticPlaces.fiber_eq_singleton
#print axioms ICFallDegrees.GrowthEllipticPlaces.fiber_eq_pair
#print axioms ICFallDegrees.GrowthEllipticPlaces.point_pair_ne
#print axioms ICFallDegrees.GrowthEllipticPlaces.zero_not_mem_finiteCoordinateSupport
#print axioms ICFallDegrees.GrowthEllipticPlaces.mem_finiteCoordinateSupport_some
#print axioms ICFallDegrees.GrowthEllipticPlaces.pointValuation_coordinate_eq_one_of_not_mem
#print axioms ICFallDegrees.GrowthEllipticPlaces.coordinate_nonunit_mem_support
#print axioms ICFallDegrees.GrowthEllipticPlaces.fiber_nonempty
#print axioms ICFallDegrees.GrowthEllipticPlaces.fiber_product
#print axioms ICFallDegrees.GrowthEllipticPlaces.sum_rootMultiplicity_eq_natDegree
#print axioms ICFallDegrees.GrowthEllipticPlaces.finiteCoordinateSupport_product
#print axioms ICFallDegrees.GrowthEllipticPlaces.coordinate_product_formula
