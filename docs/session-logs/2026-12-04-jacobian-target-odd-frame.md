# LFD-ECC2K130-JACOBIAN — canonical symmetric bundle and odd orthogonal frame on the target

2026-12-04. Conditional written algebraic construction for the fixed-form family, not a computed theta section, Jacobian verdict, or efficient evaluation claim.

## Preflight

Main PR base 7702125b435df2dfbe67700a894fd2d6e256644c; live main canonical blob 5b27e8c94a6c7d469b8749ba055ec3503c13f382; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, main ACTIVE 132a05e8cd8698548ba99d2c777860b42cb17f48, goal_brief retrieved. Scoped docs and docs/session-logs AGENTS 404. #165/#168/#173 merged; search identified #399 as only open matching lead, draft head e20251cae087b2ce048dd7dd990e53769c9f7e90, prior bounded writer released. Ownership claim b170cb84854da1db6ceaeaf441e2bb9839998c28. Read rank scope audit adc67c1445cb958d38840898b984b5c8bc46154b; explicit ppav 16616e3bf70a845d61181a3d767974508a556741; codifferent 4d823e8cbe723461b14acdcd200924e55884f4af; CM orientation 8e58b6f2176536ea8a15242bc1983be867073ffc; quadratic saturation 52ed9a7aafaff30f67b72ea817e06048af93543a; recovered intrinsic-theta 3b944b910d9f0f6b58fc1d317c41388d0352176e, factorized-certificate 359527ba702e746e7e0804adcb06804b6c24e37c and theta-control 34512a8e27ed1cebfa3abb7918e1cff0378e9474. Workspace #356 open draft 12bb1f1a370d41cd58a117361cb68546e667395b, root AGENTS read, index blob 543d4fb169d3e323507e11011fc320ddca698e31. Research-KB README 5fe9157330e77dd0cecf18aa7a2b8a2b2d8e761f retrieved: live catalog is not in Git. Exact lead search there empty. Router identifies crypto-autoresearcher as atlas source; direct Jacobian search returns related historical notes but not a verified matching atlas record. No live KB service or exhaustive novelty claim.

## 1. An elliptic bundle with functorial pullback

Let E/F2 be the archived curve y^2+xy=x^3+1 and P=(0,1) its unique nonzero geometric 2-torsion point. Put M=O_E(P), not O_E(O). For every endomorphism c of E, including zero,

    c^* M ≅ M^(deg c),

where deg 0 is interpreted as zero for this line-bundle formula.

Proof over the algebraic closure: divisors of the same degree on an elliptic curve are equivalent iff their sums in the elliptic group agree. For a nonzero separable c of odd degree d, c(P)=P (the kernel has odd order), and c^*[P] is P+ker(c) as a coset, whose sum is dP=P. For a separable c of even degree d=2^k m, k>=1, the 2-primary subgroup of its kernel is cyclic of order 2^k, by ordinarity. On E[2^infinity](kbar) ≅ Q_2/Z_2 the action is multiplication by a 2-adic unit times 2^k. Choose a lift R of P of order 2^(k+1) within this group. Then dR=P, and the sum of the kernel elements is its unique nonzero 2-torsion P (pair inverse elements); hence the sum of the preimage coset is zero=dP. For inseparable c the inseparable multiplicity is a positive power of 2; the geometric fiber over P is inversion-stable, so its unweighted sum is 2-torsion. Multiplication by that even multiplicity gives zero=dP. The constant zero morphism pulls M back to a trivial line bundle. All equality claims are in Pic, not chosen rational trivializations. Over the finite field these isomorphism classes descend (base change on Pic is injective by Hilbert 90).

Matched negative: using L=O_E(O), separable Verschiebung has degree 2 and ker(V)={O,P}, so V^* L=L^2 tensor O_E(P-O), not L^2. The recovered n=3 control has corrected diagonal factors L^3 delta and L^15 delta, exactly M^3 and M^15, where delta=O_E(P-O). This is a check of the formula, not a new replay.

## 2. Exact functorial Pic representative of any Hermitian form

Write R=Z[alpha], alpha^2+alpha+2=0, conjugation alpha↔beta, the archived geometric endomorphism ring of E. Use product principal polarization and Hermitian conventions H=(h_ij), h_ji=bar(h_ij), integer h_ii. In split E^g define

    N_H = tensor_i pr_i^*M^(h_ii)
          tensor_{i<j} [(pr_i+h_ij pr_j)^*M
                         tensor pr_i^*M^(-1)
                         tensor pr_j^*M^(-deg h_ij)].

Here a zero offdiagonal contributes a trivial bundle. Negative tensor powers are duals. This has Hermitian class H: the cross term is the pullback by row (1,h_ij) minus its two diagonal contributions. Each axis restriction is M^(h_ii), and N_H is symmetric. For any column v of R^g, the elliptic pullback v^*N_H is exactly M^(v^* H v): apply section 1 to every linear endomorphism and expand the degree/norm identity. In particular for any matrix T of compatible dimensions,

    T^* N_H ≅ N_(T^* H T).

Both sides have the same NS class and axis restrictions by the column identity; their difference lies in Pic^0(E^g), detected by the axis restrictions. This proof does not confuse a Hermitian class with a specified Pic representative or assert a chosen compatible cocycle.

Apply to the actual trace kernel A, split over F_(2^131) with consecutive-difference coordinates. The archived form Omega0 times mult_(u*m) corresponds to H=G times that R-linear multiplication in the split basis, by the product Rosati convention. Its class is positive, integral, and det H=a=263*146505763881528721, odd (det Omega=(det H)^2). The cyclic twist preserves H by rationality of the polarization, so the functorial Pic representative is invariant under the semilinear descent action and descends by finite-field Brauer vanishing. Its symmetric rational class is unique: A(F2) has odd order, so A^vee(F2)[2]=0 (dual is isogenous). The same holds for each principal quotient B of the fixed-form family. A rational polarization has a rational bundle representative by Lang and Brauer vanishing; twisting by a unique rational Pic^0 class to make it symmetric uses bijectivity of multiplication by 2 there. Thus if phi:A→B is any archived fixed-form principal quotient, the unique symmetric rational theta bundle on B pulls back to this SAME N_H on A. This identifies the bundle across all line choices, not their descent linearizations or sections.

## 3. Odd orthogonal frame exists without a characteristic-two tangent loss

There is an integral matrix T over R giving an odd-degree isogeny of split E^g such that T^* H T=diag(d_1,...,d_g), all d_i positive odd integers. Constructive proof:

R/2R ≅ F2×F2 since alpha polynomial reduces to x(x+1); conjugation swaps the factors. Let H_+,H_- be its components, H_-=H_+^t. Since det H odd, H_+ invertible. Choose T0 reducing to (I,(H_+^t)^-1) using entrywise CRT lifts (alpha,beta reduce to complementary idempotents). Then T0^* H T0 ≡ I mod 2; T0 has determinant a unit mod 2, so is an odd-degree isogeny, not necessarily a unimodular basis change. This is a finite algebra recipe; the 130x130 target matrix and lift have not been computed here.

Now for a positive Hermitian matrix congruent to I mod 2, pivot d=h_11 is positive odd; retain e_1 and replace every other column e_j by d e_j-h_1j e_1. The new offdiagonal entries in row/column one vanish and the remaining block is d^2 H_rest-d h^* h, with h the first row off the diagonal. It remains positive and congruent to I mod 2. The triangular change has determinant d^(g-1), odd. Repeat on the remaining block to obtain the claimed frame. Degree of an R-matrix is Norm_R/Q(det T), since on a prime-to-2 Tate module the determinant is the quadratic norm; equivalently via its characteristic polynomial in the rational representation. Hence all changes are separable (indeed etale), and translation-trivialized cotangent transport uses invertible differentials, unlike the connected E8 frame. No bound on the sizes of the diagonal integers or the resulting degree is asserted. In particular this proof is NOT an efficient diagonalization or a guarantee of a tractable projector.

Matched written controls: the product H=I admits T=I; a 2x2 positive H=[[2,1],[1,2]] has odd determinant 3 but even leading pivot, demonstrating the necessity of mod-2 preprocessing instead of assuming original pivots odd. For it H_+ is the permutation matrix exchanging the axes, so the CRT preprocessing gives identity modulo 2. A singular mod-2 matrix (e.g. diag(2,1)) cannot be repaired by an odd determinant congruence; this is the correct boundary of the argument. This is not the E8 even-frame construction.

## 4. Exact product-bundle model and remaining representation gap

By section 2, T^*N_H is the external tensor product of O_E(d_i P). The ordinary Riemann-Roch spaces of degree d_i have dimension d_i and their tensor product has dimension product_i d_i. The composite of T with phi after splitting is an odd etale isogeny to B; since the pullback is of a principal theta, its degree is exactly product_i d_i, in agreement with det(T^*HT)=Norm(det T)*a. The one-dimensional invariant section for the actual kernel exists by descent, but its explicit canonical lifts/translation multipliers, choice of a nonzero projected seed, compact evaluation, and arithmetic descent have not been supplied. Field splitting size is not a lower bound on evaluation. No claim of new curve, obstruction, rational shift exclusion or target theta values. The corrected component exchange and separate normal spans from the latest rank audit remain required. In particular do not infer a Jacobian from the existence of this bundle or from its external product pullback.

Next: materialize or obtain a source-bound representation of H modulo 2, certify the CRT frame action, then choose a size-controlled odd orthogonalization (the naive recursion can inflate degrees). Specify the line-bundle trivializations and quotient linearizations separately for the actual fixed-form choices. Review the argument independently before any scientific promotion. No frozen experiment changed.

## Run report

GPT-6.2; exact build/effort/provider session/concurrency cap unknown, no exposed effort or delegation controls, peak one coordinator and zero delegates. Actual checks: written elliptic Pic divisor sum for odd/even separable and inseparable maps, cross-effect and axis restrictions, CRT Hermitian congruence, integral Schur elimination, determinant/degree identities and matched failure controls. No new Rust, CI, randomness, timing, paid compute, independent reviewer, or full target matrix extraction. No new computational artifact or benchmark. Lead-specific remote branch reused with ownership checkpoint. General genus-130 realization remains open; keep draft and release bounded writer after publication.
