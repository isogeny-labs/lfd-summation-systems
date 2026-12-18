# LFD-ECC2K130-JACOBIAN — exact survivor B relative resultant

2026-12-18 UTC. Bounded deterministic arithmetic iteration, conditional on inherited polarization/Deligne-module certificates. Candidate B remains open; no actual Jacobian or short Hom witness.

## Preflight and contract

Main base c480975d7b83d30c0636dcdfb4b0f159aafed122; #165/#168/#173 merged; #523 sole matching open draft in search, prior head ac3e415d0c40109d4c019ce40a4e2e0430470449; review list empty. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, main canonical 969c27251551f75bcf1c494cf0d72c4b5fc42a01, branch canonical ff7d64f40a53eda36c3c10485da76ca82ec4b4a9, prior fixed-prime and collision receipts read. Scoped docs/AGENTS and docs/session-logs/AGENTS absent (404). Goal brief read via connector, not executed. Released research writer claimed by f64b2aa4bdcb2e777ff6dbff1eac2cf0df8c473f. Workspace #432 draft prior head 4feb60f1dee9186a14b220f98592e23036d3ceb4, base 1c1166fd3a1bad5e3e086aca791dfe57375112e3; workspace AGENTS/ACTIVE/index read, docs/results/AGENTS 404; claim 8222ed16813c133fa9a0fea9d3110f6464d14adf. KB README and exact lead searches across research-kb, knowledge, workspace, crypto-autoresearcher: historical workspace recovery/lead-stack notes only, no current dedicated KB/atlas service exposed. Public search on cyclotomic field norms, no novelty claim. Local git ls-remote DNS failure, no rustc/cargo/gh on PATH; used isolated connected branches and existing hosted bounded receipt convention.

Frozen B=(4,-2,1),(10,0,1),(16,-3,-1), d=11; no repeat of A or closed strata. Compute exact integer relative resultant, remove factors <=10^6 and the inherited ell, report residual without asserting complete factorization; no randomized input. One hosted Rust 1.85.1 job, 120s build/run, 512MiB runtime, five-minute cap. No target dispatch.

## Exact resultant proof

F=Q(alpha), alpha^2+alpha+2=0, beta=-1-alpha, K=F(zeta_131), w=zeta_131^2. Let P(W)=W^8 X_B(W) from the archived Laurent polynomial. In ascending coefficient order its nonzero entries are:
    0: -3-alpha; 3: alpha; 6: -2+alpha; 8: 11;
    10: -3-alpha; 13: -1-alpha; 16: -2+alpha.
The field norm R=Res(Phi_131,P)=N_K/F(xi_B), because N_K/F(w^8)=1. Coefficient conjugation sends P(W) to W^16 P(1/W), hence R is fixed by conjugation (product of primitive roots is 1), so R is an integer. Each absolute conjugate has |xi_B| <=11+2(2 sqrt(8)+sqrt(2))<26, and inherited positivity gives 0<R<26^130<2^650. The degree-130 polynomial is irreducible over F by coprime conductors.

Use 23 distinct trial-division-certified inert primes above 2^29, starting at 1000000007, in the exact quadratic residue field. Their product is >2^667. Euclidean resultant recurrence: for degrees m>=n and nonzero remainder of degree r, Res(A,B)=(-1)^(mn) lc(B)^(m-r) Res(B,A mod B), with zero remainder giving zero and constant base case. CRT reconstructs the unique nonnegative R below the bound with base-2^32 limbs. Eight disjoint prime controls compute the absolute resultant by first multiplying P by its coefficient conjugate over the integers modulo p; the scalar-polynomial resultant equals R^2 modulo p. Matched checks include a signed linear pair, a repeated-root zero, Res(Phi,W)=1 and Res(Phi,W-1)=131; CRT/division control 12345. No floating point or RNG.

## Executed evidence

Source 04cffd323f1a1974485dffd2c4775866012d75a9 blob f16674248fd77d951d0b8f69cb6a99bac8767e1a. Workflow commit 1973125cde6a62c82e79a0ea24d61a7ced56ab0f blob c5a673ff7ae13696e1dd216e2e3c510620484d30. Run https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50276700805 job 155072338892 completed success.
    rustc +1.85.1 --edition=2021 --test -O docs/session-logs/2026-12-18-jacobian-survivor-b-resultant.rs -o "$RUNNER_TEMP/b-resultant-check"
    (ulimit -v 524288; timeout 120s "$RUNNER_TEMP/b-resultant-check" --test-threads=1 --nocapture)
2 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out. All 23 CRT residues replayed; 8 disjoint absolute-resultant checks passed. Result:
    R=1397019007569640384224481955740219842974057832918278710245829141672528676596302489551307745587050403595924458172479154559
    R=131*263*146505763881528721*C
    C=276770985244720149112285968411882898467780316713339545393722103390230886324273100441890605905927443
All three removed factors have exponent exactly one. No other factor <=1000000; all trial primes in that bound covered. C is unfactored, not asserted prime or composite. The raw hex R has leading zero limbs (display only, decimal reconstruction trims them); no numerical interpretation of limb count as a bit-length measurement. Artifact 17216917525 sha256 5c84ac0d63f14caa4667df4343f6cb191aa5749e1457b75fd25b3c1683df435d matches service metadata and upload log; ZIP contents not independently inspected.

## New global norm reduction

Under the archived support-of-b certificate and its positivity, N_K/F(b)=131*263*ell: relative residue degree one at the unique selected inert ell prime and ramified 131 prime, and one at each conjugate selected prime over 263, so each rational factor has exponent one in F. Thus N_K/F(q_B)=C exactly, for q_B=xi_B/b. This agrees with the previous local valuation-one certificate. Since q_B is integral, all remaining rational prime support lies in C. Any norm solution q_B=v*bar(v) gives C=N_K/F(v)*conj(N_K/F(v)), a norm from F/Q even if v is fractional. Therefore any inert rational prime dividing C to odd exponent eliminates B; this aggregate condition requires no local lift. Even aggregate valuations alone are insufficient to conclude individual fixed-prime parity (two odd fixed-prime valuations can cancel). For each prime dividing C, classify its decomposition; where fixed primes are possible, local valuations must still be verified. For relative residue degree f, v_p(C)=f sum of relevant local valuations at an inert p, giving the useful additional restriction that f divides the integer exponent. Conditional on complete rational factorization, this replaces an unbounded prime scan by a finite support list. It does not certify the ideal class allocation or an actual vector.

## Disposition

A remains excluded, B remains a necessary candidate. Next factor C with an explicitly bounded deterministic factorization attempt, retaining residuals and primality proof status, then apply decomposition and parity at each relevant prime. If no obstruction, solve the ideal-class allocation and authenticated H membership. No ppav verdict, no independent scientific review, aggregate CI or target geometry. All higher supports open; general realization open and standing unchanged.

## Run report

Model GPT-6.2; exact served build/version unknown, effort unknown, provider session ID and concurrency cap unavailable. Run hash rh1-ff81d94ea8f923bf over model=gpt-6.2/version=unknown/thinking=unknown, frozen run-hash/v1 serialization. No delegation/effort override exposed; peak one coordinator, one isolated hosted job. Deterministic exact controls only, not a benchmark. No merge requested; keep drafts.
