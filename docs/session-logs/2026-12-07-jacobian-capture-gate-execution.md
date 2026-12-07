# Jacobian capture-to-replay gate qualification (2026-12-07 UTC)

## What was done

LFD-ECC2K130-JACOBIAN only; #479 succeeds merged #478. Current main at preflight 08fe142cdc4081799bd86a3f6db5ab60a30ed6d0. #165/#168/#173 merged; no open Jacobian PR before tracking, #478 writer released. Re-read AGENTS.md, tools/goal_brief.py, ACTIVE, canonical note and #478 session. Scoped docs/session-logs/frame-ring/tests AGENTS lookups returned 404. Workspace #432 remains the same-lead index draft. Research-kb README retrieved; GitHub exact lead search empty, live catalog MCP unavailable; crypto-autoresearcher search found older unrelated transfer notes, no direct current gate match. This is not a comprehensive novelty search. No frozen source changed.

New source `2026-12-05-jacobian-frame-ring/tests/support/frame_capture_gate.inc.rs` (commit b9f575e008a7a0f3de751a11b2f74502a6fb0812, blob 34e9b06837c4f6a4f655e8d1649a01cffeddb1d2, SHA256 24ba212e92b968f8a9c3aa21c806929378c5f96471a822c97c760efe43e45713) is included inside a generated copy of the pinned integrated verifier, not a parallel reimplementation of its arithmetic. Only clean parent evidence (actual EOF, no overflow, no I/O error, no timeout, direct exit 0, independently established natural containment closure) permits the full-receipt path, which hashes and replays the same slice. The fixture uses synthetic parent evidence; actual collection is not implemented here.

New source-level issue: in the existing OS supervisor blob c8a097b038d3c9ba601abcba8ab5d10b28820319, Stop::Timeout may be overwritten by Stop::Overflow or Stop::Io in the cleanup drain. Thus a single Stop discriminant cannot reconstruct both the initiating cancellation cause and subsequent capture loss. The candidate uses sticky separate flags; this does not repair or qualify the OS collector itself.

Matched deterministic controls: valid exact-cap fixture completes under clean evidence; one extra byte retained only to cap is indistinguishable to legacy check (Complete), but rejected by the gate even if EOF is asserted; the same extended bytes fully retained with clean capture evidence are rejected by wire replay. Timeout remains distinct from overflow and cancelled-empty containment; missing EOF, I/O failure, missing direct status, exit 7, signal 9 and unknown containment prevent full receipt. No RNG or seeds required. Partial arithmetic evidence remains separate; no full receipt for partial capture.

## Executed validation and evidence

Workflow `.github/workflows/jacobian-capture-gate-controls.yml` at commit 622555bd993e4b937fb46a08cdd7d9bf9de55f54; [push run 47772750172](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47772750172), job 146472768531 success. Rust 1.85.1, cargo test --release --locked --test frame_capture_gate_derived --no-run; six worktree/tree Git blob pins and post-build SHA256 checks passed, generated source SHA256 b5c59fedf7403e994fec90817da1969f8ef072ee789a137bd5f97ac354a19786. Build 5.19s, two warnings, exit 0. (ulimit -v 524288; timeout 120s /usr/bin/time -v <binary> --test-threads=1 --nocapture): 19/19 tests passed, including all three new groups, zero failed/ignored, reported wall 0.13s, test RSS 3728 kB, exit 0. No timing comparison or aggregate descendant measurement claimed.

Downloaded artifact 16039560287 (4893 bytes): independently computed SHA256 a6512e8789ae667c8b67e1bc7fc42b42c3bdc00d7936a26f43cf80ee0facb221 equals published digest; Python zipfile.testzip returned None over ten members. Archived head matches workflow SHA; build.status and controls.status both 0. Binary digest 1aedcbca883b3c63ad8ac5ea51c4a13de4356249e9bc195b79dbad9cba562319 is runner receipt, not independently reconstructed binary. Local command -v rustc/cargo returned absent, cgroup directory not writable, git ls-remote failed DNS. No delegated cgroup or closed-output descendant control executed, no target dispatch, independent review, or aggregate CI pass. Existing caps unchanged.

## Open threads

Next: qualify actual sticky parent observation and closed-output descendant fixture on a genuinely delegated authorized runner (no assumption that hosted Linux grants writable delegation). Connect real immutable bytes to the tested gate and existing arithmetic replay; preserve partial evidence separately. Independent scientific review and authorized target execution still pending. General genus-130 Jacobian realization open; no standing change.

## Run report

Model GPT-6.2, exact build/thinking/provider session and concurrency cap unknown (not exposed), peak one coordinator/zero delegates, run hash rh1-ff81d94ea8f923bf from frozen schema. Isolated connector branch, local checkout unavailable. No independent review or official workspace validation. Keep draft, no merge requested.
