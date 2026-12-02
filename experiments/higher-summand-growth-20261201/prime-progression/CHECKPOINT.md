# Higher-summand growth: pinned Dirichlet instance and ordinate exclusion
     
Lead LFD-HIGHER-SUMMAND-GROWTH only. 2026-12-01. Written proof/statement-fidelity audit; no new kernel verification. Successor to merged PR #187. The new route replaces the elementary prime-factor construction and exact target-abscissa cardinality subproof with two existing polynomial/number-theory library applications. It retains the strict +5 guard, actual raw-grid nonvanishing obligation, and written slope 1/14.

## 1. The pinned library already contains the required prime progression theorem

At the exact Mathlib revision c44e0c8ee63ca166450922a373c7409c5d26b00b (formal/lake-manifest.json), Mathlib/NumberTheory/LSeries/PrimesInAP.lean lines 464–492 defines the following in namespace Nat:

    variable {q : ℕ} [NeZero q] {a : ZMod q}
    theorem forall_exists_prime_gt_and_eq_mod (ha : IsUnit a) (n : ℕ) :
        ∃ p > n, p.Prime ∧ (p : ZMod q) = a

This is the pinned source, not the newer default-branch alias or a claim of independent execution. There is no need to formalize Dirichlet's theorem, nor the previous elementary product-of-small-primes proof, for this application. Retain the latter as an alternate written proof.

For any depth k let N=2^k, q=3N, A0=1+N² (an ordinary natural number; need not be less than q). As N²=4^k, N² ≡ 1 (mod 3). Thus A0≡2 (mod 3), A0≡1 (mod N). In fact A0²-1=N²(N²+2) is divisible by 3N: 3 divides N²+2, so the factorization explicitly contains 3N. Therefore A0²≡1 (mod q). Use the existing Nat.coprime_of_mul_modEq_one A0, followed by ZMod.isUnit_iff_coprime A0 q, to construct the unit hypothesis. No CRT implementation, prime-factor selection, or analytic number-theory proof is required in the study. q≠0 follows from Nat.two_pow_pos.

Apply Nat.forall_exists_prime_gt_and_eq_mod with a=(A0:ZMod q) and the requested lower bound L. Convert its equality using ZMod.natCast_eq_natCast_iff; restrict the resulting Nat.ModEq to N and 3 by Nat.ModEq.of_dvd. Compose with the two congruences for A0. We have 1 ≡ p (mod N), and since 1≤p use (Nat.modEq_iff_dvd' ...).mp to obtain N∣p−1; modulo 3 the equality is p%3=2. This proves the written quantified prime-supply statement for every depth and every L, including arbitrarily large L:
    
    ∀ k L : ℕ, ∃ p > L, p.Prime ∧ 2^k ∣ p-1 ∧ p%3=2.

No primality search or generation-time estimate is inferred. The older GrowthExistence.fermat_factor_dvd only gives a power-of-two divisibility condition and is not a substitute for the second congruence or arbitrary L.

## 2. Avoid the exact target-cardinality proof while retaining the +5 guard

Use exactly the raw universal-degree polynomial from #187:
    
    A(T)=T(T-1)(T+2) ∏_{h∈H^m} S_(m+1)(h,T).
    
Assume the actual fixed-degree recursion has been bound, every factor is nonzero, and every grid factor has degree ≤2^(m−1). Then A≠0 and deg A≤3+N^m·2^(m−1). Take p>3, p≡2 mod 3, N∣p−1 and H the N distinct roots of unity. Let Z=A.roots.toFinset, r=|Z|. By Polynomial.mem_roots and card_roots', 1∈Z and r≤deg A. Form a second polynomial over the same field, in the ordinate Y:
    
    B(Y)=Y ∏_{s∈Z.erase(1)} (Y²+1-s³).
    
Each factor is monic of degree 2, and Y is monic of degree 1; B≠0 and deg B=1+2(r−1)≤2deg A−1. This is a proof device, not an algorithm for expanding a huge product. Removing 1 is legitimate because on E0 the corresponding factor Y² has only the root Y=0; retaining Y preserves the zero set and saves one degree. In particular p>(2N)^m+5 implies p>deg B. If every y in ZMod p were a root, Polynomial.mem_roots and card_le_degree_of_subset_roots applied to Finset.univ would give p≤deg B, contradiction. Select y with B(y)≠0.

Let e=(2p−1)/3 (natural integer; exact since p%3=2), t=(y²+1)^e. Because 3e=2(p−1)+1, ZMod.pow_card_sub_one_eq_one gives t³=y²+1 for nonzero y²+1. For zero input the equality follows separately from e>0. Thus (t,y) is a rational affine point of E0. B(y)≠0 implies y≠0. If t=1 then y²=0, impossible. If t∈Z and t≠1, the corresponding quadratic factor of B evaluates to zero, also impossible. Therefore A(t)≠0, t∉{0,1,−2}, and all S_(m+1)(h,t)≠0. This establishes the same written conditional target-existence statement as #187 without the finite-fiber cardinality, inversion bijection, or a rational-point count. Only one direction of the explicit cube inverse is needed.

Combine with section 1 using L=max(3,2N,(2N)^m+5). This yields p>2N, as required by GrowthMain's p=0 or 2*2^k+1≤p guard. For k≥max(m,14D+10), D≥1, the previous source-slice normalization and no-wrap bounds still apply, provided the canonical recursive specialization and model/FEI hypotheses are established. The choice of target depends on p,k,m. No theorem about all targets or fixed standard curves follows. The alternative target-side preprocessing C_m=4(m−2) is unchanged; do not combine its budget with the zero-cost slice as if both were required. The written lower slope is 1/14; 1/4 is conjectural.

## 3. Controls (producer hand checks, no executed experiments)

- k=2: N=4, q=12, A0=17; 17²−1=288=24·12. The class is 5 mod 12 and satisfies the two congruences. k=3: N=8, q=24, A0=65; 65²−1=4224=176·24, class 17. Thus no parity-dependent choice of a CRT representative is needed.
- Omit the modulus-3 condition and p=13, N=4 meets N∣p−1 but cube is not injective: 1³=3³ mod13. The explicit inverse formula requires p%3=2.
- For a target-exclusion-only toy control p=5, A(T)=T(T−1)(T+2), Z={0,1,3}. B=Y(Y²+1)(Y²−1)=Y^5−Y as a polynomial over F5. It vanishes at every field element despite being nonzero as a polynomial. This checks the necessity of using a strict cardinality-versus-degree inequality; not a growth fixture.
- For p=11 with the same exceptional-factor-only A, y=1 gives B(1)=−2≠0, e=7, t=2^7=7 mod11, and 7³=2 mod11. t avoids {0,1,9}. This checks the ordinate adapter without claiming grid nonvanishing for an omitted grid product.
- If any raw specialized factor is the zero polynomial, A=0 and its roots multiset is defined as empty in Mathlib. Applying the construction blindly would be invalid. Retain A≠0 as an explicit hypothesis and use Polynomial.mem_roots only under it.

## 4. Instance gate / inheritance and next action

Structures: Nat, Nat.ModEq, ZMod, Field, Polynomial, Multiset, Finset. Existing theorem used as stated: Nat.forall_exists_prime_gt_and_eq_mod (arbitrarily large primes); Polynomial.card_le_degree_of_subset_roots and card_roots' (finite field point avoidance); ZMod.pow_card_sub_one_eq_one (construct rational point). Source-fidelity inheritance:
- unit residue: Nat.coprime_of_mul_modEq_one and ZMod.isUnit_iff_coprime, elementary one-line modular identities;
- congruence restriction: ZMod.natCast_eq_natCast_iff, Nat.ModEq.of_dvd, Nat.modEq_iff_dvd';
- Z includes 1: Polynomial.mem_roots, eval product, A≠0;
- B nonzero and degree: existing polynomial multiplication/monic laws, finite product and Finset.erase cardinality;
- field cardinality: ZMod.card and Finset.card_univ, card_le_degree_of_subset_roots;
- t³=y²+1: pow_mul and ZMod.pow_card_sub_one_eq_one, with zero separately;
- target-to-unit: #187 raw ideal comap and UnitInstance.one_mem_of_no_grid_zero; still not kernel-bound;
- source-to-LFD: GrowthSlice.slice_lfd_gt; FEI and actual normalized inputs remain explicit.

The assembly probe is not type-checked. No new Lean declarations were written ahead of the workspace lean-instance-gate. First probe the Dirichlet specialization against pinned Mathlib (import Mathlib.NumberTheory.LSeries.PrimesInAP and Mathlib.Data.Nat.ModEq), then the ordinate exclusion over arbitrary nonzero A with A.eval 1=0. Use lake env lean probe.lean in formal with Lean 4.19.0 and the pinned Mathlib rev, then lake build and #print axioms. The prior determinant and source-normalization probes remain prerequisites for the full endpoint; independent proof review remains open.

## 5. Custody, current sources, validation, and handoff

Live main at tracking creation 7a6f4f16b65c9bc28e0b8f15c6fbf997156de89d; AGENTS.md 16dce767a08cc83c1157f1f9f2465051ba118615, CLAUDE.md 1f4bf62001e214f4724c2d87df2058e98f4c2685, tools/goal_brief.py 3a3e94b050f1960a7ea721aea729f582f8885dfd, ACTIVE pre-tracking 9d5a175ca6edea074634e0854a500a83d1264fc4. Scoped AGENTS paths formal, formal/ICFallDegrees, docs, experiments and experiment root returned 404. Relevant Nov23 session log 7c1fae155f462176ede921e7277fa576b718e96c; shared Dec1 log returned 404. PRs #45, #163, #171, #182 and #187 confirmed merged; #187 bounded writer released in ACTIVE, and current same-lead open search empty at tracking creation. Other open lanes not touched. PR #195 is the dedicated draft tracker, using repository PR/ACTIVE ownership, no foreign Conductor requirement. Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0 and lean-instance-gate 7d3ffa79b65a92cdcbe1df02043a15e426f3b5c4 checked. KB and worker tools not exposed; exact lead search in workspace/knowledge returned no matches, atlas path returned InvalidInputException (not readable). No novelty inference.

Pinned local formal files: GrowthExistence.lean bbdaf4e762748b421c8a9f5c3c7d2151b41a058c, GrowthMain.lean 4e1af514dde84fa53309429ad12a89bc31bce034, GrowthSlice.lean f94bd14b09ed0ba46db331a836e36d279b28e452, formal/lean-toolchain 7aca1d8a939cc24c413eddd793671cdce7070b74, lake-manifest.json 57aacf3b5148a90718f7041e5df22d6fba320b8c, #187 checkpoint 1c9021286bef37494cb58a93f8fb9aac7920c91e. Actual recurrence reference check_identities.py 043b6680f63b8372b7dcc7121513845898bf7d6f was read, not rerun.

Pinned Mathlib evidence paths and Git blob IDs (not kernel receipts): Mathlib/NumberTheory/LSeries/PrimesInAP.lean 2c37aa8e73f38528dd70a405be1aac841510f691; Mathlib/Data/ZMod/Basic.lean b5e25c345f2ada49f51c4dd78d5e2d06ea9e238c; Mathlib/Data/Nat/ModEq.lean f4460f17d209c1e64e3ec5ba51024990b9d26d4d; Mathlib/Algebra/Polynomial/Roots.lean 79c11c4d86676a2e936d97f8f8478cd6b8ccc0cd; Mathlib/FieldTheory/Finite/Basic.lean 6e9a844f1180d9066437f53715b02b966de2dbc5. Source signatures inspected at pinned ref.

Local git ls-remote command failed with DNS resolution error; command -v lean lake elan rustc cargo gh found none of these tools. No Lean/Rust execution, random experiment, paid computation, or independent review. Validation this run is source-signature inspection and producer algebraic controls only. Model GPT-6.2; exact version/effort unknown, not controllable; worker concurrency cap not exposed, peak one coordinator and zero delegated workers. No local worktree; isolated GitHub branch using authenticated connector.

Workspace results-index handoff (written proposal, no promotion): lead LFD-HIGHER-SUMMAND-GROWTH; source PR #195 and this checkpoint; scope prime progression and ordinate-exclusion adapters; status written/conditional, not proved in kernel; verification pending pinned probes, canonical recursion, source unit and FEI/CurveModel, independent review. Shared index not edited; no ownership of shared index acquired. Keep lead active. Publication verified separately at remote PR head; no claim of completion.
