# LFD-ECC2K130-JACOBIAN — separate frame witness checker

2026-12-06 UTC. Candidate implementation, **uncompiled and unexecuted**. No target admission or scientific standing change.

## What was done

Live main 913cf9dc543554540f1cd008dffe4a9b6eb2e34d, AGENTS.md blob 16dce767a08cc83c1157f1f9f2465051ba118615; goal brief blob 3a3e94b050f1960a7ea721aea729f582f8885dfd. #165/#168/#173/#436/#455 verified merged; #436 active line stale, no open same-lead PR at preflight. Scoped docs/session-logs and crate/src/tests AGENTS lookups returned 404. Dedicated research-KB MCP/atlas not exposed; GitHub search of workspace/research-kb/knowledge found only workspace recovery note (no claim of exhaustive catalog). Canonical main has #455 exact witness specification. Tracking commit 007abd8e1ae73b092e80505a0dd6d882c405aac4 and draft #457 preceded implementation. No other lead changed.

Added [separate integration test](2026-12-05-jacobian-frame-ring/tests/frame_witness.rs), commit be127658f888599b437110d48c379cf95ff9a149, blob cb8950aa23c695e75da91802ad1bed3a9847e553. Independently implements bounded quadratic-ring arithmetic, computes B*v, H*B*v and prefix B^* equations without trusting producer K or repeating Bareiss, checks multiplicative content equations and ordinary (not Hermitian) Bezout rows in both lattices, checks direct original norm and the degree identity. Returns a verified prefix count, not a full target acceptance verdict. No parsing, producer changes, digest binding, determinant verification, aggregate products, parity qualification or external status integration claimed; all remain external gates. Frozen --lib source and locked toolchain unchanged.

## Controls and checks

Four deterministic Rust tests prepared, not run: scalar wrong minor and nonprimitive false positives, correct and censored prefix; nonrational gamma=1+2alpha and conjugated Bezout negative; nonunimodular B=diag(3,1) with original content 3 and false original primitive negative; bad degree/shape/bit cap. Hand checks: diag(3,5) gives (3,15), nonrational det 35-28=7 and (-2,-gamma) dot (alpha,-1)=1, direct basis gives (27,135) with original degrees (3,5). Exact degree product check uses positive integer norms and direct H norm. These are expected results, not executed tests.

Replay from repository root under the existing resource limits, after review, using pinned existing Cargo.lock (blob 89e181e5d6589a3a95dbb77cd5baec8c8967b148):
    cd docs/session-logs/2026-12-05-jacobian-frame-ring
    cargo +1.85.1 test --release --locked --test frame_witness --no-run
    # execute the resulting test binary under unchanged 120s/512 MiB invocation cap and 900s job cap
    cargo +1.85.1 test --release --locked --test frame_witness

Local command -v rustc/cargo produced no paths; git ls-remote failed "Could not resolve host: github.com". Connected GitHub publication available. No Rust or aggregate CI execution, no independent reviewer, no dispatch. No randomized inputs; seeds not applicable. In-memory coefficient caps are not process memory or parser-allocation bounds. Replay work O(p*n^2) ring operations for p columns, including direct norm; actual big-integer and storage costs unmeasured. A malicious in-memory caller could allocate large coefficients before verification; bound wire length and parse before allocation in later work. Existing producer/consumer acceptance remains unchanged.

## Open threads

Qualify the separate test on Rust 1.85.1; design bounded wire format and witness generator, bind input and determinants, classify caps as censor; independent review of witness checker, source-bound harness and unchanged admission gate, then paired target execution. Do not repeat global-membership experiment. General Jacobian realization remains open.

## Run report

GPT-6.2; exact build, effort, session and concurrency cap unknown (not exposed); peak one coordinator, zero delegates. Run hash rh1-ff81d94ea8f923bf. Keep draft; no merge requested; release bounded writer after publication. No independent review or target result.
