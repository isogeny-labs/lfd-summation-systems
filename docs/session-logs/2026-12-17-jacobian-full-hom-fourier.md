# LFD-ECC2K130-JACOBIAN — full Hom lattice Fourier and ideal certificate

2026-12-17 UTC. Written target-specific extension of the immediately preceding original-column certificate. No short witness, minimum certificate, Jacobian verdict or target execution.

## Source and custody

Live main 848a4f55784e2dbe9d17d2a204ad74d25f170535, root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404. #165/#168/#173 closed merged, #523 sole matching open draft, head 25f64c6a012e6f4f2f410dd33d85a05c0d089292 before ACTIVE-only claim 94cc4d1fde6ffa10e5052a8f96ea38c1cfe9081e, reviews empty. Previous proof blob 6d87ab791846b320f05b1ab99f65230dd1ff28c5; canonical 28f357aa9a2ebaed91e1d0c6844cb01f49fa751e. Read explicit ppav note 16616e3bf70a845d61181a3d767974508a556741, JSON 8b81c7415eafe7dc98d05ba4b84bd616a13b5333, full-lattice report 8f00d42adeb394b0234e8682bfcae2bb9974dc7a and protocol 3cd989a6d5e192980bb220a9e5be21ebd9e2fd31. Existing LLL experiments had timeouts and later reduced-basis minimum 1163, not an actual minimum. Do not rerun the frozen capped protocol or confuse the degree-58 existence bound with a witness.

This run freshly downloaded artifact 15900367453 of run 47448133305, 238138 bytes, service expiry 2027-03-04. Executed locally: sha256sum /mnt/data/github-actions-artifact-15900367453.zip = abbad4d96e3d0b97a66dd6ddff325cb0a996019ab89a11e9c02f0f0076a62fb9 (matches service and previous receipt); unzip -t passed; unzip -p [ZIP] exact-h-v2-matrix.txt | sha256sum = e01ecb571710b79dff8ee11033ad5c3218b5aaebe0b24c3131ed4b3655f6a452; same command for exact-h-v2-principal.txt = 4ab7dd31504657e5ad4f180a96dbd9e5838d4cfaeb9c7fe7fccde26b988b94a4. This recovers and verifies the actual archived bytes, not a new arithmetic reconstruction or permanent Git archive.

Workspace #432 open draft 4bc1604906f4b9fec3c6744d67545e6ce64f28dd before claim 3c5dc99cc85f64333705a1a84bd9ce72e0a28bce, main 354a056b4c5221a75ef4ebe56b7838d23e2f80c3, AGENTS and current index read. Exact lead GitHub searches in research-kb and crypto-autoresearcher empty; research-kb README confirms live data git-ignored; lead-atlas README 404; dedicated services not exposed. Public prior-art search for Hermitian lattices and elliptic maps performed (Robert et al. algebraic obstruction paper search excerpt, https://www.math.u-bordeaux.fr/~damienrobert/pro/publications/articles/algebraic_obstruction.pdf); no new theorem relies on it.

## 1. Extend the Fourier certificate to the full original-E geometric Hom lattice

Retain F0=Q(alpha), R=Z[alpha], alpha^2+alpha+2=0, K=F0(z), z=zeta_131, O=R[z], L=K^+, b=(2-z-z^-1)u*m and h(v,w)=Tr_(K/F0)(b*bar(v)*w)/131. The inherited full-lattice calculation determines Hom(E,B) over F_(2^131), hence geometrically by the prior Hom descent, as T=O+Z*w/263 (w is the normalized archived kernel lift). At 263 the selected split collision residue is a copy of F_263; the archived idempotent selects just this prime P, not its conjugate Pbar. The preimage of that residue line under O -> O/263O is precisely 263*P^(-1): multiplication by 263 imposes valuation >=1 at all primes above 263 except P, and >=0 at P (unramified, residue degree one). Therefore T=P^(-1), as an O-fractional ideal. At ell the selected rational line is not R-stable, so contributes no extra original-E homomorphisms; the archived coordinate gcd 263 provides the independent module check. This identification is conditional on those inherited Deligne and kernel certificates, not a newly executed local gcd.

The h-form on T is the restriction of the actual principal polarization via the Rosati adjoint of geometric Hom maps, so h(T,T) lies in R and h(v,v) is the elliptic degree. Since T is O-stable, every z^j*v lies in T. Thus the earlier cyclic Gram identities hold verbatim on T: g_j=h(v,z^j*v), g_0=d, conjugate symmetry, zero row sum, strict Cauchy-Schwarz and xi=sum_j g_j*z^(-j)=b*v*bar(v). In particular the same 65 coefficient-pair search and |B_j|<=8 for d<=11 cover the ENTIRE original-E Hom lattice. No denominator expansion of the 130-by-130 matrix is needed for the Fourier representation. This does not cover different elliptic source conductors.

## 2. Correct split-prime test and ideal-class allocation

The previous integral-column filter is not valid unchanged on T. Put q=xi/b. The necessary and sufficient condition, conditional on the inherited positive-unit norm surjectivity, is:

* xi totally positive and conjugate-real, with its exact inverse Fourier tuple; define the fractional ideal Q=(q).
* M0=Q*P*Pbar must be integral. Factor M0. At fixed primes its valuation must be even. At exchanged pairs the equal valuation e allows the e+1 usual allocations.
* Find an INTEGRAL ideal M with M*bar(M)=M0 and [M]=[P] in Cl(O), not necessarily principal.
* Then M*P^(-1) is principal, choose generator v. Since M integral, v lies in P^(-1). Its norm has ideal Q. The residual q/(v*bar(v)) is a totally positive unit and can be absorbed by an actual CM unit under the inherited signature premise. Conversely every v in T defines M=(v)*P integral of class [P] and gives this exact factorization. Without the unit premise, retain the residual norm equation.

No assumption that P itself is principal is made. In particular the split collision primes no longer require xi=0 mod P or Pbar. Their valuations can be zero: locally v_P(v)=-1 and v_Pbar(v)=0 give v_P(q)=v_Pbar(q)=-1, and b has valuation one at both. More generally, the integrality of M0 is equivalent to nonnegative xi valuations at the two split primes, odd positive valuations at P_131 and P_ell as required by the even tests, and the usual integrality/parity conditions elsewhere. In the integrality test alone at P_131 and P_ell require >=1; odd parity is a separate requirement. The two surviving collision tests at the single inert ell prime and at 131 are unchanged; neither a modular zero nor a derivative zero alone proves the odd valuation.

The previous all-real and one-pair impossibility proofs use only the odd P_131 valuation and positivity, so extend to T without change. The 263-residue rejection from the previous original-column search must be disabled in a full-Hom search, or it can discard legitimate maps. The ideal-class equation distinguishes the two selected split primes if their classes differ; do not identify them merely by their norm.

## 3. Norm bound and exact witness checks

Norm_K(M)=263*Norm_K(v)=263*Norm_L(q), by multiplicativity of ideal norm and residue degree one. From the inherited Norm_L(b)=131*263*ell and Fourier AM-GM on the 130 positive eigenvalues summing to 131*d, obtain

    Norm_K(M) <= (131*d/130)^130 / (131*ell).

This is an exact finite bound for the integral ideal search, not a practical search guarantee. It also explains why a fixed integral-column bound cannot simply be applied to fractional vectors without the index factor.

To verify a candidate v=n/263 in T, require n in O, n mod 263 in the archived selected F_263 line, and exact direct n^*H*n = d*263^2. Accept a witness only after comparing the original H bytes to the recovered digest and the full-lattice membership. No requirement of target subgroup action is added to the geometric obstruction. No actual v found in this iteration.

## 4. Matched deductive controls

For R=Z[alpha] alone, choose split 2=(alpha)*(bar(alpha)), P=(alpha), T=P^(-1), b=2 and h(v,w)=2*bar(v)*w. v=1/alpha gives q=1/2, xi=1, degree 1, M=(v)P=R, M0=R. The old q-integrality and two collision-zero requirements both reject this genuine fractional vector, while the modified test accepts it and class [P]=1. The same q=1/4 yields M0=(1/2) nonintegral and is correctly rejected. For the class condition, M principal with nonprincipal P cannot yield principal M*P^(-1); if M=P then M*P^(-1)=O, even when M is nonprincipal. These are written exact controls and not an assertion about the actual class of P. The previous real sparse positive xi control retains its even P_131 rejection; the nonreal single pair remains rejected by positivity. No new Rust execution or independent referee.

## Open threads / Run report

Next: freeze a deterministic sparse Fourier support stratum (e.g. two pairs only, with exact coefficient/row-sum and inert-ell zero tests, not the now-invalid split-263 tests), or use the already preconditioned full-lattice Gram and an explicitly admitted bounded exact enumeration. The archived protocol forbids further retries of its timed-out LLL arms; any new experiment needs a new bounded contract and Rust. Keep all censors and verify any surviving candidate with the original exact H and fractional membership. No absence result or practical runtime claim; full realization and independent review open. If the discriminator proves automatic, retire it and return to the actual calibrated theta construction under unchanged gates.

Model GPT-6.2, exact build/effort/session/cap unknown, no exposed delegation or override; peak one coordinator, zero delegates/hosted jobs. Run hash not recomputed. Local git ls-remote returned DNS failure, rustc/cargo/gh absent on PATH; isolated connected branches used. Deterministic written proof and artifact integrity checks only, no random seeds or new scientific execution, independent review, aggregate CI or dispatch. No merge requested, keep draft.
