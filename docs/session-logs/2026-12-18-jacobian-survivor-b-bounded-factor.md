# LFD-ECC2K130-JACOBIAN — survivor B excluded by coprime norm partition

2026-12-18 UTC. Conditional on inherited polarization/Deligne-module and relative-resultant certificates. Exactly-three-pair degree 11 is closed under those premises; no actual ppav rejection or general Jacobian verdict.

## Preflight and bounded contract

Main c480975d7b83d30c0636dcdfb4b0f159aafed122; canonical main blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01; #165/#168/#173 merged, #523 sole matching open draft, prior head 01464a5841143e0727d875a6dcf1e0d3e3f6052f, review list empty. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; scoped docs/AGENTS and docs/session-logs/AGENTS 404; goal brief source read, not executed. Previous resultant receipt f739f90336a483e5ffb42fc2cde93fefdec287e1 and branch canonical 0d82862ff094f4baa384b69dcd063e974fcbc3e7 read. Research ownership claim 48eb569b0076633cf0b8065cfc54ee599f825686; workspace #432 prior head 17d76a8edcf2bf03a3f19f5bf1d064b3882765e9, main 1c1166fd3a1bad5e3e086aca791dfe57375112e3, ownership claim d4568e281203d763e59195f51c8881e73518f8f2; workspace AGENTS and index read, docs/results/AGENTS 404. KB/knowledge READMEs and exact lead searches returned historical workspace recovery/lead-stack records only, no current dedicated lead-atlas or KB query service. Public search checked standard p-1/ECM method references, e.g. https://docs.magma-maths.org/BasicRings/Integers/factor.html ; no novelty claim for factorization. Local git ls-remote failed DNS, rustc/cargo/gh not on PATH; connected lead-specific branches and bounded hosted receipt. No target dispatch.

Frozen input C from previous receipt; no repeat of A or prior strata. Deterministic p-1 bases 2,3,5, B1=100000, B2=1000000; ECM Suyama sigmas 6..21, B1=20000, stop at first proper divisor. No RNG. Single Rust job, 120s build/run, 512MiB runtime, five-minute job cap. Rust 1.85.1 pinned; GMP FFI uses hosted library recorded below (not separately pinned in workflow). No benchmark or timing comparison.

## Exact obstruction, no prime certification assumption needed

Let F=Q(sqrt(-7)). Inherited q_B=xi_B/b integral and N_K/F(q_B)=C. A fractional witness v satisfying q_B=v*bar(v) would give C=z*bar(z), z=N_K/F(v) in F^*. For each rational prime p inert in F, v_p(C) must be even, including for fractional z. For any positive coprime partition C=d*e with gcd(d,e)=1 and 7 not dividing d, the quadratic character (d/7)=-1 implies at least one inert prime of odd exponent in d: quadratic reciprocity identifies splitting in F with the nonzero quadratic residues modulo 7. Coprimality ensures that its exponent in C is unchanged. Thus a nonresidue coprime factor alone disproves the norm equation, with no complete factorization or primality assumption on d. The condition (C/7)=+1 is insufficient because two coprime nonresidue factors cancel in the aggregate. The repeated-factor control 523^2 demonstrates why coprimality is required.

Executed exact partition:
    C=276770985244720149112285968411882898467780316713339545393722103390230886324273100441890605905927443
    d=141026919731
    e=1962540100660522375373201707782274177591144091393028408891343194490826330478644668270753
    d*e=C, gcd(d,e)=1, d mod 7=5, e mod 7=6, C mod 7=2.
Both d and e are nonresidues. d mod 131=130; d is 38 bits, C is exactly 328 bits (previous report's approximate 327 was not an exact bit count). GMP status d=2, e=1 (probable prime only); no standalone primality certificate for either asserted. The coprime-partition proof is independent of those statuses. Exact product, divisibility, Euclidean gcd, residues and bit lengths were also cross-checked directly from the logged integers using host BigInt evidence validation, not a new experiment. Therefore B cannot be a norm witness; conditional on the archived search completeness and polarization certificates, every exactly-three-pair tuple with d=3..11 is excluded. This does not exclude higher-support witnesses or the target ppav itself.

## Execution receipt

Source commit a4bbbbddeff1f95e8199cb1fb562ad332c720ad5, blob c951825fa4c2cbe8d744dcbbc4f87e6a010752d8; workflow commit dae48e3cb433b678c0a434a8880d391604faad0f, blob af3f6fa4115160b94ed8d719deb06650f5d88912. Run https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50286235005 job 155104787589 success, checkout and source blob verified. Rust 1.85.1 (4eb161250e340c8f48f66e2b929ef4a5bed7c181), GMP libgmp10 and libgmp-dev 2:6.3.0+dfsg-2ubuntu6.1 amd64.
    rustc +1.85.1 --edition=2021 --test -O docs/session-logs/2026-12-18-jacobian-survivor-b-bounded-factor.rs -o "$RUNNER_TEMP/b-factor-check"
    (ulimit -v 524288; timeout 120s "$RUNNER_TEMP/b-factor-check" --test-threads=1 --nocapture)
2 passed, 0 failed, 0 ignored, 0 measured, 0 filtered. Three p-1 bases returned no factor; ECM sigmas 6,7,8 reported no factor or degenerate (not separately classified), sigma 9 returned d. Sigmas 10..21 deliberately not run after success. Matched controls: smooth factor 61 of 5917, prime 101 no proper factor, coprime inert factor 523 versus split 263, repeated 523 not coprime, positive ECM control 103 of 10403. No timeout. Artifact ID 17221697626 digest 79dacabff1b01a5af20a0fcab51c5699bd9347497f660a1324851e77ec176dab matched service and upload log; ZIP contents not inspected.

## Disposition and next obligation

Retire B and the entire exactly-three-pair d=3..11 stratum conditionally; do not factor e further for this obligation. All support >=4 remains open. Next seek a uniform support-independent obstruction to norm <=11 (e.g. norm-character restrictions on the full Fourier tuple, or a rigorous global trace/positivity support bound); if none follows, return to the authenticated polarization-sensitive geometric discriminator instead of treating sparse enumeration as a global norm minimum. Independent review of inherited certificates, aggregate CI, direct target H computation, actual geometric witness and general realization remain open. No standing upgrade.

## Run report

Model GPT-6.2; exact version/effort/provider session/concurrency cap unavailable. Run hash rh1-ff81d94ea8f923bf, same frozen model/version/thinking fields (not independently recomputed this run). No exposed effort override/delegation; one coordinator and one isolated hosted Rust job, zero delegates. Keep both drafts, no merge requested.
