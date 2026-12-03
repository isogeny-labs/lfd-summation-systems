import ICFallDegrees.GrowthEllipticDerivation

/-!
# The actual elliptic derivation at infinity

The unscaled derivation on the standard short-curve function field raises
the norm degree of coordinate-ring elements by at most one. The construction
uses the existing basis, norm, and infinity valuation, including all zero
and positive-characteristic degree-drop cases.
-/

noncomputable section

namespace ICFallDegrees.GrowthEllipticDerivationInfinity

open Polynomial WeierstrassCurve.Affine
open GrowthEllipticDerivation GrowthNonTorsionInfinity GrowthNonTorsionInfinitySecant
open scoped nonZeroDivisors Multiplicative

section PolynomialBounds

variable {K : Type*} [CommRing K]

/-- The derivative degree bound retains zero and characteristic-dependent drops. -/
theorem degree_derivative_add_one_le (P : K[X]) :
    P.derivative.degree + 1 ≤ P.degree := by
  by_cases hd : P.derivative = 0
  · simp [hd]
  have hp : P ≠ 0 := by
    intro h
    exact hd (by simp [h])
  have hlt := Polynomial.degree_derivative_lt hp
  rw [Polynomial.degree_eq_natDegree hd, Polynomial.degree_eq_natDegree hp] at hlt ⊢
  have hn : P.derivative.natDegree + 1 ≤ P.natDegree :=
    Nat.succ_le_iff.mpr (WithBot.coe_lt_coe.mp hlt)
  exact_mod_cast hn

def cubicPoly (a b : K) : K[X] := X^3 + C a*X + C b

def constantCoefficient (a b : K) (Q : K[X]) : K[X] :=
  C 2*cubicPoly a b*Q.derivative + (C 3*X^2+C a)*Q

def linearCoefficient (P : K[X]) : K[X] := C 2*P.derivative

theorem degree_cubicPoly_le (a b : K) : (cubicPoly a b).degree ≤ 3 := by
  apply (Polynomial.degree_add_le _ _).trans
  apply max_le
  · apply (Polynomial.degree_add_le _ _).trans
    exact max_le (Polynomial.degree_X_pow_le 3)
      ((Polynomial.degree_C_mul_X_le a).trans (by norm_num))
  · exact Polynomial.degree_C_le.trans (by norm_num)

theorem degree_constantCoefficient_le (a b : K) (Q : K[X]) :
    (constantCoefficient a b Q).degree ≤ Q.degree + 2 := by
  have hc : (C (2:K)*cubicPoly a b).degree ≤ 3 := by
    simpa only [zero_add] using
      Polynomial.degree_mul_le_of_le (Polynomial.degree_C_le (a := (2:K)))
        (degree_cubicPoly_le a b)
  have hq : (C (3:K)*X^2+C a).degree ≤ (2:WithBot ℕ) := by
    exact (Polynomial.degree_add_le _ _).trans
      (max_le (Polynomial.degree_C_mul_X_pow_le 2 (3:K))
        (Polynomial.degree_C_le.trans (by norm_num)))
  apply (Polynomial.degree_add_le _ _).trans
  apply max_le
  · calc
      (C 2*cubicPoly a b*Q.derivative).degree ≤ 3+Q.derivative.degree :=
        Polynomial.degree_mul_le_of_le hc le_rfl
      _ = (Q.derivative.degree+1)+2 := by
        rw [show (3:WithBot ℕ) = 1+2 by norm_num]
        exact (add_comm (1+2) Q.derivative.degree).trans
          (add_assoc Q.derivative.degree 1 2).symm
      _ ≤ Q.degree+2 := add_le_add_right (degree_derivative_add_one_le Q) _
  · calc
      ((C 3*X^2+C a)*Q).degree ≤ 2+Q.degree :=
        Polynomial.degree_mul_le_of_le hq le_rfl
      _ = Q.degree+2 := add_comm _ _

theorem degree_linearCoefficient_add_one_le (P : K[X]) :
    (linearCoefficient P).degree + 1 ≤ P.degree := by
  have h : (linearCoefficient P).degree ≤ P.derivative.degree := by
    simpa only [linearCoefficient, zero_add] using
      Polynomial.degree_mul_le_of_le (Polynomial.degree_C_le (a := (2:K)))
        (le_refl P.derivative.degree)
  exact (add_le_add_right h 1).trans (degree_derivative_add_one_le P)

end PolynomialBounds

section CoordinateRing

variable {K : Type*} [Field K]

theorem polynomialDerivation_C (a : K) (P : K[X]) :
    polynomialDerivation a (C P) = (2*Polynomial.X)*C P.derivative := by
  simp [polynomialDerivation]

theorem coordinateDerivation_C (a b : K) (P : K[X]) :
    coordinateDerivation a b (CoordinateRing.mk (shortCurve a b) (C P)) =
      (2*CoordinateRing.mk (shortCurve a b) Polynomial.X) *
        CoordinateRing.mk (shortCurve a b) (C P.derivative) := by
  rw [coordinateDerivation_mk, polynomialDerivation_C, map_mul, map_mul, _root_.map_ofNat]

/-- The exact coefficient formula in the actual standard coordinate-ring basis. -/
theorem coordinateDerivation_smul_basis (a b : K) (P Q : K[X]) :
    coordinateDerivation a b
        (P • (1:(shortCurve a b).CoordinateRing) +
          Q • CoordinateRing.mk (shortCurve a b) Polynomial.X) =
      constantCoefficient a b Q • (1:(shortCurve a b).CoordinateRing) +
        linearCoefficient P • CoordinateRing.mk (shortCurve a b) Polynomial.X := by
  let W := shortCurve a b
  have hy : CoordinateRing.mk W Polynomial.X ^ 2 =
      CoordinateRing.mk W (C (cubicPoly a b)) := by
    have h := CoordinateRing.smul_basis_mul_Y W (0:K[X]) 1
    simpa [W, shortCurve, CoordinateRing.smul, cubicPoly, pow_two] using h
  simp only [CoordinateRing.smul, mul_one]
  conv_lhs =>
    simp only [map_add, Derivation.leibniz, coordinateDerivation_C, smul_eq_mul]
  change (2*CoordinateRing.mk W Polynomial.X)*CoordinateRing.mk W (C P.derivative) +
      (CoordinateRing.mk W (C Q)*coordinateDerivation a b (coordinateY W) +
        CoordinateRing.mk W Polynomial.X *
          ((2*CoordinateRing.mk W Polynomial.X)*CoordinateRing.mk W (C Q.derivative))) = _
  rw [coordinateDerivation_Y]
  change (2*CoordinateRing.mk W Polynomial.X)*CoordinateRing.mk W (C P.derivative) +
      (CoordinateRing.mk W (C Q)*(3*CoordinateRing.mk W (C Polynomial.X)^2+
          CoordinateRing.mk W (C (C a))) +
        CoordinateRing.mk W Polynomial.X *
          ((2*CoordinateRing.mk W Polynomial.X)*CoordinateRing.mk W (C Q.derivative))) =
      CoordinateRing.mk W (C (constantCoefficient a b Q)) +
        CoordinateRing.mk W (C (linearCoefficient P))*CoordinateRing.mk W Polynomial.X
  simp only [constantCoefficient, linearCoefficient, cubicPoly, map_add, map_mul, map_pow,
    _root_.map_ofNat] at hy ⊢
  linear_combination 2*CoordinateRing.mk W (C Q.derivative)*hy

/-- The exact existing norm degree rises by at most one under the actual derivation. -/
theorem norm_degree_coordinateDerivation_le (a b : K) (u : (shortCurve a b).CoordinateRing) :
    (Algebra.norm K[X] (coordinateDerivation a b u)).degree ≤
      (Algebra.norm K[X] u).degree + 1 := by
  obtain ⟨P,Q,rfl⟩ := CoordinateRing.exists_smul_basis_eq u
  rw [coordinateDerivation_smul_basis, CoordinateRing.degree_norm_smul_basis,
    CoordinateRing.degree_norm_smul_basis]
  apply max_le
  · calc
      2 • (constantCoefficient a b Q).degree ≤ 2 • (Q.degree+2) := by
        gcongr
        exact degree_constantCoefficient_le a b Q
      _ = (2 • Q.degree+3)+1 := by norm_num [nsmul_add, add_assoc]
      _ ≤ max (2 • P.degree) (2 • Q.degree+3)+1 :=
        add_le_add_right (le_max_right _ _) 1
  · calc
      2 • (linearCoefficient P).degree+3 =
          2 • ((linearCoefficient P).degree+1)+1 := by norm_num [nsmul_add, add_assoc]
      _ ≤ 2 • P.degree+1 := by
        gcongr
        exact degree_linearCoefficient_add_one_le P
      _ ≤ max (2 • P.degree) (2 • Q.degree+3)+1 :=
        add_le_add_right (le_max_left _ _) 1

/-- The same bound for the existing coordinate-ring value, including zero. -/
theorem coordinateValue_coordinateDerivation_le (a b : K)
    (u : (shortCurve a b).CoordinateRing) :
    coordinateValue (shortCurve a b) (coordinateDerivation a b u) ≤
      (↑(Multiplicative.ofAdd (1:ℤ)) : ℤₘ₀) * coordinateValue (shortCurve a b) u := by
  classical
  by_cases hu : u = 0
  · simp [hu, coordinateValue]
  by_cases hd : coordinateDerivation a b u = 0
  · simp [hd, coordinateValue]
  have hnu : Algebra.norm K[X] u ≠ 0 :=
    (Algebra.norm_ne_zero_iff_of_basis (CoordinateRing.basis (shortCurve a b))).2 hu
  have hnd : Algebra.norm K[X] (coordinateDerivation a b u) ≠ 0 :=
    (Algebra.norm_ne_zero_iff_of_basis (CoordinateRing.basis (shortCurve a b))).2 hd
  have hn : (Algebra.norm K[X] (coordinateDerivation a b u)).natDegree ≤
      (Algebra.norm K[X] u).natDegree+1 := by
    have h := norm_degree_coordinateDerivation_le a b u
    rw [Polynomial.degree_eq_natDegree hnd, Polynomial.degree_eq_natDegree hnu] at h
    exact_mod_cast h
  rw [coordinateValue, coordinateValue, if_neg hd, if_neg hu,
    ← WithZero.coe_mul, ← ofAdd_add, WithZero.coe_le_coe, Multiplicative.ofAdd_le]
  exact_mod_cast (show (Algebra.norm K[X] (coordinateDerivation a b u)).natDegree ≤
    1+(Algebra.norm K[X] u).natDegree by simpa only [Nat.add_comm] using hn)

theorem infinityValuation_fieldDerivation_map_le (a b : K)
    (u : (shortCurve a b).CoordinateRing) :
    infinityValuation (shortCurve a b)
        (fieldDerivation a b
          (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u)) ≤
      (↑(Multiplicative.ofAdd (1:ℤ)) : ℤₘ₀) *
        infinityValuation (shortCurve a b)
          (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u) := by
  change infinityValuation (shortCurve a b)
      (extendToFractionField (coordinateDerivation a b)
        (algebraMap (shortCurve a b).CoordinateRing (shortCurve a b).FunctionField u)) ≤ _
  rw [extendToFractionField_algebraMap, infinityValuation_map, infinityValuation_map]
  exact coordinateValue_coordinateDerivation_le a b u

end CoordinateRing

section QuotientBound

variable {K F : Type*} [CommRing K] [Field F] [Algebra K F]

/-- A valuation derivation bound is preserved by division, including the total zero case. -/
theorem valuation_derivation_div_le (v : Valuation F ℤₘ₀) (D : Derivation K F F)
    (c : ℤₘ₀) (f g : F) (hf : v (D f) ≤ c*v f) (hg : v (D g) ≤ c*v g) :
    v (D (f/g)) ≤ c*v (f/g) := by
  by_cases hg0 : g = 0
  · subst g
    simp
  have hv0 : v g ≠ 0 := v.ne_zero_iff.mpr hg0
  have hnum : v (g*D f-f*D g) ≤ c*v f*v g := by
    apply (v.map_sub _ _).trans
    apply max_le
    · rw [map_mul]
      calc
        v g*v (D f) ≤ v g*(c*v f) := mul_le_mul_left' hf _
        _ = c*v f*v g := by ac_rfl
    · rw [map_mul]
      calc
        v f*v (D g) ≤ v f*(c*v g) := mul_le_mul_left' hg _
        _ = c*v f*v g := by ac_rfl
  rw [D.leibniz_div]
  simp only [smul_eq_mul, map_mul, map_pow, Valuation.map_inv, Valuation.map_div]
  calc
    (v g)⁻¹^2*v (g*D f-f*D g) ≤ (v g)⁻¹^2*(c*v f*v g) :=
      mul_le_mul_left' hnum _
    _ = c*(v f/v g) := by
      rw [pow_two, div_eq_mul_inv]
      calc
        (v g)⁻¹*(v g)⁻¹*(c*v f*v g) =
            (c*v f*(v g)⁻¹)*((v g)⁻¹*v g) := by ac_rfl
        _ = c*(v f*(v g)⁻¹) := by rw [inv_mul_cancel₀ hv0, mul_one, mul_assoc]

end QuotientBound

section FunctionField

variable {K : Type*} [Field K]

/-- The unscaled derivation loses at most one order at the actual infinity place. -/
theorem infinityValuation_fieldDerivation_le (a b : K)
    (f : (shortCurve a b).FunctionField) :
    infinityValuation (shortCurve a b) (fieldDerivation a b f) ≤
      (↑(Multiplicative.ofAdd (1:ℤ)) : ℤₘ₀) * infinityValuation (shortCurve a b) f := by
  obtain ⟨u,v,-,rfl⟩ :=
    IsFractionRing.div_surjective (A := (shortCurve a b).CoordinateRing) f
  exact valuation_derivation_div_le (infinityValuation (shortCurve a b))
    (fieldDerivation a b) _ _ _
    (infinityValuation_fieldDerivation_map_le a b u)
    (infinityValuation_fieldDerivation_map_le a b v)

/-- The corresponding local bound for every iterate of the same actual derivation. -/
theorem infinityValuation_iterate_fieldDerivation_le (a b : K) (n : ℕ)
    (f : (shortCurve a b).FunctionField) :
    infinityValuation (shortCurve a b) ((fieldDerivation a b)^[n] f) ≤
      (↑(Multiplicative.ofAdd (n:ℤ)) : ℤₘ₀) * infinityValuation (shortCurve a b) f := by
  induction n with
  | zero => simp
  | succ n ih =>
      rw [Function.iterate_succ_apply']
      calc
        _ ≤ (↑(Multiplicative.ofAdd (1:ℤ)) : ℤₘ₀) *
            infinityValuation (shortCurve a b) ((fieldDerivation a b)^[n] f) :=
          infinityValuation_fieldDerivation_le a b _
        _ ≤ (↑(Multiplicative.ofAdd (1:ℤ)) : ℤₘ₀) *
            ((↑(Multiplicative.ofAdd (n:ℤ)) : ℤₘ₀) *
              infinityValuation (shortCurve a b) f) := mul_le_mul_left' ih _
        _ = _ := by
          simp only [← mul_assoc, ← WithZero.coe_mul, ← ofAdd_add,
            Nat.cast_succ, add_comm]

end FunctionField

end ICFallDegrees.GrowthEllipticDerivationInfinity

#print axioms ICFallDegrees.GrowthEllipticDerivationInfinity.degree_derivative_add_one_le
#print axioms ICFallDegrees.GrowthEllipticDerivationInfinity.degree_constantCoefficient_le
#print axioms ICFallDegrees.GrowthEllipticDerivationInfinity.degree_linearCoefficient_add_one_le
#print axioms ICFallDegrees.GrowthEllipticDerivationInfinity.coordinateDerivation_smul_basis
#print axioms ICFallDegrees.GrowthEllipticDerivationInfinity.norm_degree_coordinateDerivation_le
#print axioms ICFallDegrees.GrowthEllipticDerivationInfinity.coordinateValue_coordinateDerivation_le
#print axioms ICFallDegrees.GrowthEllipticDerivationInfinity.infinityValuation_fieldDerivation_map_le
#print axioms ICFallDegrees.GrowthEllipticDerivationInfinity.valuation_derivation_div_le
#print axioms ICFallDegrees.GrowthEllipticDerivationInfinity.infinityValuation_fieldDerivation_le
#print axioms ICFallDegrees.GrowthEllipticDerivationInfinity.infinityValuation_iterate_fieldDerivation_le
