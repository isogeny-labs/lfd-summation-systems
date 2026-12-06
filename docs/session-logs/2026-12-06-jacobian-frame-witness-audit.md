# LFD-ECC2K130-JACOBIAN — exact frame witness audit

2026-12-06 UTC. Written proof and matched hand controls only; no target admission, no independent reviewer, no standing change.

## What was done

Preflight: live main at observed #455 base bb4a53187f8081db65e8537633c8ba625635b6b6; AGENTS.md blob 16dce767a08cc83c1157f1f9f2465051ba118615; tools/goal_brief.py 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404. #165/#168/#173 and predecessor #453 merged, canonical note blob 3890eb630ce2a07adf4b5434871086f5168def00 includes #453 result, open Jacobian PR search returned none. Stale #436 active line belongs to merged predecessor. Tracking-only commit 121db4ad3bee008a465153ab2ce8faad6c811919 and draft #455 established before substantive derivation. Workspace #426 live draft; search of workspace/research-kb/lead-atlas returned the workspace recovery note only, not a dedicated live atlas.

Reviewed current .github/workflows/jacobian-metered-frame.yml blob dfffaffe487de5f14c9093dd8fdd9916e7067d23 and exact library docs/session-logs/2026-12-05-jacobian-frame-ring/src/lib.rs blob d310a94c22cf7c105c5f660e37a0a031d47523f3 (verify_column, content, normalize, streamed_receipts::compare, receipt_recovery::recover, target_consumer). The producer checks actual vectors, but the archived scalar consumer is intentionally only a consistency checker. The outer acceptance gate does not upgrade this to independent verification of vector/Bezout evidence. No change to the frozen producer, consumer, workflow or test contract.

## New discriminating witness theorem

Let R=Z[alpha], alpha^2+alpha+2=0, H positive definite Hermitian, B integral nonsingular, K=B* H B. Let Delta_0=1. A prefix witness for column j (1-indexed) consists of a supported vector v_j in R^j with last entry Delta_(j-1), and a positive integer Delta_j satisfying

    K[1:j,1:j] v_j = Delta_j e_j.

This proves the reported Delta_j is the exact leading principal minor inductively, not just a scalar consistent with the final determinant. Indeed the preceding principal block L is invertible; writing K_j=[[L,c],[c*,k]], the first j-1 equations give v_top=-Delta_(j-1) L^(-1)c. The last gives Delta_j=Delta_(j-1)(k-c*L^(-1)c)=det K_j by the Schur formula. For j=1 the equality is immediate. This works over the fraction field without choosing square roots or floating-point tolerances. Distinct padded vectors are K-orthogonal: for i<j, v_i* K v_j=0 by support and the prefix equation. Their raw squared norm is Delta_(j-1)Delta_j.

To certify primitive original-lattice columns, attach two nonzero content elements g_j,h_j in R and two rows of integral Bezout coefficients u_j,t_j. Check exact coordinate division w_j=v_j/g_j, exact original division z_j=B w_j/h_j, and

    u_j w_j = 1,    t_j z_j = 1.

The two linear combinations prove the normalized coordinate ideals equal R, hence the claimed content ideals are exact (up to units), not merely common divisors. The ring is Euclidean as established by the pinned backend, so such rows exist for each primitive column. They can be obtained by composing pairwise gcd witnesses; this is a proposed witness format, not a measured bounded generation algorithm. In the unimodular B case primitive w_j implies primitive B w_j directly by B^(-1) integral; the second witness can be omitted if unimodularity itself is certified and h_j is a unit. In the nonunimodular arm do not omit it. The diagonal entries in original coordinates are exactly Delta_(j-1)Delta_j/[Norm(g_j)Norm(h_j)]. A verifier need not repeat Bareiss elimination, but must recompute K or bind it with a separately verified certificate, enforce exact equalities and existing caps, and validate det B independently. Prefix witnesses prove only that prefix; no completed frame, full determinant or target geometry follows from a censored prefix alone. Complete witnesses imply the diagonal norm identity; the existing global determinant check remains required. No witness-size or faster-runtime claim.

## Matched controls: two explicit scalar false positives

Use H=diag(3,5), B=I, det H=15, Norm(det B)=1, both odd. For the correct frame, Delta=(3,15), v1=(1,0), v2=(0,3), g=(1,3), h=(1,1), products (135,15,15), Norm(det Z)=1. Bezout rows can select the nonzero unit coordinate.

Control A (wrong leading minor, same final determinant): replace the first Delta with 5 and second g with 5. Report raw degrees (5,75), coordinate/original degrees (5,3), g norms (1,25), h norms (1,1), products (375,15,15), Norm(det Z)=1. All scalar checks of recover pass by inspection: previous chain, positivity/oddness, content norms, divisibility, terminal determinant, accumulator numerator=25, denominator=25. With a complete canonical receipt and external status Some(0), recover would classify Qualified. But the first vector equation would require 3=5, impossible. The alternative corresponds to a different ordered input diag(5,3), not to the frozen H. This is a hand-evaluated logical negative, not a claim that the honest producer emits it or that a runtime was compromised.

Control B (correct minors, false primitive content): keep Delta=(3,15) but report g2=1, h2=1. Raw, coordinate, original products all 135; Norm(det Z)=9. Numerator=9, denominator=1, final det identity 15*9=135. Again all scalar recovery predicates hold with a complete receipt/status 0, yet v2=(0,3) is not primitive. No row over R can pair with it to give 1 (3 is nonunit). The proposed Bezout witness rejects it. Neither the true determinant nor the aggregate product identity replaces primitive certification.

Nonrational positive: gamma=1+2alpha, Norm(gamma)=7, conjugate=-gamma. The existing #407 fixture H=[[7,2gamma],[-2gamma,5]], B=I has det 7. v2=(-2gamma,7), g2=gamma, w2=(-2,-gamma). Row (alpha,-1) pairs to -2alpha+gamma=1. v1=e1, Delta=(7,7); raw product 343, primitive product 49, as in the frozen producer control. Wrong nonunit content g2=1 cannot have a Bezout witness since both entries are divisible by gamma. This verifies the sign/conjugation convention and nonrational content in writing.

## Decisions and limits

This closes a specification gap for a separately verifiable prefix; it does not establish an actual target witness or independent review of the Rust implementation. The known scalar-only recovery scope is retained; the two explicit matched counterexamples show why it matters even when final determinant and status agree. No new computation, Rust test execution, workflow dispatch, aggregate CI, performance claim or target rank. A full vector and Bezout receipt may be large; resource feasibility remains open and must not be assumed. No random seeds, no change to the frozen 120s / 512 MiB invocation and 900s job caps. No other lead modified. The general Jacobian realization question and all earlier scope qualifications remain unchanged.

## Open threads

Next: independent reviewer of the exact pinned producer, corrected outer workflow and this witness specification. Qualify a separate candidate witness checker against the two scalar false positives, nonrational positive and direct nonunimodular controls without altering the frozen contract; bound witness output and replay under existing limits before any claim of independent certification. Obtain authorized reviewed paired target dispatch; do not rerun completed global membership controls. Preserve any censored prefixes. No dispatch tool discovered in connector.

## Run report

GPT-6.2; exact build/effort/provider session and concurrency cap unknown, one coordinator and zero delegated workers (no controls exposed). Proof by induction and exact hand checks, source-bound review only, not independent external review. All claims conditional on the stated H/B and exact witness equalities. Tracking draft #455; keep draft and release writer on checkpoint publication. No merge requested.
