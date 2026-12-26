# LFD-ECC2K130-JACOBIAN — manifest-specific certificate intake

2026-12-18 UTC. Executed deterministic instrument controls only; no actual infeasibility certificate for (3,17), no new theorem exclusion, and no geometric verdict.

## Custody and scope

Main base c480975d7b83d30c0636dcdfb4b0f159aafed122, main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01. #165/#168/#173 merged; compatible open draft #523 prior head 783f0b60280eac3ee6e0015a14c8a4af315190a2. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, branch ACTIVE and latest discriminant receipt read. Scoped docs and session-logs AGENTS 404. ACTIVE writer claim 726a44ceb259b83765ba0d77038e047456545a84; workspace #432 prior e4fc0de9150436daccc39d2e8c7fa65fc345c35f, claim 50d03cde0084b17093db93502601ba8d5361c80d. Connected isolated branches; local git ls-remote failed DNS (Could not resolve host: github.com), rustc/cargo/gh absent on PATH. Dedicated KB/atlas service not exposed; exact lead searches of research-kb, crypto-autoresearcher, knowledge, lead-atlas returned zero indexed hits; crypto-autoresearcher README returned UTF-8 decode error. KB README and workspace AGENTS/ROUTER read. Public search on totally positive algebraic integers and auxiliary functions (Liang and Wu, DOI 10.1017/S1446788711001030) gives related prior art, not an additional certified cutoff. No novelty claim.

## Exact intake contract

New [Rust source](2026-12-18-jacobian-certificate-intake.rs) commit a364a114b20c57a525e384c8430ea35ff11e768c blob 9fa092bfbfed76e7fe9a5d66e86a96b42aea0c18. Separate transport layer: the frozen root generator, typed checker, coverage and all arithmetic caps are unchanged. The external interface is restricted to the first retained degree-three instance (3,17). First line must equal:

    jacobian-intake/v1 3 17 0a747e96888806b81562fbba94c8f6538e7f8750 8cc993ce2c351463618fc3d8b29c4f59a0851bdd

These are frozen kernel and discriminant coverage Git blob IDs. Header comparison alone is not input authentication. Source-pinned workflow verifies the kernel, transitive dyadic and collision source, table SHA256, coverage and intake source before building; future standalone binaries need the same authenticated build/replay. No caller-provided root rows or branch override. Require the exact retained row "3 17 1 1 1" once in embedded coverage; reconstruct roots(3,17,archived_table) and check 149 variables and 59941 rows before invoking the typed checker.

Grammar: ASCII graphic tokens with single spaces, one LF-terminated instruction per line, no trailing input. A block starts with "block", then zero or more "combine i w [i w ...]" or "divide i q", then exactly one terminal "contradiction i" or "split var m" followed by low and high blocks in that order. All row indices zero-based in the frozen root/local namespace. Positive weights/divisors in canonical decimal; no signed zero or leading zero. Split thresholds signed canonical decimals within +/-1000000. Each block and each derivation consume one of the existing 10000 steps; depth <=128, fan-in <=32, positive integer parsing <=4096 bits. New explicitly conservative transport-only limits 4 MiB input and 41000 bytes per line. Larger legitimate proofs may be censored; this is not a change to the existing typed arithmetic contract or evidence of feasibility. Parser limits are checked before construction, and CLI reads at most cap+1 bytes. The typed checker enforces arithmetic, scope, integer division and closure; parser acceptance alone proves nothing. In particular kernel false (invalid or resource cap) remains KernelUnresolved rather than an infeasibility result. Process timeout, OOM, input error, invalid proof and incomplete proof are all non-exclusions; kernel false still conflates invalid proof with arithmetic resource censors, so finer classification remains outstanding.

Matched positive toy: integer rounding on 2x>=1, -2x>=-1, and split on x>=1, -x>=0. Matched negatives: sibling-only reference, wrong branch/header, truncated split, noncanonical numbers, zero weight, appended blank line, missing terminal LF, oversized integer/input/depth. Actual target root is instantiated only to reject a fake root contradiction (row 0 not zero); no positive target certificate or solver claimed. Toy header is available only through private helper, not public target entry.

## Executed receipt

[Workflow](../../.github/workflows/jacobian-certificate-intake-receipt.yml) commit 02e73f00383be1a25ead708085e763620ca61814 blob fe2ecbc447ad843419e8cc37ba68677fa4c19662. [Run 50401943991](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50401943991), job 155506418007 completed success. Rust 1.85.1 (4eb161250), GMP 2:6.3.0+dfsg-2ubuntu6.1 recorded, not separately pinned. Exact commands:

    timeout 120s rustc +1.85.1 --edition=2021 --test -O docs/session-logs/2026-12-18-jacobian-certificate-intake.rs -o "$RUNNER_TEMP/intake-check"
    (ulimit -v 524288; timeout 120s "$RUNNER_TEMP/intake-check" --test-threads=1 --nocapture intake_)

All pinned input checks and post-run hash checks passed. 2/2 test functions passed, 8 inherited filtered, 0 failures; 0.37s logged (not a benchmark). Artifact 17271839708, 1879 bytes, SHA256 9049b1e351602d0fc43f436553c7057af1af0ae24c5714c190309109d490ee1b matched service and upload log at workflow head; ZIP not inspected. The test binary compiles the parser and target entry, but cfg(not(test)) CLI was not compiled/executed. No external VIPR translation, root-row digest export, actual solver invocation, independent reviewer, aggregate CI, or target geometry. No RNG, seeds N/A.

## Open threads / Run report

No change to coverage: 415/585 conditional analytic exclusions, 170 unresolved, zero solver-certified. Next compile the non-test CLI and bind deterministic sparse row export with exact root reconstruction at (3,17); verify row correspondence and use an authorized bounded solver/translator to attempt a certificate, preserving any censor and checking the actual proof through this intake. A native exact VIPR proof may require unsupported rules or exceed caps; do not accept a solver status alone. No actual ppav rejection. General realization open, standing unchanged. Both drafts remain open, no merge requested.

GPT-6.2; exact build, effort, provider session ID and concurrency cap unknown/not exposed; no delegation or effort override interface found; peak one coordinator and one hosted Rust job. Run hash rh1-ff81d94ea8f923bf recomputed from frozen run-hash/v1 text. No target dispatch.
