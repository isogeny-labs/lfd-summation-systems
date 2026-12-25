# Jacobian lead — relative class number via two small integer resultants

2026-12-16 UTC. Written arithmetic certificate, conditional on the inherited CM field, unit-signature and norm-image certificates. Completes the reduction of the outstanding h0 in the polarized-order count to two explicit degree-65 determinants; no numerical determinant evaluation or Jacobian recognition is claimed.

## Sources and ownership

Live main AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; canonical main blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01. #165/#168/#173 merged. #523 open draft head 2864137641ce239c0239e4aeb57945fd2914ce74, ownership-only commit 12ef8269f043231c2ad94dba8be916fe593750cd; workspace #432 open draft prior head d4f67e62c78fcb0daa6cd9c2fbec0cef0c856708, ownership commit 5d9c81c99d28f9aca9c4ac3695309fb249d41535. Stale active markers #474 and #436 and predecessor #461 all verified merged; search returned no newer dedicated open Jacobian lead PR. Scoped docs and session-log AGENTS returned 404. Previous proof blob 8fd5d411d1bd8c76fdca995f30741e9a00b1c913; canonical draft blob 5c2829445f6b64eaf4db79ec26ce02b6ecc22528. Knowledge README blob 4940005baa03a770032dbb82d131a17548a83831 fetched. Dedicated KB service not exposed, attempted workspace docs/lead-atlas.md 404; live search found workspace survey docs/notes/ic-lead-stack-rank-20261212/inputs/survey_atlas_knowledge.md.txt documenting vault ciphertext, not direct atlas access or evidence of novelty.

External theorem checked visually: Jacinto and Williams, An introduction to p-adic L-functions, Appendix A Proposition A.2, printed p.62, https://warwick.ac.uk/fac/sci/maths/people/staff/cwilliams/lecturenotes/lecture_notes_part_i.pdf#page=62. The formula is the standard analytic relative class-number formula for abelian CM fields using primitive odd characters, not a new general theorem.

## 1. Identify the exact missing invariant

Write K=Q(zeta_131,sqrt(-7)), F=K^+, h_K=|Cl(K)|, h_F=|Cl(F)|. The inherited narrow Artin norm-image equality for the everywhere finite-unramified quadratic K/F gives |im N|=h_F^+/2. The rank-129 unit signature in degree 130 gives h_F^+/h_F=2. Thus h0=h_K/(h_F^+/2)=h_K/h_F, the ordinary relative class number. With inherited Hasse unit index Q_K=2 and w_K=262, the class number formula is h0=524 times the product of -B_(1,chi)/2 over all 130 odd primitive characters. Here B_(1,chi)=(1/f_chi) sum_{a=1}^{f_chi} a chi(a); using an imprimitive modulus without its Euler correction is NOT valid.

## 2. Explicit signed-cyclic and cyclic polynomials

Let m=65, a_i be the least positive residue of 2^i mod 131, for 0<=i<m. The element 2 is primitive: 2^65=-1 by the quadratic character of 2 at 131, 2^26=53, 2^10=107 modulo 131; these exclude all proper maximal divisor orders. The a_i and 131-a_i partition the nonzero residues. Let psi be the quadratic character mod 7 with table (0,1,1,-1,1,-1,-1) on residues 0,...,6. Set

    A(X)=sum_(i=0)^64 (2a_i-131) X^i,
    T(X)=sum_(i=0)^64 b[a_i mod 7] X^i,
    b=(1,-1,0,0,-1,1,0).

The 65 odd characters of conductor 131 are indexed by z=chi(2), z^65=-1. Pairing a and 131-a shows B_(1,chi)=A(z)/131.

The other 65 odd characters have the form psi*chi with chi even modulo 131, z^65=1. For nontrivial chi their conductor is 917. Sum over the seven representatives a+131k for each nonzero residue a mod 131. The coefficient of a vanishes since sum psi(a+131k)=0. Hence their primitive Bernoulli value is (1/7) sum_(a=1)^130 chi(a) sum_(k=0)^6 k psi(a+131k). The inner weighted sum divided by 7 is exactly b[a mod 7], since 131=5 mod 7. Reflection x -> 917-x preserves the weighted character sum for paired a,131-a (psi odd and zero total), so B_(1,psi*chi)=2T(z).

EXCEPTION: z=1 corresponds to psi alone, conductor 7. Directly B_(1,psi)=(1+2-3+4-5-6)/7=-1. The imprimitive conductor-917 expression would yield 2T(1)=-2. Indeed there are 36 positive, 38 negative entries of b on the 130 residues; pairing gives 18 positive, 19 negative, 28 zero coefficients of T, hence T(1)=-1. The Euler factor is 1-psi(131)=2. Correcting the trivial even-character factor multiplies the product by 1/2. A negative control omitting this correction yields exactly twice h0.

## 3. Exact resultants and count

Let D_A=Res(X^65+1,A) and D_T=Res(X^65-1,T), with monic first polynomial and the convention Res(f,g)=product g(z) over roots of f. Each is the integer determinant of multiplication by its polynomial on the degree-65 quotient, in basis 1,X,...,X^64; no complex approximation or choice of character embeddings is needed. The two sets of 65 minus signs cancel. Substitution in the class-number formula gives

    h0 = D_A D_T / 262^64.

Both determinants are negative: each has conjugate-pair factors positive, its single real factor is nonzero, D_T sign from T(1)=-1; D_A sign follows from positivity of the cyclotomic relative class-number formula. The exact expression is positive integral under the inherited premises. Equivalently h0=h^-(Q(zeta_131))*(-D_T) using the classical prime-conductor case. No independent evaluation of h0 or h_F is needed to express the class-wide count exactly, but a decimal integer still requires evaluation. In particular the earlier count becomes
    N_ppav = (D_A D_T / 262^64) * (ell+1)/131 * 263^65 * (ell+2)^64
where ell=146505763881528721. This is not a Jacobian count or geometric nonexistence criterion.

## 4. Bounded exact evaluation and matched controls

In the monomial basis, the A multiplication matrix is negacyclic and the T multiplication matrix cyclic. Each row of the former is a signed permutation of A's coefficients, whose squared norm is the sum of squares of odd integers 1,...,129: 65*(4*65^2-1)/3=366145<2^20. Each row of the latter has squared norm 37<2^6. Hadamard gives |D_A|<2^650 and |D_T|<2^195. Signed CRT reconstruction with modulus >2^651 and >2^196 respectively is uniquely sufficient; use independently checked distinct prime moduli, modular Gaussian determinants with zero-pivot handling, and held-out prime checks. Alternatively use exact fraction-free Bareiss with row pivots and division remainder checks. These are proposed deterministic evaluation steps, not dispatched code or measured performance. No seeds needed for exhaustive deterministic evaluation; freeze input polynomial coefficients and explicit primes/toolchain before running.

Written matched controls: the direct seven-residue weighted sums for 131 mod 7=5 are (7,-7,0,0,-7,7,0), giving exactly the b table. For the cyclotomic p=5 control with primitive 2, A=-3-X, Res(X^2+1,A)=10 and Q=1,w=10 yield h^-=1. The p=3, conductor-21 compositum control with primitive 2 gives A=-1, T=-1 (weighted sum for a=1 is -7); the primitive psi value -1 vs imprimitive -2 again differs by two, and the determinant expression before specializing Q yields h^-=Q/2. This is an algebraic normalization check, not a claim of a new computed class number. A wraparound check in degree 2: multiplication by c+dX modulo X^2+1 has determinant c^2+d^2, whereas modulo X^2-1 it has determinant c^2-d^2. Swapping signs fails this control. A direct 130-residue Bernoulli coefficient sum, separate primitive-character check, and independently implemented determinant reconstruction remain next executable controls.

## Limits and next obligation

Same-coordinator written proof and hand controls only; no scientific Rust, independent scientific reviewer, aggregate CI, actual target geometry or target dispatch. Local git ls-remote returned exit 128 (Could not resolve host: github.com), rustc and cargo absent from PATH; connected branch API used as authorized. Model GPT-6.2, exact served build/effort/provider session ID/concurrency cap not exposed; no delegation or reasoning override interface discovered, one coordinator, zero delegates or hosted jobs. Run hash not recomputed. Chose an outstanding arithmetic normalization certificate over a new marginal geometric counting refinement. General genus-130 Jacobian realization remains open. Next execute the small exact determinant certificate with pinned Rust and held-out checks, then prioritize polarization-sensitive geometry; independent review of inherited assumptions remains mandatory. No merge requested.
