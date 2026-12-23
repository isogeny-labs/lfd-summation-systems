import ICFallDegrees.SylvesterDet
import ICFallDegrees.SelectorMBlock

/-!
# Summation polynomials and the fibre lemma (`lem:fibrem`)

This module defines Semaev's summation polynomials `S_n` by the resultant recursion of the
paper's Appendix on the m-summand selector bound, with the resultant taken as the determinant
of the explicit Sylvester matrix (`SylvesterDet.lean`), and proves the fibre lemma:

* (a) `S_n` has degree at most `2^(n-2)` in each variable (`degreeOf_S_le`);
* (b), (c) over an algebraically closed field, for a nonsingular curve, no fibre of `S_n`
  vanishes identically (`fibreB_ne_zero`, `fibreC_ne_zero`).

The generator `S_{m+1}(x_1, …, x_m, t)` of the direct presentation then satisfies the two
hypotheses of `SelectorMBlock.lfd_bound_min`, which gives the paper's `thm:selectorm` with no
hypothesis beyond `4a^3 + 27b^2 ≠ 0` and a primitive `2^k`-th root of unity
(`selector_lfd_bound`).

Indexing: `S n : MvPolynomial (Fin (n+3)) K` is the paper's `S_{n+3}`. Variable `0` is the
last variable (the one that carries `t` in the generator), variable `1` the one before it (the
free variable of a fibre), and variables `i+2` the first `n+1` variables.
-/

noncomputable section

open MvPolynomial

namespace ICFallDegrees.Summation

/-! ## Semaev's `S_3` as a ring expression -/

section Ring

variable {R : Type*} [CommRing R]

/-- Coefficient of `y^2` in `S_3(x, y, z)`. -/
def c2 (x z : R) : R := (x - z) ^ 2

/-- Coefficient of `y` in `S_3(x, y, z)`, expanded. -/
def c1 (a b x z : R) : R := -(2 * (x ^ 2 * z + a * x + x * z ^ 2 + a * z + 2 * b))

/-- Constant coefficient of `S_3(x, y, z)` in `y`. -/
def c0 (a b x z : R) : R := (x * z - a) ^ 2 - 4 * b * (x + z)

/-- Semaev's third summation polynomial for `y^2 = x^3 + a x + b`, as a polynomial in `y`. -/
def s3 (a b x y z : R) : R := c2 x z * y ^ 2 + c1 a b x z * y + c0 a b x z

theorem s3_eq (a b x y z : R) :
    s3 a b x y z = (x - z) ^ 2 * y ^ 2 - 2 * ((x + z) * (x * z + a) + 2 * b) * y +
      (x * z - a) ^ 2 - 4 * b * (x + z) := by
  simp only [s3, c2, c1, c0]; ring

theorem s3_swap_xy (a b x y z : R) : s3 a b x y z = s3 a b y x z := by
  simp only [s3, c2, c1, c0]; ring

theorem s3_swap_yz (a b x y z : R) : s3 a b x y z = s3 a b x z y := by
  simp only [s3, c2, c1, c0]; ring

variable {S : Type*} [CommRing S] {F : Type*} [FunLike F R S] [RingHomClass F R S]

theorem map_c2 (f : F) (x z : R) : f (c2 x z) = c2 (f x) (f z) := by simp [c2]

theorem map_c1 (f : F) (a b x z : R) : f (c1 a b x z) = c1 (f a) (f b) (f x) (f z) := by
  simp only [c1, map_neg, map_mul, map_add, map_pow, map_ofNat]

theorem map_c0 (f : F) (a b x z : R) : f (c0 a b x z) = c0 (f a) (f b) (f x) (f z) := by
  simp only [c0, map_sub, map_mul, map_add, map_pow, map_ofNat]

theorem map_s3 (f : F) (a b x y z : R) : f (s3 a b x y z) = s3 (f a) (f b) (f x) (f y) (f z) := by
  simp [s3, map_c2, map_c1, map_c0]

end Ring

/-! ## Degree bounds for the coefficient expressions -/

section Degree

variable {R : Type*} [CommRing R] {σ : Type*} (v : σ)

theorem degreeOf_ofNat_eq_zero (n : ℕ) [n.AtLeastTwo] :
    degreeOf v (OfNat.ofNat n : MvPolynomial σ R) = 0 := by
  rw [← map_ofNat (C : R →+* MvPolynomial σ R) n, degreeOf_C]

variable {a b x y z : MvPolynomial σ R}

theorem degreeOf_c2_le : degreeOf v (c2 x z) ≤ 2 * (degreeOf v x + degreeOf v z) := by
  unfold c2
  refine (degreeOf_pow_le v _ 2).trans ?_
  have h := degreeOf_sub_le v x z
  have := max_le_add_of_nonneg (Nat.zero_le (degreeOf v x)) (Nat.zero_le (degreeOf v z))
  omega

theorem degreeOf_c1_le (ha : degreeOf v a = 0) (hb : degreeOf v b = 0) :
    degreeOf v (c1 a b x z) ≤ 2 * (degreeOf v x + degreeOf v z) := by
  unfold c1
  rw [degreeOf_neg]
  refine (degreeOf_mul_le v _ _).trans ?_
  rw [degreeOf_ofNat_eq_zero, zero_add]
  have h1 := degreeOf_mul_le v (x ^ 2) z
  have h1' := degreeOf_pow_le v x 2
  have h2 := degreeOf_mul_le v a x
  have h3 := degreeOf_mul_le v x (z ^ 2)
  have h3' := degreeOf_pow_le v z 2
  have h4 := degreeOf_mul_le v a z
  have h5 := degreeOf_mul_le v (2 : MvPolynomial σ R) b
  rw [degreeOf_ofNat_eq_zero] at h5
  have s1 := degreeOf_add_le v (x ^ 2 * z) (a * x)
  have s2 := degreeOf_add_le v (x ^ 2 * z + a * x) (x * z ^ 2)
  have s3 := degreeOf_add_le v (x ^ 2 * z + a * x + x * z ^ 2) (a * z)
  have s4 := degreeOf_add_le v (x ^ 2 * z + a * x + x * z ^ 2 + a * z) (2 * b)
  omega

theorem degreeOf_c0_le (ha : degreeOf v a = 0) (hb : degreeOf v b = 0) :
    degreeOf v (c0 a b x z) ≤ 2 * (degreeOf v x + degreeOf v z) := by
  unfold c0
  refine (degreeOf_sub_le v _ _).trans ?_
  have h1 := degreeOf_pow_le v (x * z - a) 2
  have h1' := degreeOf_sub_le v (x * z) a
  have h1'' := degreeOf_mul_le v x z
  have h2 := degreeOf_mul_le v (4 * b) (x + z)
  have h2' := degreeOf_mul_le v (4 : MvPolynomial σ R) b
  rw [degreeOf_ofNat_eq_zero] at h2'
  have h2'' := degreeOf_add_le v x z
  omega

theorem degreeOf_s3_le (ha : degreeOf v a = 0) (hb : degreeOf v b = 0) :
    degreeOf v (s3 a b x y z) ≤ 2 * (degreeOf v x + degreeOf v y + degreeOf v z) := by
  unfold s3
  have h2 := degreeOf_c2_le v (x := x) (z := z)
  have h1 := degreeOf_c1_le v (x := x) (z := z) ha hb
  have h0 := degreeOf_c0_le v (x := x) (z := z) ha hb
  have m2 := degreeOf_mul_le v (c2 x z) (y ^ 2)
  have m2' := degreeOf_pow_le v y 2
  have m1 := degreeOf_mul_le v (c1 a b x z) y
  have s1 := degreeOf_add_le v (c2 x z * y ^ 2) (c1 a b x z * y)
  have s2 := degreeOf_add_le v (c2 x z * y ^ 2 + c1 a b x z * y) (c0 a b x z)
  omega

/-- A rename along an injective map does not involve variables outside the range. -/
theorem degreeOf_rename_eq_zero {τ : Type*} [DecidableEq τ] {f : σ → τ}
    (hf : Function.Injective f) (p : MvPolynomial σ R) {w : τ} (hw : w ∉ Set.range f) :
    degreeOf w (rename f p) = 0 := by
  apply le_antisymm _ (Nat.zero_le _)
  rw [degreeOf_eq_sup, Finset.sup_le_iff]
  intro m hm
  rw [support_rename_of_injective hf, Finset.mem_image] at hm
  obtain ⟨e, _, rfl⟩ := hm
  exact (Finsupp.mapDomain_notin_range e w hw).le

/-- `degreeOf` of a determinant is bounded by the column sums of entry bounds. -/
theorem degreeOf_det_le {ι : Type*} [Fintype ι] [DecidableEq ι]
    (M : Matrix ι ι (MvPolynomial σ R)) (d : ι → ℕ) (h : ∀ r c, degreeOf v (M r c) ≤ d c) :
    degreeOf v M.det ≤ ∑ c, d c := by
  rw [Matrix.det_apply']
  refine (degreeOf_sum_le v _ _).trans ?_
  rw [Finset.sup_le_iff]
  intro π _
  refine (degreeOf_mul_le v _ _).trans ?_
  have h1 : degreeOf v (((Equiv.Perm.sign π : ℤ) : MvPolynomial σ R)) = 0 := by
    rw [← map_intCast (C : R →+* MvPolynomial σ R), degreeOf_C]
  rw [h1, zero_add]
  refine (degreeOf_prod_le v _ _).trans ?_
  exact Finset.sum_le_sum (fun r _ => h (π r) r)

/-- Entry bounds for the Sylvester matrix from coefficient bounds. -/
theorem degreeOf_sylvester_le {m n : ℕ} {p q : Polynomial (MvPolynomial σ R)} {dp dq : ℕ}
    (hp : ∀ i, degreeOf v (p.coeff i) ≤ dp) (hq : ∀ i, degreeOf v (q.coeff i) ≤ dq)
    (r c : Fin n ⊕ Fin m) :
    degreeOf v (Sylvester.sylvester m n p q r c) ≤ Sum.elim (fun _ => dp) (fun _ => dq) c := by
  rcases c with i | j
  · rw [Sylvester.sylvester_inl, Polynomial.coeff_X_pow_mul']
    split_ifs
    · exact hp _
    · rw [degreeOf_zero]; exact Nat.zero_le _
  · rw [Sylvester.sylvester_inr, Polynomial.coeff_X_pow_mul']
    split_ifs
    · exact hq _
    · rw [degreeOf_zero]; exact Nat.zero_le _

theorem degreeOf_res_le {m n : ℕ} {p q : Polynomial (MvPolynomial σ R)} {dp dq : ℕ}
    (hp : ∀ i, degreeOf v (p.coeff i) ≤ dp) (hq : ∀ i, degreeOf v (q.coeff i) ≤ dq) :
    degreeOf v (Sylvester.res m n p q) ≤ n * dp + m * dq := by
  refine (degreeOf_det_le v _ _ (degreeOf_sylvester_le v hp hq)).trans ?_
  rw [Fintype.sum_sum_type]
  simp

end Degree

/-! ## The summation polynomials -/

section Def

variable {K : Type*} [Field K] (a b : K)

/-- `S_3` with variable `2 ↔ x_1`, `1 ↔ x_2`, `0 ↔ x_3`. -/
def S3 : MvPolynomial (Fin 3) K := s3 (C a) (C b) (X 2) (X 1) (X 0)

/-- `S_{n+3}(x_1, …, x_{n+1}, Y)` as a polynomial in `Y` over the ring of the `n+4` variables
of `S_{n+4}`: variable `0` becomes `Y` and variable `i+1` becomes variable `i+2`. -/
def liftP {n : ℕ} (f : MvPolynomial (Fin (n+3)) K) : Polynomial (MvPolynomial (Fin (n+4)) K) :=
  (finSuccEquiv K (n+2) f).map
    (rename (Fin.succ ∘ Fin.succ) : MvPolynomial (Fin (n+2)) K →ₐ[K] MvPolynomial (Fin (n+4)) K)

/-- `S_3(x_{n+3}, Y, x_{n+4})` as a polynomial in `Y`: variable `1` is `x_{n+3}`, variable `0`
is `x_{n+4}`. -/
def B3 (n : ℕ) : Polynomial (MvPolynomial (Fin (n+4)) K) :=
  Polynomial.C (c2 (X 1) (X 0)) * Polynomial.X ^ 2 +
    Polynomial.C (c1 (C a) (C b) (X 1) (X 0)) * Polynomial.X +
    Polynomial.C (c0 (C a) (C b) (X 1) (X 0))

/-- The summation polynomials: `S n` is the paper's `S_{n+3}`. -/
def S : (n : ℕ) → MvPolynomial (Fin (n+3)) K
  | 0 => S3 a b
  | n+1 => Sylvester.res (2 ^ (n+1)) 2 (liftP (S n)) (B3 a b n)

theorem S_zero : S a b 0 = S3 a b := rfl

theorem S_succ (n : ℕ) : S a b (n+1) = Sylvester.res (2 ^ (n+1)) 2 (liftP (S a b n)) (B3 a b n) :=
  rfl

/-! ### Part (a): the degree in each variable -/

theorem degreeOf_liftP_coeff {n : ℕ} (f : MvPolynomial (Fin (n+3)) K) (D : ℕ)
    (hf : ∀ w, degreeOf w f ≤ D) (w : Fin (n+4)) (i : ℕ) :
    degreeOf w ((liftP f).coeff i) ≤ if 2 ≤ w.val then D else 0 := by
  rw [liftP, Polynomial.coeff_map]
  have hinj : Function.Injective (Fin.succ ∘ Fin.succ : Fin (n+2) → Fin (n+4)) :=
    (Fin.succ_injective _).comp (Fin.succ_injective _)
  split_ifs with hw
  · obtain ⟨j, rfl⟩ : ∃ j : Fin (n+2), w = j.succ.succ :=
      ⟨⟨w.val - 2, by omega⟩, by ext; simp; omega⟩
    exact (degreeOf_rename_of_injective hinj j).le.trans
      ((degreeOf_coeff_finSuccEquiv _ _ _).trans (hf _))
  · change degreeOf w (rename (Fin.succ ∘ Fin.succ) ((finSuccEquiv K (n+2) f).coeff i)) ≤ 0
    rw [degreeOf_rename_eq_zero hinj]
    rintro ⟨j, rfl⟩
    simp at hw

theorem degreeOf_B3_coeff (n : ℕ) (w : Fin (n+4)) (i : ℕ) :
    degreeOf w ((B3 a b n).coeff i) ≤ if w.val < 2 then 2 else 0 := by
  have hX : 2 * (degreeOf w (X 1 : MvPolynomial (Fin (n+4)) K) +
      degreeOf w (X 0 : MvPolynomial (Fin (n+4)) K)) ≤
      if w.val < 2 then 2 else 0 := by
    rw [degreeOf_X, degreeOf_X]
    by_cases h0 : w = 0
    · subst h0; simp
    by_cases h1 : w = 1
    · subst h1; simp
    rw [if_neg h0, if_neg h1]
    simp
  have hc2 := (degreeOf_c2_le w (x := (X 1 : MvPolynomial (Fin (n+4)) K)) (z := X 0)).trans hX
  have hc1 := (degreeOf_c1_le w (x := (X 1 : MvPolynomial (Fin (n+4)) K)) (z := X 0)
    (degreeOf_C a w) (degreeOf_C b w)).trans hX
  have hc0 := (degreeOf_c0_le w (x := (X 1 : MvPolynomial (Fin (n+4)) K)) (z := X 0)
    (degreeOf_C a w) (degreeOf_C b w)).trans hX
  unfold B3
  rcases i with _ | _ | _ | i
  · simpa using hc0
  · simpa using hc1
  · simpa using hc2
  · simp [Polynomial.coeff_X_pow, Polynomial.coeff_X, Polynomial.coeff_C]

/-- Part (a) of the fibre lemma: `S_{n+3}` has degree at most `2^(n+1)` in each variable. -/
theorem degreeOf_S_le : ∀ (n : ℕ) (w : Fin (n+3)), degreeOf w (S a b n) ≤ 2 ^ (n+1)
  | 0, w => by
    rw [S_zero, S3, pow_one]
    refine (degreeOf_s3_le w (degreeOf_C a w) (degreeOf_C b w)).trans ?_
    rw [degreeOf_X, degreeOf_X, degreeOf_X]
    fin_cases w <;> simp
  | n+1, w => by
    rw [S_succ]
    refine (degreeOf_res_le w (degreeOf_liftP_coeff (S a b n) (2 ^ (n+1)) (degreeOf_S_le n) w)
      (degreeOf_B3_coeff a b n w)).trans ?_
    rw [pow_succ 2 (n+1)]
    split_ifs <;> omega

end Def

/-! ## The fibre polynomials -/

section Fibre

variable {K : Type*} [Field K] {A : Type*} [CommRing A] [Algebra K A]

/-- Separating variable `0` and mapping the coefficients: the fibre polynomial. -/
theorem map_finSuccEquiv {m : ℕ} (γ : Fin m → A) (f : MvPolynomial (Fin (m+1)) K) :
    (finSuccEquiv K m f).map (aeval γ : MvPolynomial (Fin m) K →ₐ[K] A) =
      aeval (Matrix.vecCons Polynomial.X (fun i => Polynomial.C (γ i))) f := by
  have key : (Polynomial.mapAlgHom (aeval γ : MvPolynomial (Fin m) K →ₐ[K] A)).comp
      (finSuccEquiv K m).toAlgHom =
      aeval (Matrix.vecCons Polynomial.X (fun i => Polynomial.C (γ i))) := by
    apply MvPolynomial.algHom_ext
    intro i
    refine Fin.cases ?_ (fun j => ?_) i
    · simp [Polynomial.coe_mapAlgHom, finSuccEquiv_X_zero]
    · simp [Polynomial.coe_mapAlgHom, finSuccEquiv_X_succ]
  have := DFunLike.congr_fun key f
  simpa [Polynomial.coe_mapAlgHom] using this

/-- A map of the coefficient ring commutes with `aeval`. -/
theorem map_aeval {B : Type*} [CommRing B] [Algebra K B] (φ : A →ₐ[K] B) {ι : Type*}
    (g : ι → Polynomial A) (f : MvPolynomial ι K) :
    (aeval g f).map (φ : A →+* B) = aeval (fun i => (g i).map (φ : A →+* B)) f := by
  have key : (Polynomial.mapAlgHom φ).comp (aeval g) =
      aeval (fun i => (g i).map (φ : A →+* B)) := by
    apply MvPolynomial.algHom_ext
    intro i
    simp [Polynomial.coe_mapAlgHom]
  have := DFunLike.congr_fun key f
  simpa [Polynomial.coe_mapAlgHom] using this

/-- Fibre (b): variable `0` free, the others at `β`. -/
def fibreB {m : ℕ} (β : Fin (m+1) → A) (f : MvPolynomial (Fin (m+2)) K) : Polynomial A :=
  aeval (Matrix.vecCons Polynomial.X (fun i => Polynomial.C (β i))) f

/-- Fibre (c): variable `0` at `t`, variable `1` free, the others at `β`. -/
def fibreC {m : ℕ} (t : A) (β : Fin m → A) (f : MvPolynomial (Fin (m+2)) K) : Polynomial A :=
  aeval (Matrix.vecCons (Polynomial.C t)
    (Matrix.vecCons Polynomial.X (fun i => Polynomial.C (β i)))) f

theorem natDegree_fibreB_le {m : ℕ} (β : Fin (m+1) → A) (f : MvPolynomial (Fin (m+2)) K) :
    (fibreB β f).natDegree ≤ degreeOf 0 f := by
  rw [fibreB, ← map_finSuccEquiv]
  exact Polynomial.natDegree_map_le.trans (natDegree_finSuccEquiv f).le

theorem fibreB_map_C {m : ℕ} (β : Fin (m+1) → A) (f : MvPolynomial (Fin (m+2)) K) :
    (fibreB β f).map (Polynomial.C : A →+* Polynomial A) =
      aeval (Matrix.vecCons Polynomial.X (fun i => Polynomial.C (Polynomial.C (β i)))) f := by
  rw [fibreB]
  refine (map_aeval (Polynomial.CAlgHom (R := K) (A := A)) _ f).trans ?_
  refine congrArg (fun g' => aeval g' f) (funext fun i => ?_)
  refine Fin.cases ?_ (fun j => ?_) i
  · simp
  · show Polynomial.map _ (Polynomial.C (β j)) = Polynomial.C (Polynomial.C (β j))
    rw [Polynomial.map_C]
    rfl

theorem liftP_map {n : ℕ} (f : MvPolynomial (Fin (n+3)) K) (g : Fin (n+4) → Polynomial A) :
    (liftP f).map (aeval g : MvPolynomial (Fin (n+4)) K →ₐ[K] Polynomial A) =
      aeval (Matrix.vecCons Polynomial.X (fun i => Polynomial.C (g i.succ.succ))) f := by
  rw [liftP, Polynomial.map_map]
  refine Eq.trans ?_ (map_finSuccEquiv (g ∘ Fin.succ ∘ Fin.succ) f)
  congr 1
  refine RingHom.ext fun x => ?_
  simp [aeval_rename]

theorem B3_map (a b : K) (n : ℕ) (g : Fin (n+4) → Polynomial A) :
    (B3 a b n).map (aeval g : MvPolynomial (Fin (n+4)) K →ₐ[K] Polynomial A) =
      Polynomial.C (c2 (g 1) (g 0)) * Polynomial.X ^ 2 +
        Polynomial.C (c1 (Polynomial.C (algebraMap K A a)) (Polynomial.C (algebraMap K A b))
          (g 1) (g 0)) * Polynomial.X +
        Polynomial.C (c0 (Polynomial.C (algebraMap K A a)) (Polynomial.C (algebraMap K A b))
          (g 1) (g 0)) := by
  simp only [B3, Polynomial.map_add, Polynomial.map_mul, Polynomial.map_C, Polynomial.map_pow,
    Polynomial.map_X]
  simp only [RingHom.coe_coe, map_c2, map_c1, map_c0, aeval_X, aeval_C,
    Polynomial.algebraMap_apply]

end Fibre

/-! ## The fibre lemma over an algebraically closed field -/

section Main

variable {K : Type*} [Field K] {F : Type*} [Field F]

/-- The case `n = 3` of part (c): `S_3(β, X, t)` is a nonzero polynomial. -/
theorem s3_poly_ne_zero (two_ne : (2 : F) ≠ 0) {a b : F} (ns : 4 * a ^ 3 + 27 * b ^ 2 ≠ 0)
    (β t : F) :
    s3 (Polynomial.C a) (Polynomial.C b) (Polynomial.C β) Polynomial.X (Polynomial.C t) ≠ 0 := by
  intro h
  have e : s3 (Polynomial.C a) (Polynomial.C b) (Polynomial.C β) Polynomial.X (Polynomial.C t) =
      Polynomial.C (SelectorFibre.c₂ t β) * Polynomial.X ^ 2 +
        Polynomial.C (SelectorFibre.c₁ a b t β) * Polynomial.X +
        Polynomial.C (SelectorFibre.c₀ a b t β) := by
    simp only [s3, c2, c1, c0, SelectorFibre.c₂, SelectorFibre.c₁, SelectorFibre.c₀, map_sub,
      map_mul, map_pow, map_add, map_neg, map_ofNat]
    ring
  rw [e] at h
  have h2 := congrArg (fun f => Polynomial.coeff f 2) h
  have h1 := congrArg (fun f => Polynomial.coeff f 1) h
  have h0 := congrArg (fun f => Polynomial.coeff f 0) h
  simp at h2 h1 h0
  exact SelectorFibre.fibre_nonzero two_ne a b t ns β ⟨h2, h1, h0⟩

variable [Algebra K F]

theorem two_ne_zero_map (two_ne : (2 : K) ≠ 0) : (2 : F) ≠ 0 := by
  rw [← map_ofNat (algebraMap K F) 2]
  exact (map_ne_zero _).mpr two_ne

theorem nonsingular_map {a b : K} (ns : 4 * a ^ 3 + 27 * b ^ 2 ≠ 0) :
    4 * algebraMap K F a ^ 3 + 27 * algebraMap K F b ^ 2 ≠ 0 := by
  have e : 4 * algebraMap K F a ^ 3 + 27 * algebraMap K F b ^ 2 =
      algebraMap K F (4 * a ^ 3 + 27 * b ^ 2) := by
    rw [map_add, map_mul, map_mul, map_pow, map_pow, map_ofNat, map_ofNat]
  rw [e]
  exact (map_ne_zero _).mpr ns

variable [IsAlgClosed F] (a b : K)

/-- One Sylvester step, shared by (b) and (c). -/
theorem aeval_S_succ_ne_zero (n : ℕ) (β : Fin (n+2) → F) (hβ : fibreB β (S a b n) ≠ 0)
    (g : Fin (n+4) → Polynomial F) (hg : ∀ i, g i.succ.succ = Polynomial.C (β i))
    (h10 : g 1 - g 0 ≠ 0)
    (hroot : ∀ ρ, (fibreB β (S a b n)).IsRoot ρ →
      s3 (Polynomial.C (algebraMap K F a)) (Polynomial.C (algebraMap K F b)) (g 1)
        (Polynomial.C ρ) (g 0) ≠ 0) :
    aeval g (S a b (n+1)) ≠ 0 := by
  rw [S_succ]
  have e := Sylvester.res_map
    (aeval g : MvPolynomial (Fin (n+4)) K →ₐ[K] Polynomial F).toRingHom (2 ^ (n+1)) 2
    (liftP (S a b n)) (B3 a b n)
  rw [AlgHom.toRingHom_eq_coe] at e
  change ((aeval g : MvPolynomial (Fin (n+4)) K →ₐ[K] Polynomial F) :
    MvPolynomial (Fin (n+4)) K →+* Polynomial F) (Sylvester.res _ _ _ _) ≠ 0
  rw [e, liftP_map, B3_map]
  have hP : aeval (Matrix.vecCons Polynomial.X (fun i => Polynomial.C (g i.succ.succ)))
      (S a b n) = (fibreB β (S a b n)).map (Polynomial.C : F →+* Polynomial F) := by
    rw [fibreB_map_C]
    refine congrArg (fun g' => aeval g' (S a b n)) (funext fun i => ?_)
    refine Fin.cases rfl (fun j => ?_) i
    simp [hg]
  rw [hP]
  unfold Sylvester.res
  refine Sylvester.det_ne_zero_of_roots hβ ?_ ?_ ?_ ?_
  · exact (natDegree_fibreB_le β _).trans (degreeOf_S_le a b n 0)
  · exact Polynomial.natDegree_quadratic_le
  · simp only [Polynomial.coeff_add, Polynomial.coeff_C_mul, Polynomial.coeff_X_pow,
      Polynomial.coeff_X, Polynomial.coeff_C]
    simpa [c2] using pow_ne_zero 2 h10
  · intro ρ hρ
    simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_pow,
      Polynomial.eval_X]
    exact hroot ρ hρ

/-- Part (b) of the fibre lemma: `S_{n+3}(β_1, …, β_{n+2}, Y)` is a nonzero polynomial. -/
theorem fibreB_ne_zero (two_ne : (2 : K) ≠ 0) (ns : 4 * a ^ 3 + 27 * b ^ 2 ≠ 0) :
    ∀ (n : ℕ) (β : Fin (n+2) → F), fibreB β (S a b n) ≠ 0
  | 0, β => by
    rw [fibreB, S_zero, S3, map_s3]
    have e2 : Matrix.vecCons (Polynomial.X : Polynomial F) (fun i : Fin 2 => Polynomial.C (β i))
      2 = Polynomial.C (β 1) := rfl
    have e1 : Matrix.vecCons (Polynomial.X : Polynomial F) (fun i : Fin 2 => Polynomial.C (β i))
      1 = Polynomial.C (β 0) := rfl
    have e0 : Matrix.vecCons (Polynomial.X : Polynomial F) (fun i : Fin 2 => Polynomial.C (β i))
      0 = Polynomial.X := rfl
    rw [aeval_X, aeval_X, aeval_X, aeval_C, aeval_C, e2, e1, e0, Polynomial.algebraMap_apply,
      Polynomial.algebraMap_apply, s3_swap_yz]
    exact s3_poly_ne_zero (two_ne_zero_map two_ne) (nonsingular_map ns) (β 1) (β 0)
  | n+1, β => by
    show aeval (Matrix.vecCons Polynomial.X (fun i => Polynomial.C (β i))) (S a b (n+1)) ≠ 0
    refine aeval_S_succ_ne_zero a b n (β ∘ Fin.succ) (fibreB_ne_zero two_ne ns n _) _
      (fun i => by simp) ?_ ?_
    · simp only [Matrix.cons_val_one, Matrix.cons_val_zero]
      exact sub_ne_zero.mpr (Polynomial.X_ne_C _).symm
    · intro ρ _
      simp only [Matrix.cons_val_one, Matrix.cons_val_zero]
      rw [s3_swap_yz]
      exact s3_poly_ne_zero (two_ne_zero_map two_ne) (nonsingular_map ns) _ _

/-- Part (c) of the fibre lemma: `S_{n+3}(β_1, …, β_{n+1}, X, t)` is a nonzero polynomial. -/
theorem fibreC_ne_zero (two_ne : (2 : K) ≠ 0) (ns : 4 * a ^ 3 + 27 * b ^ 2 ≠ 0) :
    ∀ (n : ℕ) (t : F) (β : Fin (n+1) → F), fibreC t β (S a b n) ≠ 0
  | 0, t, β => by
    rw [fibreC, S_zero, S3, map_s3]
    have e2 : Matrix.vecCons (Polynomial.C t) (Matrix.vecCons (Polynomial.X : Polynomial F)
      (fun i : Fin 1 => Polynomial.C (β i))) 2 = Polynomial.C (β 0) := rfl
    have e1 : Matrix.vecCons (Polynomial.C t) (Matrix.vecCons (Polynomial.X : Polynomial F)
      (fun i : Fin 1 => Polynomial.C (β i))) 1 = Polynomial.X := rfl
    have e0 : Matrix.vecCons (Polynomial.C t) (Matrix.vecCons (Polynomial.X : Polynomial F)
      (fun i : Fin 1 => Polynomial.C (β i))) 0 = Polynomial.C t := rfl
    rw [aeval_X, aeval_X, aeval_X, aeval_C, aeval_C, e2, e1, e0, Polynomial.algebraMap_apply,
      Polynomial.algebraMap_apply]
    exact s3_poly_ne_zero (two_ne_zero_map two_ne) (nonsingular_map ns) (β 0) t
  | n+1, t, β => by
    show aeval (Matrix.vecCons (Polynomial.C t)
      (Matrix.vecCons Polynomial.X (fun i => Polynomial.C (β i)))) (S a b (n+1)) ≠ 0
    refine aeval_S_succ_ne_zero a b n β (fibreB_ne_zero a b two_ne ns n β) _
      (fun i => by simp) ?_ ?_
    · simp only [Matrix.cons_val_one, Matrix.cons_val_zero]
      exact Polynomial.X_sub_C_ne_zero t
    · intro ρ _
      simp only [Matrix.cons_val_one, Matrix.cons_val_zero]
      rw [s3_swap_xy]
      exact s3_poly_ne_zero (two_ne_zero_map two_ne) (nonsingular_map ns) _ _

end Main

/-! ## The generator of the direct presentation and `thm:selectorm` -/

section Generator

variable {K : Type*} [Field K] (a b t : K)

/-- The bijection `0 ↦ last`, `i+1 ↦ i` of `Fin (n+2)`. -/
def rot (n : ℕ) : Fin (n+2) → Fin (n+2) := Matrix.vecCons (Fin.last (n+1)) Fin.castSucc

theorem rot_injective (n : ℕ) : Function.Injective (rot n) := by
  intro u w h
  rcases Fin.eq_zero_or_eq_succ u with rfl | ⟨i, rfl⟩ <;>
    rcases Fin.eq_zero_or_eq_succ w with rfl | ⟨j, rfl⟩
  · rfl
  · exfalso
    simp only [rot, Matrix.cons_val_zero, Matrix.cons_val_succ, Fin.ext_iff, Fin.val_last,
      Fin.coe_castSucc] at h
    have := j.isLt
    omega
  · exfalso
    simp only [rot, Matrix.cons_val_zero, Matrix.cons_val_succ, Fin.ext_iff, Fin.val_last,
      Fin.coe_castSucc] at h
    have := i.isLt
    omega
  · simp only [rot, Matrix.cons_val_succ, Fin.ext_iff, Fin.coe_castSucc, Fin.val_succ] at h ⊢
    omega

theorem rot_surjective (n : ℕ) : Function.Surjective (rot n) :=
  Finite.injective_iff_surjective.mp (rot_injective n)

/-- The generator `S_{n+3}(x_1, …, x_{n+2}, t)` of the direct presentation with `n+2` blocks:
block `i < n+1` is variable `castSucc i`, block `n+1` is variable `last`. -/
def gen (n : ℕ) : MvPolynomial (Fin (n+2)) K :=
  rename (rot n)
    (aeval (Matrix.vecCons (C t) X : Fin (n+3) → MvPolynomial (Fin (n+2)) K) (S a b n))

/-- Substituting a constant for variable `0` does not raise the degree in the others. -/
theorem degreeOf_aeval_consC_le {m : ℕ} (f : MvPolynomial (Fin (m+1)) K) (j : Fin m) :
    degreeOf j (aeval (Matrix.vecCons (C t) X : Fin (m+1) → MvPolynomial (Fin m) K) f) ≤
      degreeOf j.succ f := by
  have e : aeval (Matrix.vecCons (C t) X : Fin (m+1) → MvPolynomial (Fin m) K) f =
      Polynomial.eval (C t) (finSuccEquiv K m f) := by
    have key : (aeval (Matrix.vecCons (C t) X : Fin (m+1) → MvPolynomial (Fin m) K)) =
        ((Polynomial.aeval (C t : MvPolynomial (Fin m) K)).restrictScalars K).comp
          (finSuccEquiv K m).toAlgHom := by
      apply MvPolynomial.algHom_ext
      intro i
      refine Fin.cases ?_ (fun j => ?_) i
      · simp [finSuccEquiv_X_zero]
      · simp [finSuccEquiv_X_succ]
    rw [key]
    simp [Polynomial.coe_aeval_eq_eval]
  rw [e, Polynomial.eval_eq_sum_range]
  refine (degreeOf_sum_le _ _ _).trans ?_
  rw [Finset.sup_le_iff]
  intro i _
  refine (degreeOf_mul_le _ _ _).trans ?_
  have hc : degreeOf j ((C t : MvPolynomial (Fin m) K) ^ i) = 0 := by
    apply le_antisymm _ (Nat.zero_le _)
    refine (degreeOf_pow_le _ _ _).trans ?_
    rw [degreeOf_C, mul_zero]
  rw [hc, add_zero]
  exact degreeOf_coeff_finSuccEquiv f j i

theorem gen_degreeOf_le (n : ℕ) (w : Fin (n+2)) : degreeOf w (gen a b t n) ≤ 2 ^ (n+1) := by
  obtain ⟨j, rfl⟩ := rot_surjective n w
  rw [gen, degreeOf_rename_of_injective (rot_injective n)]
  exact (degreeOf_aeval_consC_le t _ j).trans (degreeOf_S_le a b n j.succ)

/-- The exponent hypothesis of `SelectorMBlock.lfd_bound_min`. -/
theorem gen_exponent_le (n : ℕ) (e : Fin (n+2) →₀ ℕ) (he : e ∈ (gen a b t n).support)
    (i : Fin (n+2)) : e i ≤ 2 ^ (n+1) :=
  (monomial_le_degreeOf i he).trans (gen_degreeOf_le a b t n i)

/-- `SelectorMBlock.q` as a substitution. -/
theorem q_eq_aeval {m : ℕ} (f : MvPolynomial (Fin (m+1)) K) (α : Fin m → K) :
    SelectorMBlock.q m f α =
      aeval (Fin.snoc (fun i => Polynomial.C (α i)) Polynomial.X : Fin (m+1) → Polynomial K) f := by
  rw [SelectorMBlock.q, aeval_def, eval₂_eq']
  apply Finset.sum_congr rfl
  intro e _
  rw [Fin.prod_univ_castSucc]
  simp only [Fin.snoc_castSucc, Fin.snoc_last, Polynomial.algebraMap_eq, map_mul, map_prod,
    map_pow]
  ring

theorem q_gen (n : ℕ) (α : Fin (n+1) → K) :
    SelectorMBlock.q (n+1) (gen a b t n) α = fibreC t α (S a b n) := by
  rw [q_eq_aeval, gen, aeval_rename, fibreC, ← AlgHom.comp_apply, comp_aeval]
  refine congrArg (fun g' => aeval g' (S a b n)) (funext fun i => ?_)
  refine Fin.cases ?_ (fun j => ?_) i
  · simp [Polynomial.algebraMap_eq]
  · refine Fin.cases ?_ (fun i => ?_) j
    · simp [rot, Fin.snoc_last]
    · simp [rot, Fin.snoc_castSucc]

theorem map_fibreC {F : Type*} [Field F] [Algebra K F] {m : ℕ} (β : Fin m → K)
    (f : MvPolynomial (Fin (m+2)) K) :
    (fibreC t β f).map (algebraMap K F) =
      fibreC (algebraMap K F t) (fun i => algebraMap K F (β i)) f := by
  rw [fibreC, fibreC]
  refine (map_aeval (Algebra.ofId K F) _ f).trans ?_
  refine congrArg (fun g' => aeval g' f) (funext fun i => ?_)
  refine Fin.cases ?_ (fun j => ?_) i
  · simp [Algebra.ofId_apply]
  · refine Fin.cases ?_ (fun i => ?_) j
    · simp
    · simp [Algebra.ofId_apply]

/-- The fibre hypothesis of `SelectorMBlock.lfd_bound_min`, for every point, not only the grid. -/
theorem q_gen_ne_zero (two_ne : (2 : K) ≠ 0) (ns : 4 * a ^ 3 + 27 * b ^ 2 ≠ 0) (n : ℕ)
    (α : Fin (n+1) → K) : SelectorMBlock.q (n+1) (gen a b t n) α ≠ 0 := by
  rw [q_gen]
  intro h
  have hm := congrArg (Polynomial.map (algebraMap K (AlgebraicClosure K))) h
  rw [Polynomial.map_zero, map_fibreC] at hm
  exact fibreC_ne_zero a b two_ne ns n _ _ hm

/-- `thm:selectorm` for the direct presentation with `m = n+2` blocks:
`LFD ≤ (m-1) k + min(k, m-1) + 1`, for a nonsingular curve, `t ∈ K`, and a primitive `2^k`-th
root of unity in `K`. -/
theorem selector_lfd_bound (n k : ℕ) (hk : 0 < k) {ζ : K} (root : IsPrimitiveRoot ζ (2 ^ k))
    (ns : 4 * a ^ 3 + 27 * b ^ 2 ≠ 0) :
    HasLFDBound (ChainQuotient.chainInputs K (n+2) k ∪ {CarryAllM.lift (n+2) k (gen a b t n)})
      ((n+1) * k + min k (n+1) + 1) :=
  SelectorMBlock.lfd_bound_min (n+1) k (Nat.succ_pos n) hk root (gen a b t n)
    (fun e he i => gen_exponent_le a b t n e he i)
    (fun α _ => q_gen_ne_zero a b t (SelectorFibre.two_ne_zero_of_root hk root) ns n α)

/-- Prime-field entry point with `k ≥ m - 1`: `LFD ≤ (m-1) k + (m-1) + 1`. -/
theorem selector_prime_field (p : ℕ) [Fact p.Prime] (n k : ℕ) (hk : n + 1 ≤ k)
    (root : 2 ^ k ∣ p - 1) (a b t : ZMod p) (ns : 4 * a ^ 3 + 27 * b ^ 2 ≠ 0) :
    HasLFDBound (ChainQuotient.chainInputs (ZMod p) (n+2) k ∪
      {CarryAllM.lift (n+2) k (gen a b t n)}) ((n+1) * k + (n+1) + 1) := by
  obtain ⟨ζ, hζ⟩ := SelectorBound.exists_primitiveRoot_zmod p k root
  have h := selector_lfd_bound a b t n k (by omega) hζ ns
  rwa [min_eq_right hk] at h

/-- The ordinary degree of the direct presentation's generator is exactly `m(m-1)`, `m = n+2`:
the exponent bound of `degreeOf_S_le` gives `≤`, and a nonzero coefficient at
`∏ x_i^(2^(m-1)-1)` gives `≥`. This is the leading-term computation of `thm:allm` (2). -/
theorem gen_totalDegree_eq (n k : ℕ) (hn : 1 ≤ n) (hk : n + 2 ≤ k)
    (top : coeff (CarryAllM.topExp (n+2)) (gen a b t n) ≠ 0) :
    (CarryAllM.lift (n+2) k (gen a b t n)).totalDegree = (n+2) * (n+1) := by
  have hm : 3 ≤ n + 2 := by omega
  have bound : ∀ s ∈ (gen a b t n).support, ∀ i, s i ≤ 2 ^ (n+1) :=
    fun s hs i => gen_exponent_le a b t n s hs i
  refine le_antisymm ?_ ?_
  · exact CarryAllM.lift_totalDegree_le (n+2) k (n+1) _ (fun s hs i =>
      CarryAllM.weight_small hm hk ((bound s hs i).trans (Nat.le_succ _)))
  · have below : 2 ^ (n+1) + 1 < 2 ^ k :=
      lt_of_lt_of_le (lt_of_lt_of_le (CarryAllM.two_pow_pred_add_one_lt hm) (Nat.sub_le _ _))
        (CarryAllM.two_pow_le hk)
    have topSmall : ∀ i, CarryAllM.topExp (n+2) i < 2 ^ k := by
      intro i
      rw [CarryAllM.topExp_apply]
      exact lt_of_le_of_lt (Nat.sub_le _ _) (lt_trans (Nat.lt_succ_self _) below)
    have small : ∀ s ∈ (gen a b t n).support, ∀ i, s i < 2 ^ k := fun s hs i => by
      have := bound s hs i; omega
    have coefficient :
        coeff (CarryAllM.maskExp (n+2) k (CarryAllM.topExp (n+2)))
          (CarryAllM.lift (n+2) k (gen a b t n)) ≠ 0 := by
      rw [CarryAllM.coeff_lift small topSmall]
      exact top
    have key := le_totalDegree (mem_support_iff.mpr coefficient)
    rw [CarryAllM.maskExp_sum] at key
    simp only [CarryAllM.topExp_apply, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
      smul_eq_mul] at key
    have hw : CarryAllM.weight k (2 ^ (n + 2 - 1) - 1) = n + 1 := by
      rw [show n + 2 - 1 = n + 1 from rfl]
      exact CarryAllM.weight_two_pow_sub_one (show n + 1 ≤ k by omega)
    rw [hw] at key
    exact key

/-- Part (2) of `thm:allm` for the summation polynomial itself, `m = n+2`: if the coefficient
of `∏ x_i^(2^(m-1)-1)` in `S_{m+1}(x_1, …, x_m, t)` is nonzero and `k ≥ m ≥ 3`, then
`LFD ≥ m(m-1) + 1`. The degree bound that `CarryAllM.lfd_ge_onset` takes as a hypothesis is
`degreeOf_S_le`. -/
theorem allm_onset (two_ne : (2 : K) ≠ 0) (n k : ℕ) (hn : 1 ≤ n) (hk : n + 2 ≤ k)
    (top : coeff (CarryAllM.topExp (n+2)) (gen a b t n) ≠ 0) :
    ∀ e ≤ (n+2) * (n+1), ¬HasLFDBound
      (ChainQuotient.chainInputs K (n+2) k ∪ {CarryAllM.lift (n+2) k (gen a b t n)}) e :=
  CarryAllM.lfd_ge_onset two_ne (n+2) k (by omega) hk (gen a b t n)
    (fun s hs i => gen_exponent_le a b t n s hs i) top

end Generator

end ICFallDegrees.Summation

end

/-! Audit: the fibre lemma and the unconditional selector bound rest on no axiom beyond the
three of classical logic. The `#print axioms` lines are kept here instead. -/
#print axioms ICFallDegrees.Summation.degreeOf_S_le
#print axioms ICFallDegrees.Summation.fibreB_ne_zero
#print axioms ICFallDegrees.Summation.fibreC_ne_zero
#print axioms ICFallDegrees.Summation.selector_lfd_bound
#print axioms ICFallDegrees.Summation.selector_prime_field
#print axioms ICFallDegrees.Summation.gen_totalDegree_eq
#print axioms ICFallDegrees.Summation.allm_onset
