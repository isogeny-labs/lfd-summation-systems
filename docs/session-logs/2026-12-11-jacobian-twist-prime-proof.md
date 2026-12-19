# LFD-ECC2K130-JACOBIAN — independent partial-factor primality proof for the rational-twist certificate

2026-12-11 UTC. Closes the missing executable P114 primality replay in the immediately preceding corrected two-point conductor certificate. It does not construct a conductor-ell curve, calibrate a kernel, or resolve Jacobian realization.

## Custody and bounded choice

Main c480975d7b83d30c0636dcdfb4b0f159aafed122; default canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; scoped docs/session-logs AGENTS 404. Merged #165/#168/#173 reconciled; sole open Jacobian PR #523 at 8e18ca576d1a507a3128da4a522f42a58fedb352, released ownership; tracking claim daa534c3b34e3230f5e654a3d94b7d9938d9d172. Workspace #432 tracking claim 534fd348d40a734cc23a2d917de59ea06fa9b6a0, AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57; no dedicated KB/atlas MCP in this runtime; knowledge exact-lead search empty, workspace search returned historical jacobian-recovery.md. Existing inventory report confirms no explicit inert-floor candidate; no new geometric label recovered. Use actual immutable factorization from [historical embedding_degrees.json](https://github.com/isogeny-labs/cryptanalysis/blob/268aca02e2194730871194c7845f32643d0e6c05/experiments/ecc2k130-isogeny-class/sweeps/pairing-transfer/embedding_degrees.json), blob 74b9c236512db9f0dd83a03dda9449a920cfccd3, rather than the inaccessible external Pratt file. This is independent replay of a missing prerequisite, not a claim of novelty in the prime itself.

## Exact proof

Let P=19678316408850118605767852657510239 and F=25080806302633585218. The supplied factorization is checked literally:
P-1 = F * 784596642205391, F = 2*3*11*13*131*373*10663*56104109.
The eight factors of F are distinct primes by complete trial division (largest tested factor 56104109, trial bound below 7500). F > P/F, equivalent to F^2>P without overflow. No primality of the 49-bit cofactor is needed.

For each prime q|F the verifier finds an integer a in the fixed interval [2,128] satisfying a^(P-1)=1 mod P and gcd(a^((P-1)/q)-1,P)=1. For any prime divisor s of P, the multiplicative order of a modulo s divides P-1 but not (P-1)/q. Hence q divides s-1 (indeed the full q-adic factor of P-1 divides s-1). This holds for every q|F, so s>=F+1>sqrt(P). A composite integer has a prime factor at most its square root. Thus P is prime, with no reliance on probabilistic tests, complete factorization of P-1 or an inherited primality assertion.

Executed witness transcript (q, a, a^((P-1)/q) mod P):
- 2, 3, 19678316408850118605767852657510238
- 3, 3, 7617279096956706595624347084302554
- 11, 2, 7705598285781368917801930974500061
- 13, 2, 8977353111030182789196670995564794
- 131, 2, 8353505641812876210369304521773670
- 373, 2, 15133316588751159159584822217919861
- 10663, 2, 8409903674658009133968043763249273
- 56104109, 2, 13998739496413713886451555473417442

Matched controls: prime 31, composite 341/561/2047 with adequate factor products, duplicate/composite factor rejection, insufficient partial factor product, omitted decisive factor, changed target, modular multiplication at P-1. All passed. No randomized inputs or timings.

## Execution receipt

[Source](2026-12-11-jacobian-twist-prime-check.rs), commit f7b5f978653f49029deb1e5b1f30079b4c5df7c9, blob b84e4b74a7500c3364464902af88e278939fd7ca. [Pinned workflow](../../.github/workflows/jacobian-twist-prime-proof.yml), dispatch head 13f53d42528229452a771ff6081ada73e9e2045a. GitHub Actions [run 48754862360](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/48754862360), job 149879582033, completed successfully: pin, checker and artifact steps all passed. Commands rustc +1.85.1 --edition=2021 -O, compile/run timeout 120s each, run ulimit -v 524288, job limit 5min. Source blob checked, SHA256 source check passed; artifact 16505720168 service SHA256 b7780eba42275af321ccd48065a1bc874efcdd4952808732aa6cb36a73cba3b4; logs and artifact metadata read, ZIP bytes not independently downloaded. No local Rust/cargo/gh; git ls-remote failed DNS. Connected GitHub and existing bounded hosted receipt pattern used. Initial workflow-name lookup 404 and changed-file API argument error corrected before publication; no failed scientific assertion.

## Disposition and next exact step

The P114 premise of the corrected rational-twist two-point certificate is now independently replayed using exact arithmetic, without assuming the missing Pratt archive. The Hasse uniqueness implication still needs an actual candidate with W of order 263P and independent S of order 263. Neither candidate discovery nor archival geometric line authentication is accomplished; existing controls are only arithmetic. Do not repeat this primality check absent changed inputs. Next recover a concrete trace-opposite twist T with j!=1 and freeze W,S, or authenticate the archived line via its geometric comparison; verify both points, then bind the same K0/Z/section under inherited containment and replay gates. No kernel-field-size impossibility claim; no target dispatch, independent scientific reviewer, aggregate CI, Jacobian verdict or standing change.

## Run report

Model GPT-6.2; exact build, provider session ID, reasoning effort and exposed concurrency cap unknown; no override or delegate interface, peak one coordinator, zero delegates. Run hash rh1-ff81d94ea8f923bf recomputed from frozen run-hash/v1 text with unknown version and thinking. Same-coordinator proof and independent algorithmic replay (not independent human/agent review). Source/head, log and artifact metadata verified. Keep draft, release bounded writer after checkpoint and workspace index.
