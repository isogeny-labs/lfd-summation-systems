import ICFallDegrees.GrowthEllipticDerivationInfinity
import ICFallDegrees.GrowthEllipticWronskian

/-!
# Base change of the actual elliptic function field and its derivation

The existing coordinate-ring map extends to the standard fraction fields.
It commutes with the actual unscaled tangent derivation, so already proved
nonzero Wronskians remain nonzero after extending the coefficient field.
No independence assertion over a larger Frobenius subfield is made.
-/

noncomputable section

namespace ICFallDegrees.GrowthEllipticBaseChange

open Polynomial WeierstrassCurve.Affine
open GrowthNonTorsionInfinity GrowthNonTorsionInfinitySecant
open GrowthEllipticDerivation GrowthEllipticDerivationInfinity
open HigherSummandFunctionField GrowthEllipticFrobenius

variable {K L : Type*} [Field K] [Field L]

private theorem map_secantX (f : K →+* L) (a b x t y Y : K) :
    f (GrowthSecant.secantX a b x t y Y) =
      GrowthSecant.secantX (f a) (f b) (f x) (f t) (f y) (f Y) := by
  simp only [GrowthSecant.secantX, GrowthSecant.secantNumerator,
    GrowthSecant.companion, map_div₀, map_add, map_sub, map_mul, map_pow,
    _root_.map_ofNat]

private theorem derivation_map_div {R S : Type*} [CommRing R] [CommRing S]
    [Algebra R K] [Algebra S L] (D : Derivation R K K) (E : Derivation S L L)
    (f : K →+* L) (x y : K) (hx : E (f x) = f (D x)) (hy : E (f y) = f (D y)) :
    E (f (x / y)) = f (D (x / y)) := by
  simp only [map_div₀, Derivation.leibniz_div, smul_eq_mul, map_mul, map_sub,
    map_pow, map_inv₀, hx, hy]

private def coordinateMapOfEq (f : K →+* L) (W : WeierstrassCurve.Affine K)
    (W' : WeierstrassCurve.Affine L) (h : (W.map f).toAffine = W') :
    W.CoordinateRing →+* W'.CoordinateRing :=
  h ▸ CoordinateRing.map W f

private theorem coordinateMapOfEq_mk (f : K →+* L) (W : WeierstrassCurve.Affine K)
    (W' : WeierstrassCurve.Affine L) (h : (W.map f).toAffine = W') (P : K[X][X]) :
    coordinateMapOfEq f W W' h (CoordinateRing.mk W P) =
      CoordinateRing.mk W' (P.map (Polynomial.mapRingHom f)) := by
  cases h
  exact CoordinateRing.map_mk W f P

private theorem coordinateMapOfEq_smul (f : K →+* L) (W : WeierstrassCurve.Affine K)
    (W' : WeierstrassCurve.Affine L) (h : (W.map f).toAffine = W')
    (P : K[X]) (u : W.CoordinateRing) :
    coordinateMapOfEq f W W' h (P • u) =
      P.map f • coordinateMapOfEq f W W' h u := by
  cases h
  exact CoordinateRing.map_smul f P u

private theorem coordinateMapOfEq_injective (f : K →+* L)
    (W : WeierstrassCurve.Affine K) (W' : WeierstrassCurve.Affine L)
    (h : (W.map f).toAffine = W') :
    Function.Injective (coordinateMapOfEq f W W' h) := by
  cases h
  exact CoordinateRing.map_injective W f.injective

theorem shortCurve_map (f : K →+* L) (a b : K) :
    ((shortCurve a b).map f).toAffine = shortCurve (f a) (f b) := by
  simp only [shortCurve, WeierstrassCurve.map, map_zero]

/-- The existing quotient map, with its mapped short-curve parameters normalized. -/
def coordinateMap (f : K →+* L) (a b : K) :
    (shortCurve a b).CoordinateRing →+* (shortCurve (f a) (f b)).CoordinateRing :=
  coordinateMapOfEq f _ _ (shortCurve_map f a b)

theorem coordinateMap_mk (f : K →+* L) (a b : K) (P : K[X][X]) :
    coordinateMap f a b (CoordinateRing.mk (shortCurve a b) P) =
      CoordinateRing.mk (shortCurve (f a) (f b)) (P.map (Polynomial.mapRingHom f)) :=
  coordinateMapOfEq_mk f _ _ _ P

theorem coordinateMap_smul (f : K →+* L) (a b : K) (P : K[X])
    (u : (shortCurve a b).CoordinateRing) :
    coordinateMap f a b (P • u) = P.map f • coordinateMap f a b u :=
  coordinateMapOfEq_smul f _ _ _ P u

theorem coordinateMap_injective (f : K →+* L) (a b : K) :
    Function.Injective (coordinateMap f a b) :=
  coordinateMapOfEq_injective f _ _ _

theorem coordinateMap_X (f : K →+* L) (a b : K) :
    coordinateMap f a b (coordinateX (shortCurve a b)) =
      coordinateX (shortCurve (f a) (f b)) := by
  change coordinateMap f a b (CoordinateRing.mk (shortCurve a b) (C X)) =
    CoordinateRing.mk (shortCurve (f a) (f b)) (C X)
  rw [coordinateMap_mk]
  simp only [Polynomial.map_C, Polynomial.coe_mapRingHom, Polynomial.map_X]

theorem coordinateMap_Y (f : K →+* L) (a b : K) :
    coordinateMap f a b (coordinateY (shortCurve a b)) =
      coordinateY (shortCurve (f a) (f b)) := by
  change coordinateMap f a b (CoordinateRing.mk (shortCurve a b) X) =
    CoordinateRing.mk (shortCurve (f a) (f b)) X
  rw [coordinateMap_mk, Polynomial.map_X]

/-- Extend the actual injective quotient map to the actual standard fraction fields. -/
def fieldMap (f : K →+* L) (a b : K) :
    (shortCurve a b).FunctionField →+* (shortCurve (f a) (f b)).FunctionField :=
  IsFractionRing.lift
    (g := (algebraMap (shortCurve (f a) (f b)).CoordinateRing
      (shortCurve (f a) (f b)).FunctionField).comp (coordinateMap f a b))
    ((IsFractionRing.injective (shortCurve (f a) (f b)).CoordinateRing
      (shortCurve (f a) (f b)).FunctionField).comp (coordinateMap_injective f a b))

theorem fieldMap_map (f : K →+* L) (a b : K) (u : (shortCurve a b).CoordinateRing) :
    fieldMap f a b
        (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u) =
      algebraMap (shortCurve (f a) (f b)).CoordinateRing
        (shortCurve (f a) (f b)).FunctionField (coordinateMap f a b u) :=
  IsFractionRing.lift_algebraMap _ u

theorem fieldMap_injective (f : K →+* L) (a b : K) :
    Function.Injective (fieldMap f a b) :=
  (fieldMap f a b).injective

theorem fieldMap_X (f : K →+* L) (a b : K) :
    fieldMap f a b (fieldX (shortCurve a b)) =
      fieldX (shortCurve (f a) (f b)) := by
  simp only [fieldX, fieldMap_map, coordinateMap_X]

theorem fieldMap_Y (f : K →+* L) (a b : K) :
    fieldMap f a b (fieldY (shortCurve a b)) =
      fieldY (shortCurve (f a) (f b)) := by
  simp only [fieldY, fieldMap_map, coordinateMap_Y]

theorem fieldMap_constants (f : K →+* L) (a b c : K) :
    fieldMap f a b (constants (shortCurve a b) c) =
      constants (shortCurve (f a) (f b)) (f c) := by
  change fieldMap f a b
      (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField
        (CoordinateRing.mk (shortCurve a b) (C (C c)))) =
    algebraMap (shortCurve (f a) (f b)).CoordinateRing
      (shortCurve (f a) (f b)).FunctionField
        (CoordinateRing.mk (shortCurve (f a) (f b)) (C (C (f c))))
  rw [fieldMap_map, coordinateMap_mk]
  simp only [Polynomial.map_C, Polynomial.coe_mapRingHom]

/-- The exact secant companion is preserved as its literal rational expression. -/
theorem fieldMap_companionX (f : K →+* L) (a b t Y : K) :
    fieldMap f a b (companionX (shortCurve a b) a b t Y) =
      companionX (shortCurve (f a) (f b)) (f a) (f b) (f t) (f Y) := by
  simp only [companionX, map_secantX, fieldMap_constants, fieldMap_X, fieldMap_Y]

theorem fieldMap_coordinates (f : K →+* L) (a b t Y : K) (i : Fin 2) :
    fieldMap f a b (coordinates a b t Y i) =
      coordinates (f a) (f b) (f t) (f Y) i := by
  by_cases hi : i = 0 <;>
    simp [coordinates, hi, fieldMap_X, fieldMap_companionX]

theorem fieldMap_mono (f : K →+* L) (a b t Y : K) (e : Fin 2 →₀ ℕ) :
    fieldMap f a b (GrowthSpread.mono (coordinates a b t Y) e) =
      GrowthSpread.mono (coordinates (f a) (f b) (f t) (f Y)) e := by
  simp only [GrowthSpread.mono, map_mul, map_pow, fieldMap_coordinates]

/-- The exact N31 basis formula commutes with coefficient mapping. -/
theorem coordinateDerivation_map (f : K →+* L) (a b : K)
    (u : (shortCurve a b).CoordinateRing) :
    coordinateDerivation (f a) (f b) (coordinateMap f a b u) =
      coordinateMap f a b (coordinateDerivation a b u) := by
  obtain ⟨P, Q, rfl⟩ := CoordinateRing.exists_smul_basis_eq u
  have hb (P Q : K[X]) :
      coordinateMap f a b (P • (1 : (shortCurve a b).CoordinateRing) +
        Q • CoordinateRing.mk (shortCurve a b) X) =
      P.map f • (1 : (shortCurve (f a) (f b)).CoordinateRing) +
        Q.map f • CoordinateRing.mk (shortCurve (f a) (f b)) X := by
    rw [map_add, coordinateMap_smul, coordinateMap_smul, map_one,
      coordinateMap_mk, Polynomial.map_X]
  simp only [hb, coordinateDerivation_smul_basis]
  simp [constantCoefficient, linearCoefficient, cubicPoly, Polynomial.derivative_map,
    _root_.map_ofNat]

theorem fieldDerivation_map_algebraMap (f : K →+* L) (a b : K)
    (u : (shortCurve a b).CoordinateRing) :
    fieldDerivation (f a) (f b)
        (fieldMap f a b
          (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u)) =
      fieldMap f a b
        (fieldDerivation a b
          (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u)) := by
  simp only [fieldDerivation, fieldMap_map, extendToFractionField_algebraMap,
    coordinateDerivation_map]

/-- Differential compatibility on every element of the actual standard fraction field. -/
theorem fieldDerivation_map (f : K →+* L) (a b : K)
    (z : (shortCurve a b).FunctionField) :
    fieldDerivation (f a) (f b) (fieldMap f a b z) =
      fieldMap f a b (fieldDerivation a b z) := by
  obtain ⟨u, v, -, rfl⟩ :=
    IsFractionRing.div_surjective (A := (shortCurve a b).CoordinateRing) z
  exact derivation_map_div (fieldDerivation a b) (fieldDerivation (f a) (f b))
    (fieldMap f a b) _ _ (fieldDerivation_map_algebraMap f a b u)
      (fieldDerivation_map_algebraMap f a b v)

theorem iterate_fieldDerivation_map (f : K →+* L) (a b : K) (n : ℕ)
    (z : (shortCurve a b).FunctionField) :
    ((fieldDerivation (f a) (f b))^[n]) (fieldMap f a b z) =
      fieldMap f a b (((fieldDerivation a b)^[n]) z) := by
  induction n with
  | zero => rfl
  | succ n ih =>
      simp only [Function.iterate_succ_apply', ih, fieldDerivation_map]

/-- The actual target derivative matrix is the entrywise image of the source matrix. -/
theorem matrix_fieldMap (f : K →+* L) (a b : K) {n : ℕ}
    (u : Fin n → (shortCurve a b).FunctionField) :
    DifferentialWronskian.matrix (fieldDerivation (f a) (f b))
        (fun j => fieldMap f a b (u j)) =
      (fieldMap f a b).mapMatrix (DifferentialWronskian.matrix (fieldDerivation a b) u) := by
  ext i j
  exact iterate_fieldDerivation_map f a b i.val (u j)

theorem det_fieldMap (f : K →+* L) (a b : K) {n : ℕ}
    (u : Fin n → (shortCurve a b).FunctionField) :
    (DifferentialWronskian.matrix (fieldDerivation (f a) (f b))
        (fun j => fieldMap f a b (u j))).det =
      fieldMap f a b (DifferentialWronskian.matrix (fieldDerivation a b) u).det := by
  rw [matrix_fieldMap, RingHom.map_det]

/-- Injectivity transports a Wronskian already known to be nonzero. -/
theorem det_fieldMap_ne_zero (f : K →+* L) (a b : K) {n : ℕ}
    (u : Fin n → (shortCurve a b).FunctionField)
    (hW : (DifferentialWronskian.matrix (fieldDerivation a b) u).det ≠ 0) :
    (DifferentialWronskian.matrix (fieldDerivation (f a) (f b))
      (fun j => fieldMap f a b (u j))).det ≠ 0 := by
  rw [det_fieldMap]
  simpa only [map_zero] using (fieldMap_injective f a b).ne hW

section PrimeField

variable (p : ℕ) [Fact p.Prime] (hp : 2 < p) (f : ZMod p →+* L) (a b : ZMod p)

include hp

/-- Independence is used in the original field before determinant transport. -/
theorem primeField_det_ne_zero {n : ℕ} (u : Fin n → (shortCurve a b).FunctionField)
    (hu : LinearIndependent (frobeniusField p (shortCurve a b).FunctionField) u) :
    (DifferentialWronskian.matrix (fieldDerivation (f a) (f b))
      (fun j => fieldMap f a b (u j))).det ≠ 0 :=
  det_fieldMap_ne_zero f a b u
    (GrowthEllipticWronskian.fieldDerivation_det_ne_zero p hp a b u hu)

/-- The exact source monomials have nonzero mapped Wronskians, with original independence. -/
theorem monomial_det_ne_zero (t Y : ZMod p) {n : ℕ} (e : Fin n → (Fin 2 →₀ ℕ))
    (he : LinearIndependent (frobeniusField p (shortCurve a b).FunctionField)
      (fun j => GrowthSpread.mono (coordinates a b t Y) (e j))) :
    (DifferentialWronskian.matrix (fieldDerivation (f a) (f b))
      (fun j => GrowthSpread.mono (coordinates (f a) (f b) (f t) (f Y)) (e j))).det ≠ 0 := by
  have h := primeField_det_ne_zero p hp f a b
    (fun j => GrowthSpread.mono (coordinates a b t Y) (e j)) he
  simpa only [fieldMap_mono] using h

end PrimeField

end ICFallDegrees.GrowthEllipticBaseChange

#print axioms ICFallDegrees.GrowthEllipticBaseChange.coordinateMap_mk
#print axioms ICFallDegrees.GrowthEllipticBaseChange.coordinateMap_smul
#print axioms ICFallDegrees.GrowthEllipticBaseChange.coordinateMap_injective
#print axioms ICFallDegrees.GrowthEllipticBaseChange.fieldMap_map
#print axioms ICFallDegrees.GrowthEllipticBaseChange.fieldMap_injective
#print axioms ICFallDegrees.GrowthEllipticBaseChange.fieldMap_X
#print axioms ICFallDegrees.GrowthEllipticBaseChange.fieldMap_Y
#print axioms ICFallDegrees.GrowthEllipticBaseChange.fieldMap_constants
#print axioms ICFallDegrees.GrowthEllipticBaseChange.fieldMap_companionX
#print axioms ICFallDegrees.GrowthEllipticBaseChange.fieldMap_mono
#print axioms ICFallDegrees.GrowthEllipticBaseChange.coordinateDerivation_map
#print axioms ICFallDegrees.GrowthEllipticBaseChange.fieldDerivation_map
#print axioms ICFallDegrees.GrowthEllipticBaseChange.iterate_fieldDerivation_map
#print axioms ICFallDegrees.GrowthEllipticBaseChange.matrix_fieldMap
#print axioms ICFallDegrees.GrowthEllipticBaseChange.det_fieldMap
#print axioms ICFallDegrees.GrowthEllipticBaseChange.det_fieldMap_ne_zero
#print axioms ICFallDegrees.GrowthEllipticBaseChange.primeField_det_ne_zero
#print axioms ICFallDegrees.GrowthEllipticBaseChange.monomial_det_ne_zero
