# LFD-ECC2K130-JACOBIAN — tighter sixth-moment minorant and isolated overlay

2026-12-24 UTC. Conditional written proof and uncompiled, unexecuted Rust overlay, not a new support count or general Jacobian verdict.

## Custody and preflight

Main b071f987cd338c90c9c701252dc6d975cdb9532a, canonical main blob 2d227a130c9ef81da13cd161a0bcf926fd242adc, root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd. Scoped docs and session-logs AGENTS returned 404. #165/#168/#173 merged; #700 review-held; #709 open draft at 5aa64b6be95d65874e02e750fba6edd9338b3d4f, unique compatible same-lead draft. ACTIVE released marker verified and tracking-only claim e6acf019d47b2f3ee097584dff424408d186aca5. Workspace #876 open draft at 11290591d6b879f4da94a2cf341a81a12977440b. Dedicated KB/atlas tools absent; exact-lead connected search across research-kb, crypto-autoresearcher and knowledge returned no hits. Live workspace lead-distillery README blob 948815f629657e8ed8a451192702aab3893fda1a says canonical atlas was vault ciphertext and not ingested; no claim of completeness or novelty. Public search found genus-two and hyperelliptic obstruction literature, not an applicable general obstruction. Local git ls-remote returned DNS failure exit128; rustc/cargo/gh absent on PATH. Existing isolated remote branch used.

V3 run 51576308242 job 159407061196 still queued with no artifacts; seven workflow-pinned source blobs and unchanged original panel blob d3a96d9501a912e03956893d4886054c53c12729 verified. No duplicate or new execution dispatch. Original CSV 4ce349341310fc08bf00005c9bec0467d08f6307, sixth-moment proof 497a2a56ac378f71b8836090fa77e52d1d02445a. Preserve both.

## Sharpen the existing minorant only on previously retained rows

Set M=[X^0]F^4, S=-[X^0]F^6. Inherited seven-root support domain M=2 mod 8, so M>802 implies M>=810. In the previous notation x=|b_l|/sqrt(Q4/Q2), x^2<=2744/M, hence x<37/20 because 2744*400<810*1369. The following minorant holds on this smaller domain:
    x >= (3/2)x^2 - (1/2)x^4 + (1/8)x^2(x^2-1)^2.
Indeed the difference is
    x(x-1)^2 [4(x+2)-x(x+1)^2]/8.
For x>=0 the function x(x+1)^2/(x+2) is increasing, as a product of nonnegative increasing functions x/(x+2) and (x+1)^2. At x=37/20 the bracket is 2987/8000>0. Thus the difference is nonnegative, including x=0 and x=1. The argument is not valid on all of [0,2]; do not replace the original 1/9 bound globally.

Sum with the inherited orthogonality normalization and Cauchy-Schwarz 14S>=M^2, then square the positive bound:
    L^2 >= (41203561/(2M))*((7M^2+14S)/(8M^2))^2.
The previous threshold certificate excludes when L^2>=41203561/(2*802), so the strengthened sufficient predicate on retained rows is
    802*(7M^2+14S)^2 >= 64*M^5.
It dominates the 1/9 certificate because 14S/M^2>=1. It is conditional on the inherited Gram and norm lower bound, not a full Jacobian obstruction.

A matched hypothetical boundary M=810,S=48740 has 14S>=M^2 and S even. Old 1/9 predicate lhs-rhs = -29669173728800, new 1/8 predicate lhs-rhs = +1238752487200. Thus the integer predicate is strictly stronger on that moment-pair relaxation; realizability by a frozen support is unmeasured. M=810,S=46866 is a non-cut control; M=802,S=45944 is the threshold-only control. No claim that these pairs occur in the actual panel.

## Isolated implementation and verification

Rust source docs/session-logs/2026-12-24-jacobian-support-moment-overlay.rs commit a99719afaa8b009bbbff11f2b1b342e537885786 blob 45908a9f966584fd08cc2a84d70aa7cfe2ceb186. Includes the frozen fourth-moment panel, reuses its validated row parser and independent F^2 convolutions, then computes F^3 both by ordered triples and by F^2 times F. Antisymmetry and negative constant coefficient of F^6 agree with sum of squares. Verifies 14S>=M^2, full 317-row coverage, 41,210 coefficient-permutation scale checks, separate exclusive counts for norm1, original inherited threshold, threshold 802, sixth 1/9, additional sixth 1/8 and retained rows. Per-row M,S and status emitted; exact terminal counts and censors required. All calculations use signed integer arithmetic with crude |F|_1<=14, M<=14^4, S<=14^6 ensuring i128 capacity. No RNG. One-root S=20, three known fourth-moment exclusions and boundary controls prepared, not executed in Rust.

Static/written checks this run: exact endpoint numerator, rational bound, factorization, monotonicity, positive squaring, dominance, synthetic integer predicate differences and minimal-even-S controls; eight pinned blob identities and remote source readback. No actual support computation, no Rust compilation, no independent review, no new execution job. After V3 terminal and accepted unchanged original panel qualification, use authorized self-hosted runner, Rust 1.85.1, 512 MiB/90s per process, one test thread. From repo root, pin source plus included panel/CSV/proofs, use:
    (ulimit -v 524288; timeout 90s rustc +1.85.1 --edition=2021 --test -O docs/session-logs/2026-12-24-jacobian-support-moment-overlay.rs -o /tmp/jacobian-moment-overlay)
    (ulimit -v 524288; timeout 90s /tmp/jacobian-moment-overlay overlay_ --test-threads=1 --nocapture)
Require two overlay tests, one terminal line and exact per-row output; compare original classification counts against original panel's accepted result. Preserve status/log/toolchain/input hashes, failures and censors. Do not launch while V3 queued. No change to original experiment or qualification workflow.

## Open threads / Run report

3/317 written conditional support exclusions,390/41210 lifts; 426/585 conditional branches,159 unresolved,94 relaxed histograms,0 solver-certified unchanged. Model GPT-6.2; served build, actual effort, provider session ID and concurrency cap unknown, no delegation/effort control exposed, peak one coordinator, zero delegated workers/new execution jobs. Next terminal V3, qualify original panel, then this overlay and independent proof/code review. General realization, labeled-lift/ICU/exact-reader/root/VIPR, aggregate CI and official workspace index regeneration open. Keep draft and release writer. No merge requested.
