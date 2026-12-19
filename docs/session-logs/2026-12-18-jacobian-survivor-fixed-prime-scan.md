# LFD-ECC2K130-JACOBIAN — fixed-prime parity scan eliminates survivor A

2026-12-18 UTC. One bounded exact iteration; conditional on the inherited full original-E Hom/polarization certificates. Candidate A is impossible, candidate B remains necessary only. No general Jacobian verdict.

## Preflight and contract

Main base c480975d7b83d30c0636dcdfb4b0f159aafed122; #165/#168/#173 merged; #523 sole matching open draft, prior head 7cdfdc7a9b15bc8a1113ad6c73cfb01d97358a89. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; goal_brief blob 3a3e94b050f1960a7ea721aea729f582f8885dfd read (not executed); scoped docs/AGENTS, docs/session-logs/AGENTS, .github/workflows/AGENTS 404. Main canonical 969c27251551f75bcf1c494cf0d72c4b5fc42a01, branch canonical 982078e0f3001b7da239e3bcf6c4ae2f05811af4; previous collision proof blob 255610f7f5f7f9e6f83aa1d56fffcf9d9d94d9ff and degree-eleven receipt read. Reviews empty. Research ACTIVE released, claimed at a5be7541e263aba5ddddc01a9ae235b6600e3365. Workspace #432 draft prior head b5bec08ec0004d13a5fd850eb823b2d7968e5700, main base 1c1166fd3a1bad5e3e086aca791dfe57375112e3, claim 25661c428aea9da603980ea6d5131b296cf1cb57; workspace AGENTS/ACTIVE/results index read, scoped docs/results AGENTS absent. KB README accessible, exact lead search in research-kb/knowledge/workspace and crypto-autoresearcher returned historical workspace records only; dedicated KB/atlas not exposed, no novelty claim. Public search found Howe's ordinary polarization work https://ewhowe.com/papers/paper03.html, not a target decision. Local git ls-remote DNS failure, rustc/cargo/gh absent from PATH; connected branches and existing hosted receipt convention used.

Fixed contract: scan rational primes p <= 1000000, outside previously certified support of b, for a conjugation-fixed prime of exact odd valuation one. Two frozen tuples (previous receipt), no RNG, no changed frozen target contract. Success means a nonzero mod p^2 certificate at a common root of the candidate and Phi_131, p fixed under conjugation; no hits means bounded negative scan only. Matched controls: no gcd, a simple root with valuation one, and same mod-p root with valuation at least two; the latter must not be rejected on residue alone. One isolated hosted Rust 1.85.1 job, 120s build/run and 512 MiB, five-minute job cap.

## Exact sieve and lift proof

K=Q(alpha,zeta_131), alpha^2+alpha+2=0, w=zeta_131^2. For p not 2,7,131, the extension is unramified. If p splits in Q(alpha), conjugation exchanges the two quadratic primes, so none of its primes in K is conjugation-fixed. If p is inert, the Frobenius in Gal(K/Q)=C2 x C130 is (nontrivial,p mod 131). It contains complex conjugation (nontrivial,-1) in its cyclic decomposition group exactly when ord_131(p) is even: then its half is odd. The possible orders are 2,10,26,130, giving relative residue degrees f=1,5,13,65 over F_(p^2). For f=65, neither nonzero polynomial of degree at most 16 can vanish on a primitive 131st root. For p=2 the quadratic splits; for 7 the cyclotomic order is 65 (7^5=39, 7^13=61, 7^26=53, 7^65=1 mod131), so conjugation is not in the cyclotomic decomposition group. The ramified 131 condition was already checked. No claim about primes above the scan limit.

For each eligible p, compute monic h=gcd(P, Phi_131) over F_(p^2), P=W^m X(W) with m=5 or 8, coefficients in Z[alpha]. When h is nonconstant, all its roots are simple roots of Phi_131. Work in A=(Z/p^2)[alpha,W]/(alpha^2+alpha+2,h_lift), h_lift the monic coefficientwise lift. Its factors are unramified local rings since h is squarefree mod p. The residue x=W satisfies x^131=1 mod p; set y=x-(x^131-1)x/131 mod p^2. Then y^131=1 mod p^2 by Taylor, and y reduces to x. Evaluation P(y) is zero mod p by gcd. If P(y) is nonzero mod p^2, at least one factor has exact valuation one; if zero, all valuations are >=2, which alone does not resolve parity. The unit W^m does not change valuations. All calculations use canonical residue pairs, exact i128 (p^2<=10^12; coefficient products far below i128 max), no floating-point decisions. The test does not require a full ideal factorization.

## Executed receipt and obstruction

Source commit f68db50cbeea20e3b2c3f44d11fa7993bd593756, blob 83b64e67303ce193e0b3b76b0d162ce7b457aeb1. Workflow/execution commit 457f7232d640de5b009708ebc4768846c3b16087, workflow blob 172a3f895f5c146ade75e469c37bb8586d5ecccd. Hosted run https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50267668962 job 155041698395 succeeded. Commands:

    rustc +1.85.1 --edition=2021 --test -O docs/session-logs/2026-12-18-jacobian-survivor-fixed-prime-scan.rs -o "$RUNNER_TEMP/fixed-prime-check"
    (ulimit -v 524288; timeout 120s "$RUNNER_TEMP/fixed-prime-check" --test-threads=1 --nocapture)

Log:
    test bounded_scan ... hit candidate=0 p=523 ord=2 gcd=[(87, 214), (1, 0)] eval_mod_p2=[(127612, 207631)] exact_v1_some=true
    limit=1000000 eligible=[299, 1198, 3693] hits=[1, 0] exact_v1_prime_counts=[1, 0]
    test matched_lift_controls ... ok
    test result: ok. 2 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.61s

5190 eligible rational primes, both candidates tested, no censors. Artifact 17214135821, sha256 d6a308511408f16285bf285554201d723f659ee6d71a669240d1e8b0739653a7 matches service metadata and upload log; ZIP not independently inspected. Source blob pin verified by workflow.

At p=523 (prime by trial divisors <=22), p=-1 mod131 and p=5 mod7 so (-7/p)=-1. Thus the degree-one h=W+87+214 alpha over F_(523^2) specifies a unique prime of K fixed by conjugation. The lifted polynomial value is 523*(244+397 alpha) modulo 523^2; both coefficients are nonzero mod523, so v_P(xi_A)=1 exactly. This prime is outside the inherited support of b (131,263,ell), hence v_P(q_A)=1. A norm v*bar(v) has even valuation at every conjugation-fixed prime, even for fractional v. Contradiction. A is excluded without class-group computation or a direct H search. B has no hit at any of the 5190 eligible rational primes <=1e6; this neither proves B is a norm nor checks its ideal class. The scan rejects no other support stratum. Local valuation data at prior collision support remain unchanged.

## Disposition and next iteration

Exactly-three-pair d=11 now has one necessary survivor B (4,-2,1),(10,0,1),(16,-3,-1); higher supports remain open. Next compute exact resultant N_K/Q(W^8 X_B(W)) via a bounded integer resultant/norm certificate and factor it (record incomplete factorization explicitly); use decomposition and local lifting on its remaining factors, then class allocation [M]=[P] and explicit authenticated H membership if retained. No actual short vector or target ppav rejection. General genus-130 Jacobian realization remains open. Standing and frozen target gates unchanged.

## Run report

GPT-6.2; exact served build, thinking level, run hash, session and concurrency cap unknown/not exposed. No delegation/effort overrides; peak one coordinator and one hosted job. Deterministic exact computation, no seed manifest required. No independent scientific review, aggregate CI, target dispatch or direct H computation. No merge requested; both drafts remain open.
