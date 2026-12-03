import ICFallDegrees.HigherSummandFunctionField
import ICFallDegrees.GrowthEllipticDerivation
import Mathlib.FieldTheory.KummerPolynomial
import Mathlib.FieldTheory.IntermediateField.Adjoin.Algebra
import Mathlib.RingTheory.Derivation.Basic

/-!
# Frobenius degree and constants in the actual standard function field

The base is explicitly ZMod p, so the finite-field Frobenius algebra map
has exponent p. The standard coordinate ring and fraction field are used
directly; no alternative function-field presentation is assumed equivalent.
-/

noncomputable section

namespace ICFallDegrees.GrowthEllipticFrobenius

open Polynomial WeierstrassCurve.Affine
open GrowthSecant GrowthNonTorsionInfinity GrowthNonTorsionInfinitySecant
open HigherSummandFunctionField
open scoped IntermediateField

section Frobenius

variable (p : ℕ) [Fact p.Prime] (F : Type*) [Field F] [Algebra (ZMod p) F]

/-- The p-th-power subfield, with the prime base field made explicit. -/
def frobeniusField : IntermediateField (ZMod p) F :=
  (FiniteField.frobeniusAlgHom (ZMod p) F).fieldRange

theorem mem_frobeniusField_iff (z : F) :
    z ∈ frobeniusField p F ↔ ∃ x : F, x^p = z := by
  change (∃ x : F, x^(Fintype.card (ZMod p)) = z) ↔ _
  rw [ZMod.card]

theorem pow_mem_frobeniusField (x : F) : x^p ∈ frobeniusField p F :=
  (mem_frobeniusField_iff p F _).mpr ⟨x, rfl⟩

theorem derivation_pow_char (D : Derivation (ZMod p) F F) (x : F) :
    D (x^p) = 0 := by
  letI : CharP F p := charP_of_injective_algebraMap' (ZMod p) F p
  rw [D.leibniz_pow]
  simp only [nsmul_eq_mul, CharP.cast_eq_zero, zero_mul]

theorem derivation_eq_zero_of_mem (D : Derivation (ZMod p) F F)
    (z : F) (hz : z ∈ frobeniusField p F) : D z = 0 := by
  obtain ⟨x, rfl⟩ := (mem_frobeniusField_iff p F z).mp hz
  exact derivation_pow_char p F D x

theorem not_mem_of_derivation_ne_zero (D : Derivation (ZMod p) F F)
    (x : F) (hx : D x ≠ 0) : x ∉ frobeniusField p F := by
  intro hmem
  exact hx (derivation_eq_zero_of_mem p F D x hmem)

/-- A non-Frobenius generator has prime degree over the p-th-power field. -/
theorem finrank_frobenius_of_adjoin (x : F) (hx : x ∉ frobeniusField p F)
    (hgen : IntermediateField.adjoin (frobeniusField p F) {x} = ⊤) :
    Module.finrank (frobeniusField p F) F = p := by
  let Fp := frobeniusField p F
  let xp : Fp := ⟨x^p, pow_mem_frobeniusField p F x⟩
  let P : Fp[X] := X^p - C xp
  have hnoroot (b : Fp) : b^p ≠ xp := by
    intro hb
    have hbpow : (b : F)^p = x^p := congrArg (fun z : Fp => (z : F)) hb
    have hbF : (b : F) = x := by
      apply (FiniteField.frobeniusAlgHom (ZMod p) F).injective
      change (b : F)^(Fintype.card (ZMod p)) = x^(Fintype.card (ZMod p))
      simpa only [ZMod.card] using hbpow
    exact hx (hbF ▸ b.property)
  have hirr : Irreducible P :=
    X_pow_sub_C_irreducible_of_prime (Fact.out : p.Prime) hnoroot
  have hmonic : P.Monic := Polynomial.monic_X_pow_sub_C xp (Fact.out : p.Prime).ne_zero
  have hroot : aeval x P = 0 := by
    simp only [P, map_sub, map_pow, aeval_X, aeval_C]
    change x^p - x^p = 0
    exact sub_self _
  have hint : IsIntegral Fp x := ⟨P, hmonic, hroot⟩
  have hmin : P = minpoly Fp x := minpoly.eq_of_irreducible_of_monic hirr hroot hmonic
  have hdim := IntermediateField.adjoin.finrank hint
  rw [hgen, IntermediateField.finrank_top', ← hmin] at hdim
  exact hdim.trans Polynomial.natDegree_X_pow_sub_C

/-- The actual derivative-zero set as an intermediate field over p-th powers. -/
def derivationConstants (D : Derivation (ZMod p) F F) :
    IntermediateField (frobeniusField p F) F where
  carrier := {z | D z = 0}
  zero_mem' := D.map_zero
  one_mem' := D.map_one_eq_zero
  add_mem' := by
    intro x y hx hy
    simp only [Set.mem_setOf_eq] at hx hy ⊢
    rw [map_add, hx, hy, add_zero]
  mul_mem' := by
    intro x y hx hy
    simp only [Set.mem_setOf_eq] at hx hy ⊢
    rw [D.leibniz, hx, hy, smul_zero, smul_zero, add_zero]
  algebraMap_mem' := by
    intro c
    exact derivation_eq_zero_of_mem p F D c c.property
  inv_mem' := by
    intro x hx
    simp only [Set.mem_setOf_eq] at hx ⊢
    rw [D.leibniz_inv, hx, smul_zero]

/-- Prime Frobenius degree makes every nonzero base derivation have exactly these constants. -/
theorem derivationConstants_eq_bot_of_finrank
    (hdegree : Module.finrank (frobeniusField p F) F = p)
    (D : Derivation (ZMod p) F F) (hD : D ≠ 0) :
    derivationConstants p F D = ⊥ := by
  let Fp := frobeniusField p F
  let E := derivationConstants p F D
  letI : FiniteDimensional Fp F := FiniteDimensional.of_finrank_pos (by
    change 0 < Module.finrank (frobeniusField p F) F
    rw [hdegree]
    exact (Fact.out : p.Prime).pos)
  have hdiv : Module.finrank Fp E ∣ p := by
    refine ⟨Module.finrank E F, ?_⟩
    rw [Module.finrank_mul_finrank, hdegree]
  rcases (Fact.out : p.Prime).eq_one_or_self_of_dvd _ hdiv with hone | hp
  · exact IntermediateField.finrank_eq_one_iff.mp hone
  · have htop : E = ⊤ := IntermediateField.eq_of_le_of_finrank_eq le_top (by
      rw [IntermediateField.finrank_top', hdegree, hp])
    exfalso
    apply hD
    ext z
    have hz : z ∈ E := htop ▸ IntermediateField.mem_top
    exact hz

theorem derivation_eq_zero_iff_mem_of_finrank
    (hdegree : Module.finrank (frobeniusField p F) F = p)
    (D : Derivation (ZMod p) F F) (hD : D ≠ 0) (z : F) :
    D z = 0 ↔ z ∈ frobeniusField p F := by
  constructor
  · intro hz
    have hmem : z ∈ derivationConstants p F D := hz
    rw [derivationConstants_eq_bot_of_finrank p F hdegree D hD,
      IntermediateField.mem_bot] at hmem
    obtain ⟨c, rfl⟩ := hmem
    exact c.property
  · exact derivation_eq_zero_of_mem p F D z

end Frobenius

section StandardGeneration

variable {K : Type*} [Field K]

/-- The standard field is generated by its actual two coordinate functions. -/
theorem adjoin_standard_coordinates_eq_top (a b : K) :
    IntermediateField.adjoin K
      {fieldX (shortCurve a b), fieldY (shortCurve a b)} = ⊤ := by
  let W := shortCurve a b
  let E := IntermediateField.adjoin K {fieldX W, fieldY W}
  change E = ⊤
  have hx : fieldX W ∈ E := IntermediateField.subset_adjoin K _ (by simp)
  have hy : fieldY W ∈ E := IntermediateField.subset_adjoin K _ (by simp)
  have hxmap : algebraMap K[X] W.FunctionField X = fieldX W := by
    simp only [fieldX, coordinateX, ← IsScalarTower.algebraMap_apply]
  have hpoly (f : K[X]) : algebraMap K[X] W.FunctionField f ∈ E := by
    induction f using Polynomial.induction_on' with
    | add f g hf hg => simpa only [map_add] using E.add_mem hf hg
    | monomial n c =>
      rw [← C_mul_X_pow_eq_monomial, map_mul, map_pow, hxmap]
      apply E.mul_mem ?_ (_root_.pow_mem hx n)
      change algebraMap K[X] W.FunctionField ((algebraMap K K[X]) c) ∈ E
      rw [← IsScalarTower.algebraMap_apply]
      exact E.algebraMap_mem c
  have hcoord (r : W.CoordinateRing) : algebraMap W.CoordinateRing W.FunctionField r ∈ E := by
    obtain ⟨f, g, rfl⟩ := CoordinateRing.exists_smul_basis_eq r
    simp only [Algebra.smul_def, map_add, map_mul, map_one, mul_one,
      ← IsScalarTower.algebraMap_apply]
    change algebraMap K[X] W.FunctionField f +
      algebraMap K[X] W.FunctionField g * fieldY W ∈ E
    exact E.add_mem (hpoly f) (E.mul_mem (hpoly g) hy)
  apply top_unique
  intro z _
  obtain ⟨r, s, _, rfl⟩ := IsFractionRing.div_surjective (A := W.CoordinateRing) z
  exact E.div_mem (hcoord r) (hcoord s)

end StandardGeneration

/-- Odd characteristic reconstructs y from its p-th power and x in the same standard field. -/
theorem adjoin_frobenius_X_eq_top (p : ℕ) [Fact p.Prime] (hp : 2 < p)
    (a b : ZMod p) :
    IntermediateField.adjoin (frobeniusField p (shortCurve a b).FunctionField)
      {fieldX (shortCurve a b)} = ⊤ := by
  let W := shortCurve a b
  let Fp := frobeniusField p W.FunctionField
  let E := IntermediateField.adjoin Fp {fieldX W}
  change E = ⊤
  have hx : fieldX W ∈ E := IntermediateField.mem_adjoin_simple_self _ _
  have hbase (z : W.FunctionField) (hz : z ∈ Fp) : z ∈ E :=
    E.algebraMap_mem (⟨z, hz⟩ : Fp)
  have hconstant (c : ZMod p) : constants W c ∈ E := by
    rw [constants_eq_algebraMap, IsScalarTower.algebraMap_apply (ZMod p) Fp W.FunctionField]
    exact E.algebraMap_mem _
  have hy2 : (fieldY W)^2 ∈ E := by
    rw [shortCurve_equation, cubic]
    exact E.add_mem (E.add_mem (_root_.pow_mem hx 3) (E.mul_mem (hconstant a) hx)) (hconstant b)
  have hy : fieldY W ∈ E := by
    by_cases hy0 : fieldY W = 0
    · rw [hy0]
      exact E.zero_mem
    obtain ⟨n, hn⟩ := (Fact.out : p.Prime).odd_of_ne_two (by omega)
    have hpn : p = 2*n+1 := by omega
    have he : (fieldY W)^p / ((fieldY W)^2)^n = fieldY W := by
      apply (div_eq_iff (pow_ne_zero n (pow_ne_zero 2 hy0))).mpr
      calc
        (fieldY W)^p = (fieldY W)^(2*n+1) := congrArg (fun m : ℕ => (fieldY W)^m) hpn
        _ = fieldY W * ((fieldY W)^2)^n := by
          rw [pow_add, pow_mul, pow_one]
          ring
    rw [← he]
    exact E.div_mem (hbase _ (pow_mem_frobeniusField p W.FunctionField _)) (_root_.pow_mem hy2 n)
  have hgen : IntermediateField.adjoin Fp {fieldX W, fieldY W} = ⊤ :=
    IntermediateField.adjoin_eq_top_of_adjoin_eq_top (ZMod p)
      (adjoin_standard_coordinates_eq_top a b)
  apply top_unique
  rw [← hgen]
  apply IntermediateField.adjoin_le_iff.mpr
  rintro z (rfl | rfl)
  · exact hx
  · exact hy

/-- The actual standard function field has degree p over its p-th-power subfield. -/
theorem standard_frobenius_finrank (p : ℕ) [Fact p.Prime] (hp : 2 < p)
    (a b : ZMod p) :
    Module.finrank (frobeniusField p (shortCurve a b).FunctionField)
      (shortCurve a b).FunctionField = p := by
  have h2 : (2 : ZMod p) ≠ 0 := by
    intro hz
    have hd := (ZMod.natCast_zmod_eq_zero_iff_dvd 2 p).mp hz
    exact (Nat.not_dvd_of_pos_of_lt (by decide) hp) hd
  apply finrank_frobenius_of_adjoin p (shortCurve a b).FunctionField
    (fieldX (shortCurve a b))
  · apply not_mem_of_derivation_ne_zero p (shortCurve a b).FunctionField
      (GrowthEllipticDerivation.normalizedDerivation a b)
    rw [GrowthEllipticDerivation.normalizedDerivation_X a b h2]
    exact one_ne_zero
  · exact adjoin_frobenius_X_eq_top p hp a b

/-- Every nonzero base derivation on this same standard field has exactly the p-th-power kernel. -/
theorem standard_derivation_eq_zero_iff_mem (p : ℕ) [Fact p.Prime] (hp : 2 < p)
    (a b : ZMod p)
    (D : Derivation (ZMod p) (shortCurve a b).FunctionField (shortCurve a b).FunctionField)
    (hD : D ≠ 0) (z : (shortCurve a b).FunctionField) :
    D z = 0 ↔ z ∈ frobeniusField p (shortCurve a b).FunctionField :=
  derivation_eq_zero_iff_mem_of_finrank p _ (standard_frobenius_finrank p hp a b) D hD z

theorem standard_derivation_eq_zero_iff_pow (p : ℕ) [Fact p.Prime] (hp : 2 < p)
    (a b : ZMod p)
    (D : Derivation (ZMod p) (shortCurve a b).FunctionField (shortCurve a b).FunctionField)
    (hD : D ≠ 0) (z : (shortCurve a b).FunctionField) :
    D z = 0 ↔ ∃ w : (shortCurve a b).FunctionField, w^p = z :=
  (standard_derivation_eq_zero_iff_mem p hp a b D hD z).trans
    (mem_frobeniusField_iff p _ z)

end ICFallDegrees.GrowthEllipticFrobenius

#print axioms ICFallDegrees.GrowthEllipticFrobenius.mem_frobeniusField_iff
#print axioms ICFallDegrees.GrowthEllipticFrobenius.pow_mem_frobeniusField
#print axioms ICFallDegrees.GrowthEllipticFrobenius.derivation_pow_char
#print axioms ICFallDegrees.GrowthEllipticFrobenius.derivation_eq_zero_of_mem
#print axioms ICFallDegrees.GrowthEllipticFrobenius.not_mem_of_derivation_ne_zero
#print axioms ICFallDegrees.GrowthEllipticFrobenius.finrank_frobenius_of_adjoin
#print axioms ICFallDegrees.GrowthEllipticFrobenius.derivationConstants_eq_bot_of_finrank
#print axioms ICFallDegrees.GrowthEllipticFrobenius.derivation_eq_zero_iff_mem_of_finrank
#print axioms ICFallDegrees.GrowthEllipticFrobenius.adjoin_standard_coordinates_eq_top
#print axioms ICFallDegrees.GrowthEllipticFrobenius.adjoin_frobenius_X_eq_top
#print axioms ICFallDegrees.GrowthEllipticFrobenius.standard_frobenius_finrank
#print axioms ICFallDegrees.GrowthEllipticFrobenius.standard_derivation_eq_zero_iff_mem
#print axioms ICFallDegrees.GrowthEllipticFrobenius.standard_derivation_eq_zero_iff_pow
