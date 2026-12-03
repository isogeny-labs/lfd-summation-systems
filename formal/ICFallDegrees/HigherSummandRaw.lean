import N21SummationPairSpecialization
import ICFallDegrees.GrowthSlice
import ICFallDegrees.PresentationTransport

/-!
# The actual multivariate summation source and its two-coordinate slice

Stage j has j+2 summand variables, in their original order, followed by the
pinned target. Specialization retains the first two variables and sets every
later summand variable to one. The chain adapter retains the outer target
normal form; its ideal congruence does not assume a source-wide degree bound.
-/

noncomputable section

namespace ICFallDegrees.HigherSummandRaw

open MvPolynomial FiniteQuotient ChainQuotient ChainClosureBridge SummandGrowthTransfer
open HigherSummandRecursion HigherSummandPaddedProbe

section Raw

variable {K : Type*} [CommRing K]

/-- The actual S_(j+3), with j+2 summand variables and pinned final target t. -/
def raw (j : ℕ) (a b t : K) : MvPolynomial (Fin (j+2)) K :=
  (summationPolynomial (C a) (C b)
    (sequenceOfFin (fun i : Fin (j+2) => X i)) j).eval (C t)

theorem map_raw {R : Type*} [CommRing R] (j : ℕ)
    (f : MvPolynomial (Fin (j+2)) K →+* R) (a b t : K) :
    f (raw j a b t) =
      (summationPolynomial (f (C a)) (f (C b))
        (fun i => f (sequenceOfFin (fun v : Fin (j+2) => X v) i)) j).eval (f (C t)) := by
  unfold raw
  rw [← Polynomial.eval₂_at_apply f, ← Polynomial.eval_map, map_summationPolynomial]

/-- This is the exact scalar expression used by the finite-prefix target theorem. -/
theorem eval_raw (j : ℕ) (a b t : K) (u : Fin (j+2) → K) :
    MvPolynomial.eval u (raw j a b t) =
      (summationPolynomial a b (sequenceOfFin u) j).eval t := by
  have hseq : (fun i => MvPolynomial.eval u
      (sequenceOfFin (fun v : Fin (j+2) => (X v : MvPolynomial (Fin (j+2)) K)) i)) =
      sequenceOfFin u := by
    funext i
    by_cases hi : i < j+2 <;> simp [sequenceOfFin, hi]
  simpa only [MvPolynomial.eval_C, hseq] using map_raw j (MvPolynomial.eval u) a b t

/-- Pin every summand coordinate after the first two to the order-two x-coordinate 1. -/
def slice (j : ℕ) :
    MvPolynomial (Fin (j+2)) K →ₐ[K] MvPolynomial (Fin 2) K :=
  aeval (fun i => if i.val = 0 then X 0 else if i.val = 1 then X 1 else 1)

@[simp] theorem slice_C (j : ℕ) (c : K) : slice j (C c) = C c := by
  simp [slice]

@[simp] theorem slice_X (j : ℕ) (i : Fin (j+2)) :
    slice (K := K) j (X i) = if i.val = 0 then X 0 else if i.val = 1 then X 1 else 1 := by
  simp [slice]

/-- The finite source coordinates bind to N21's actual x,y,ones,t order. -/
theorem slice_raw (j : ℕ) (a b t : K) :
    slice j (raw j a b t) =
      summationValue (C a) (C b) (pairSourceSequence (X 0) (X 1) (C t) j) j := by
  change (slice j).toRingHom (raw j a b t) = _
  rw [map_raw j (slice j).toRingHom]
  simp only [AlgHom.toRingHom_eq_coe, AlgHom.coe_toRingHom, slice_C]
  unfold summationValue
  rw [show pairSourceSequence (X 0) (X 1) (C t : MvPolynomial (Fin 2) K) j (j+2) = C t by
    simp [pairSourceSequence]]
  apply congrArg (fun p : Polynomial (MvPolynomial (Fin 2) K) => p.eval (C t))
  apply summationPolynomial_congr_prefix
  intro i hi
  rw [sequenceOfFin, dif_pos hi, slice_X, pairSourceSequence,
    Function.update_of_ne (by omega)]

end Raw

section Parity

variable {K : Type*} [Field K]

theorem s3_eq_S3poly (a b t : K) :
    s3 (C a) (C b) (X 0) (X 1) (C t) = GrowthReduction.S3poly a b t := by
  simp only [s3, GrowthReduction.S3poly, map_pow, map_mul, _root_.map_ofNat]

theorem slice_raw_even (a t : K) (r : ℕ) :
    slice (2*r) (raw (2*r) a (-1-a) t) =
      C (((a+3)^2)^(r*4^r)) * (GrowthReduction.S3poly a (-1-a) t)^(4^r) := by
  have hb : (C (-1-a) : MvPolynomial (Fin 2) K) = -1-C a := by simp
  have hs := s3_eq_S3poly a (-1-a) t
  rw [hb] at hs
  rw [slice_raw, hb, pairSource_even, hs]
  simp only [map_pow, map_add, _root_.map_ofNat]

/-- Map the field identity, retaining arbitrary variables in the target coefficient ring. -/
theorem s3_one_linear_square_map {R : Type*} [CommRing R] (f : K →+* R)
    (a t : K) (ht : t ≠ 1) :
    s3Polynomial (f a) (-1-f a) 1 (f t) =
      Polynomial.C (f ((t-1)^2)) *
        (Polynomial.X-Polynomial.C (f ((t+a+2)/(t-1))))^2 := by
  have h := congrArg (Polynomial.map f) (s3_one_linear_square a t ht)
  simpa only [map_s3Polynomial, map_sub, map_neg, map_one,
    Polynomial.map_mul, Polynomial.map_C, Polynomial.map_pow,
    Polynomial.map_sub, Polynomial.map_X] using h

/-- The odd S4 base after base change; no field structure on the polynomial ring is used. -/
theorem s4_order_two_translate_map {R : Type*} [CommRing R] (f : K →+* R)
    (a t : K) (x y : R) (ht : t ≠ 1) :
    HigherSummandS4Probe.s4 (f a) (-1-f a) x y 1 (f t) =
      f ((t-1)^4) * (s3 (f a) (-1-f a) x y (f ((t+a+2)/(t-1))))^2 := by
  rw [← paddedResultant_s3_s3, ← s3Polynomial_coeff (f a) (-1-f a) 1 (f t),
    s3_one_linear_square_map f a t ht, paddedResultant_quadratic_linear_power]
  change (f ((t-1)^2))^2 *
    (s3Polynomial (f a) (-1-f a) x y).eval (f ((t+a+2)/(t-1)))^2 = _
  rw [s3Polynomial_eval]
  simp only [map_pow]
  ring

theorem slice_raw_odd (a t : K) (r : ℕ) (ht : t ≠ 1) :
    slice (2*r+1) (raw (2*r+1) a (-1-a) t) =
      C ((((a+3)^4)^(r*4^r)) * (t-1)^(4^(r+1))) *
        (GrowthReduction.S3poly a (-1-a) ((t+a+2)/(t-1)))^(2*4^r) := by
  have hb : (C (-1-a) : MvPolynomial (Fin 2) K) = -1-C a := by simp
  have hs := s3_eq_S3poly a (-1-a) ((t+a+2)/(t-1))
  rw [hb] at hs
  rw [slice_raw, hb, pairSource_odd_base,
    s4_order_two_translate_map C a t (X 0) (X 1) ht, mul_pow, hs]
  have hpow : 4*4^r = 4^(r+1) := by rw [pow_succ, Nat.mul_comm]
  simp only [map_mul, map_pow, map_add, _root_.map_ofNat, ← pow_mul, hpow, mul_assoc]

theorem scalar_s3_power_degree (a b t c : K) (e : ℕ) (i : Fin 2) :
    (C c * (GrowthReduction.S3poly a b t)^e).degreeOf i ≤ e*2 := by
  exact (degreeOf_C_mul_le _ i c).trans
    ((degreeOf_pow_le i _ e).trans (Nat.mul_le_mul_left e (s3_coordinate_degree a b t i)))

theorem slice_raw_even_degree (a t : K) (r : ℕ) (i : Fin 2) :
    (slice (2*r) (raw (2*r) a (-1-a) t)).degreeOf i ≤ 2^(2*r+1) := by
  rw [slice_raw_even]
  calc
    _ ≤ 4^r*2 := scalar_s3_power_degree _ _ _ _ _ i
    _ = 2^(2*r+1) := by simpa [Nat.mul_comm] using (two_pow_pair_stage 0 r).symm

theorem slice_raw_odd_degree (a t : K) (r : ℕ) (ht : t ≠ 1) (i : Fin 2) :
    (slice (2*r+1) (raw (2*r+1) a (-1-a) t)).degreeOf i ≤ 2^((2*r+1)+1) := by
  rw [slice_raw_odd a t r ht]
  calc
    _ ≤ (2*4^r)*2 := scalar_s3_power_degree _ _ _ _ _ i
    _ = 2^((2*r+1)+1) := by
      rw [show (2*r+1)+1 = 1+2*r+1 by omega, two_pow_pair_stage]
      norm_num
      ring

theorem support_box_of_degree (p : MvPolynomial (Fin 2) K) (j k : ℕ)
    (degree : ∀ i, p.degreeOf i ≤ 2^(j+1)) (hk : j+2 ≤ k) :
    ∀ e ∈ p.support, ∀ i, e i < 2^k := by
  intro e he i
  exact lt_of_le_of_lt ((monomial_le_degreeOf i he).trans (degree i))
    (Nat.pow_lt_pow_right (by omega) (by omega))

end Parity

section ChainSlice

variable {K : Type*} [Field K]

/-- Retain the first two chain blocks at their original depths and pin later blocks to 1. -/
def chainSlice (j k : ℕ) : P ((j+2)*k) K →ₐ[K] P (2*k) K :=
  aeval (fun v =>
    if (row v).val = 0 then X (var 2 k 0 (depth v))
    else if (row v).val = 1 then X (var 2 k 1 (depth v)) else 1)

@[simp] theorem chainSlice_X (j k : ℕ) (v : Fin ((j+2)*k)) :
    chainSlice (K := K) j k (X v) =
      if (row v).val = 0 then X (var 2 k 0 (depth v))
      else if (row v).val = 1 then X (var 2 k 1 (depth v)) else 1 := by
  simp [chainSlice]

theorem chainSlice_linear (j k : ℕ) (v : Fin ((j+2)*k)) :
    (chainSlice (K := K) j k (X v)).totalDegree ≤ 1 := by
  rw [chainSlice_X]
  split_ifs <;> simp

theorem chainSlice_chainPolynomial (j k : ℕ) (v : Fin ((j+2)*k)) :
    chainSlice j k (chainPolynomial K (j+2) k v) =
      if (row v).val = 0 then chainPolynomial K 2 k (var 2 k 0 (depth v))
      else if (row v).val = 1 then chainPolynomial K 2 k (var 2 k 1 (depth v)) else 0 := by
  by_cases h0 : (row v).val = 0
  · have hr : row v = (0 : Fin (j+2)) := Fin.ext h0
    by_cases hn : (depth v).val+1 < k <;>
      simp [chainPolynomial, chainTail, chainSlice, h0, hr, hn]
  · have hr : row v ≠ (0 : Fin (j+2)) := fun h => h0 (congrArg Fin.val h)
    by_cases h1 : (row v).val = 1
    · by_cases hn : (depth v).val+1 < k <;>
        simp [chainPolynomial, chainTail, chainSlice, h0, hr, h1, hn]
    · by_cases hn : (depth v).val+1 < k <;>
        simp [chainPolynomial, chainTail, chainSlice, h0, hr, h1, hn]

theorem chainSlice_chain_mem (j k : ℕ) (v : Fin ((j+2)*k)) :
    chainSlice j k (chainPolynomial K (j+2) k v) ∈ Ideal.span (chainInputs K 2 k) := by
  rw [chainSlice_chainPolynomial]
  split_ifs
  · exact Ideal.subset_span ⟨_, rfl⟩
  · exact Ideal.subset_span ⟨_, rfl⟩
  · exact (Ideal.span (chainInputs K 2 k)).zero_mem

theorem chainSlice_span_mem (j k : ℕ) {p : P ((j+2)*k) K}
    (hp : p ∈ Ideal.span (chainInputs K (j+2) k)) :
    chainSlice j k p ∈ Ideal.span (chainInputs K 2 k) := by
  have hm := PresentationTransport.ideal_map_mem (chainSlice j k) _ hp
  apply (Ideal.span_le.mpr ?_) hm
  rintro _ ⟨_, ⟨v, rfl⟩, rfl⟩
  exact chainSlice_chain_mem j k v

/-- Raw specialization and depth-zero chain embedding form an exact commuting square. -/
theorem chainSlice_rawEmbed (j k : ℕ) (hk : 0 < k)
    (p : MvPolynomial (Fin (j+2)) K) :
    chainSlice j k (rawEmbed k hk p) = rawEmbed k hk (slice j p) := by
  have hc : (chainSlice (K := K) j k).comp (rawEmbed k hk) =
      (rawEmbed k hk).comp (slice j) := by
    ext i : 1
    by_cases h0 : i.val = 0
    · have hi : i = 0 := Fin.ext h0
      simp [rawEmbed, chainSlice, slice, h0, hi]
    · have hi : i ≠ 0 := fun h => h0 (congrArg Fin.val h)
      by_cases h1 : i.val = 1 <;> simp [rawEmbed, chainSlice, slice, h0, hi, h1]
  exact DFunLike.congr_fun hc p

/-- The actual normalized source generator. -/
def normalized (j k : ℕ) (hk : 0 < k) (a b t : K) : P ((j+2)*k) K :=
  normalForm (chainInputs K (j+2) k) (chainInputs_nonzero (j+2) k)
    (rawEmbed k hk (raw j a b t))

/-- The actual chain presentation; no arbitrary replacement polynomial is an input. -/
def inputs (j k : ℕ) (hk : 0 < k) (a b t : K) : Set (P ((j+2)*k) K) :=
  chainInputs K (j+2) k ∪ {normalized j k hk a b t}

/-- Ideal transport preserves normal form after applying the target normal form. -/
theorem normalForm_chainSlice_normalForm_rawEmbed (two_ne : (2 : K) ≠ 0)
    (j k : ℕ) (hk : 0 < k) (p : MvPolynomial (Fin (j+2)) K) :
    normalForm (chainInputs K 2 k) (chainInputs_nonzero 2 k)
        (chainSlice j k (normalForm (chainInputs K (j+2) k)
          (chainInputs_nonzero (j+2) k) (rawEmbed k hk p))) =
      normalForm (chainInputs K 2 k) (chainInputs_nonzero 2 k)
        (rawEmbed k hk (slice j p)) := by
  apply normalForm_eq_of _ _ (reduced_chain_ideal_trivial 2 k two_ne)
    (normalForm_reduced _ _ _)
  have h := chainSlice_span_mem j k
    (sub_normalForm_mem (chainInputs K (j+2) k) (chainInputs_nonzero (j+2) k)
      (rawEmbed k hk p))
  rw [map_sub, chainSlice_rawEmbed] at h
  have h' := sub_normalForm_mem (chainInputs K 2 k) (chainInputs_nonzero 2 k)
    (rawEmbed k hk (slice j p))
  convert (Ideal.span (chainInputs K 2 k)).sub_mem h' h using 1
  ring

/-- The concrete source endpoint retains the outer target normal form explicitly. -/
theorem normalForm_chainSlice_normalized (two_ne : (2 : K) ≠ 0)
    (j k : ℕ) (hk : 0 < k) (a b t : K) :
    normalForm (chainInputs K 2 k) (chainInputs_nonzero 2 k)
        (chainSlice j k (normalized j k hk a b t)) =
      normalForm (chainInputs K 2 k) (chainInputs_nonzero 2 k)
        (rawEmbed k hk (slice j (raw j a b t))) :=
  normalForm_chainSlice_normalForm_rawEmbed two_ne j k hk (raw j a b t)

/-- Recover a raw polynomial only when its own surviving exponent box is strict. -/
theorem expand_normalForm_rawEmbed {m : ℕ} (two_ne : (2 : K) ≠ 0)
    (k : ℕ) (hk : 0 < k) (p : MvPolynomial (Fin m) K)
    (box : ∀ e ∈ p.support, ∀ i, e i < 2^k) :
    expand K m k (normalForm (chainInputs K m k) (chainInputs_nonzero m k)
      (rawEmbed k hk p)) = p := by
  classical
  rw [normalForm_rawEmbed two_ne k hk]
  unfold binaryLift
  rw [map_sum]
  conv_rhs => rw [p.as_sum]
  apply Finset.sum_congr rfl
  intro e he
  rw [expand_monomial]
  apply congrArg (fun d => monomial d (coeff e p))
  ext i
  have h := congrFun (ChainModelMap.bitExp_digits
    (fun q => e q % 2^k) (fun _ => Nat.mod_lt _ (Nat.two_pow_pos k))) i
  exact h.trans (Nat.mod_eq_of_lt (box e he i))

theorem expand_normalForm_chainSlice_normalized (two_ne : (2 : K) ≠ 0)
    (j k : ℕ) (hk : 0 < k) (a b t : K)
    (box : ∀ e ∈ (slice j (raw j a b t)).support, ∀ i, e i < 2^k) :
    expand K 2 k (normalForm (chainInputs K 2 k) (chainInputs_nonzero 2 k)
      (chainSlice j k (normalized j k hk a b t))) = slice j (raw j a b t) := by
  rw [normalForm_chainSlice_normalized two_ne j k hk,
    expand_normalForm_rawEmbed two_ne k hk _ box]

end ChainSlice

section Growth

variable {K : Type*} [Field K]

theorem slice_raw_even_mem (a t : K) (r : ℕ) (𝔭 : Ideal (GrowthReduction.Q K))
    (hs : GrowthReduction.S3poly a (-1-a) t ∈ 𝔭) :
    slice (2*r) (raw (2*r) a (-1-a) t) ∈ 𝔭 := by
  rw [slice_raw_even]
  exact 𝔭.mul_mem_left _ (𝔭.pow_mem_of_mem hs (4^r) (by positivity))

theorem slice_raw_odd_mem (a t : K) (r : ℕ) (ht : t ≠ 1)
    (𝔭 : Ideal (GrowthReduction.Q K))
    (hs : GrowthReduction.S3poly a (-1-a) ((t+a+2)/(t-1)) ∈ 𝔭) :
    slice (2*r+1) (raw (2*r+1) a (-1-a) t) ∈ 𝔭 := by
  rw [slice_raw_odd a t r ht]
  exact 𝔭.mul_mem_left _ (𝔭.pow_mem_of_mem hs (2*4^r) (by positivity))

theorem normalized_slice_mem_idealSpace (two_ne : (2 : K) ≠ 0)
    (j k : ℕ) (hk : 0 < k) (a b t : K) (𝔭 : Ideal (GrowthReduction.Q K)) (D : ℕ)
    (degree : (normalized j k hk a b t).totalDegree ≤ D)
    (box : ∀ e ∈ (slice j (raw j a b t)).support, ∀ i, e i < 2^k)
    (member : slice j (raw j a b t) ∈ 𝔭) :
    normalForm (chainInputs K 2 k) (chainInputs_nonzero 2 k)
      (chainSlice j k (normalized j k hk a b t)) ∈ GrowthReduction.idealSpace 𝔭 k D := by
  refine ⟨normalForm_reduced _ _ _, ?_, ?_⟩
  · exact (normalForm_totalDegree_le _ _ _).trans
      ((AffineTransport.degree_le (chainSlice j k) (chainSlice_linear j k) _).trans degree)
  · rw [expand_normalForm_chainSlice_normalized two_ne j k hk a b t box]
    exact member

/-- The exact actual-input hypothesis consumed by GrowthSlice. -/
theorem inputs_slice (two_ne : (2 : K) ≠ 0) (j k : ℕ) (hk : 0 < k)
    (a b t : K) (𝔭 : Ideal (GrowthReduction.Q K)) (D : ℕ)
    (box : ∀ e ∈ (slice j (raw j a b t)).support, ∀ i, e i < 2^k)
    (member : slice j (raw j a b t) ∈ 𝔭) :
    ∀ f ∈ inputs j k hk a b t, f.totalDegree ≤ D →
      chainSlice j k f ∉ chainInputs K 2 k →
      normalForm (chainInputs K 2 k) (chainInputs_nonzero 2 k)
        (chainSlice j k f) ∈ GrowthReduction.idealSpace 𝔭 k D := by
  intro f hf hd _
  rcases hf with hf | hf
  · obtain ⟨v, rfl⟩ := hf
    rw [normalForm_of_mem _ _ (reduced_chain_ideal_trivial 2 k two_ne)
      (chainSlice_chain_mem j k v)]
    exact (GrowthReduction.idealSpace 𝔭 k D).zero_mem
  · rcases Set.mem_singleton_iff.mp hf with rfl
    exact normalized_slice_mem_idealSpace two_ne j k hk a b t 𝔭 D hd box member

theorem inputs_even_lfd_gt (two_ne : (2 : K) ≠ 0) (r k : ℕ) (hk : 0 < k)
    (depth : 2*r+2 ≤ k) (a t : K) (𝔭 : Ideal (GrowthReduction.Q K)) [𝔭.IsPrime]
    (hX : ∀ i : Fin 2, (X i : GrowthReduction.Q K) ∉ 𝔭)
    (hs : GrowthReduction.S3poly a (-1-a) t ∈ 𝔭)
    (D : ℕ) (fei : GrowthReduction.FEI 𝔭 k (D-1))
    (unit : (1 : P ((2*r+2)*k) K) ∈ Ideal.span (inputs (2*r) k hk a (-1-a) t)) :
    ¬ HasLFDBound (inputs (2*r) k hk a (-1-a) t) D := by
  apply GrowthSlice.slice_lfd_gt two_ne k 𝔭 hX D fei
    (chainSlice (2*r) k) (chainSlice_linear (2*r) k) _ ?_ unit
  exact inputs_slice two_ne (2*r) k hk a (-1-a) t 𝔭 D
    (support_box_of_degree _ (2*r) k (slice_raw_even_degree a t r) depth)
    (slice_raw_even_mem a t r 𝔭 hs)

theorem inputs_odd_lfd_gt (two_ne : (2 : K) ≠ 0) (r k : ℕ) (hk : 0 < k)
    (depth : (2*r+1)+2 ≤ k) (a t : K) (ht : t ≠ 1)
    (𝔭 : Ideal (GrowthReduction.Q K)) [𝔭.IsPrime]
    (hX : ∀ i : Fin 2, (X i : GrowthReduction.Q K) ∉ 𝔭)
    (hs : GrowthReduction.S3poly a (-1-a) ((t+a+2)/(t-1)) ∈ 𝔭)
    (D : ℕ) (fei : GrowthReduction.FEI 𝔭 k (D-1))
    (unit : (1 : P (((2*r+1)+2)*k) K) ∈
      Ideal.span (inputs (2*r+1) k hk a (-1-a) t)) :
    ¬ HasLFDBound (inputs (2*r+1) k hk a (-1-a) t) D := by
  apply GrowthSlice.slice_lfd_gt two_ne k 𝔭 hX D fei
    (chainSlice (2*r+1) k) (chainSlice_linear (2*r+1) k) _ ?_ unit
  exact inputs_slice two_ne (2*r+1) k hk a (-1-a) t 𝔭 D
    (support_box_of_degree _ (2*r+1) k (slice_raw_odd_degree a t r ht) depth)
    (slice_raw_odd_mem a t r ht 𝔭 hs)

end Growth

end ICFallDegrees.HigherSummandRaw

#print axioms ICFallDegrees.HigherSummandRaw.eval_raw
#print axioms ICFallDegrees.HigherSummandRaw.slice_raw
#print axioms ICFallDegrees.HigherSummandRaw.slice_raw_even
#print axioms ICFallDegrees.HigherSummandRaw.slice_raw_odd
#print axioms ICFallDegrees.HigherSummandRaw.slice_raw_even_degree
#print axioms ICFallDegrees.HigherSummandRaw.slice_raw_odd_degree
#print axioms ICFallDegrees.HigherSummandRaw.chainSlice_chainPolynomial
#print axioms ICFallDegrees.HigherSummandRaw.chainSlice_rawEmbed
#print axioms ICFallDegrees.HigherSummandRaw.normalForm_chainSlice_normalized
#print axioms ICFallDegrees.HigherSummandRaw.expand_normalForm_chainSlice_normalized
#print axioms ICFallDegrees.HigherSummandRaw.inputs_slice
#print axioms ICFallDegrees.HigherSummandRaw.inputs_even_lfd_gt
#print axioms ICFallDegrees.HigherSummandRaw.inputs_odd_lfd_gt
