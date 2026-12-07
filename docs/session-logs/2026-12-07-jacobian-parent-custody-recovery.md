# LFD-ECC2K130-JACOBIAN: missing custody checkpoint and integrated acceptance boundary

2026-12-07 UTC. General realization remains open. No target execution.

## What was done

Live main at startup: 1413a76f726568d6944d1e1509ca3582529bcd36 (merge of #472). #165/#168/#173/#471/#472 are merged; #472 head 5aa8938a6e78e859c2389824f0580812e12f39c3, its ACTIVE writer released. Same-lead open PR search returned empty before tracking; old ACTIVE entries for #436 and the #463 predecessor are historical, superseded by the later published sequence. New isolated draft #473, tracking-only commit 834139adf8893338f5be2a2d4a10879750f0da2a. This is NOT the #473 described in an earlier conversation report (the number was absent before this creation and is now assigned to this recovery branch).

Earlier report asserted parent-custody source, 20/20 Rust controls, head 2c2ea71903e49c60b093673dd641cc1ca5330ba0, Actions run 47723564438 and workspace head 73b49c0a1e8871d1963e3fc311af4f0c1da0e0c8. These are retrieval pointers, not verified evidence here:
- Before creation, get PR #473 returned HTTP 404.
- Fetch commit 2c2ea71903e49c60b093673dd641cc1ca5330ba0 returned HTTP 422, "No commit found for SHA".
- Main paths docs/session-logs/2026-12-06-jacobian-parent-custody-execution.md and docs/session-logs/2026-12-05-jacobian-frame-ring/tests/frame_parent_custody.rs returned 404.
- Branch search jacobian-parent returned empty. Both Actions jobs and artifacts endpoints for run 47723564438 returned 404.
- Workspace #432 live head bc222c844c5788a763fb2e8a26bd3da2d8098b8c, with #472 as latest recorded custody step, not the reported successor.
- Local /mnt/data contains no original bundle; git ls-remote failed (Could not resolve host: github.com, exit 128); rustc and gh not on PATH. Connected conversation/library title/content search did not identify the two named files or original execution bundle in the returned results; this is bounded retrieval, not a claim of deletion or nonexistence.
- Workspace published 2026-12-01 theta recovery note read; exact lead searches in research-kb and crypto-autoresearcher returned empty. Dedicated KB/atlas interfaces not exposed. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief blob 3a3e94b050f1960a7ea721aea729f582f8885dfd read. Scoped docs, session-logs, frame-ring, tests AGENTS paths returned 404. No foreign Conductor prerequisite imposed.

Do not attribute the earlier 20 tests or run to this checkpoint. Recover actual original bytes/receipt if available, rather than manufacture them from prose. #472 remains the last independently retrievable executed checkpoint.

## New written integration audit (no executable result)

Live immutable source: tests/frame_witness_auth.rs in docs/session-logs/2026-12-05-jacobian-frame-ring at main above, blob a3a3a2aa57e2863fa2d448912c82bc561db795ec. The qualified receipt/manifest test is blob 68e21e3a1f124fbad8884795224d9bbca49458f9. The actual replay state has prev and count, updated only after a successful arithmetic witness; the returned Report has only verified and outcome. authenticated() returns that same Report. Thus the final minor is lost at the API boundary. A caller cannot perform the independent full determinant comparison from that report alone.

Exact hand control: H=diag(3,5), B=I has supported witnesses v1=(1), v2=(0,3), minors (3,15), primitive degrees (3,5); replacing the second diagonal by 7 gives minors (3,21), degrees (3,7), with the same supported vectors. The second content is 3 in both and primitive vector e2 has norm 5 or 7 respectively. With each input's own correct binding, both valid complete replays project to Report{verified:2,outcome:Ok(Complete)}. An external expected terminal determinant of 15 distinguishes them, but the report alone cannot. This is an information-loss counterexample to a *report-only* terminal check, not an attack on the existing trusted H/B pins or a new geometric obstruction.

Minimal fix for integrated qualification: return the last **accepted** minor from the same arithmetic replay state, not a terminal payload or a second unbound parse. Initialize prev=1, count=0; after successful accept set prev=delta and increment count atomically. On any error, never update either. Induction by the adjugate identity already established in #471 implies prev=det(K_count). Full determinant comparison uses only count=n, then compares prev with independently trusted det(H)*N(det(B)). A determinant match is a consistency check, not proof of process success. If replay reaches n and then sees censor tag 3, the existing reader permits Censored(reason) even at n: the full mathematical row chain can be valid without an execution-complete result. Preserve these distinct fields.

Composition condition: a complete execution receipt requires independently fixed input/arm/executable pins, parent-owned observed successful exit (not a producer claim), finalized immutable stream identity (length + SHA256 over all bytes), arithmetic replay of those exact bytes through EOF, Complete terminal, count=n and exact determinant comparison. A terminal or a digest alone is insufficient. Hashing only bytes consumed before rejection can produce a prefix digest: WireReader stops on first malformed row, or after a one-byte trailing-byte probe. Consequently use a bounded finalized parent-owned artifact and bind replay to the same immutable object; do not attest an unconsumed suffix as hashed. Missing original source makes it impossible to assess whether the reported #473 adapter already implements these obligations.

## Decisions made / next discriminating controls

Preserve the frozen producer, existing caps (120 seconds, 512 MiB address space, 128 MiB witness stream, 24 MiB row, 131072-bit coefficients) and admission. No target dispatch or new randomized experiment. After custody recovery, qualify the integrated path once, with matched valid full terminal, wrong independently pinned terminal determinant, full row count plus censor terminal, successful terminal plus nonzero exit, timeout prefix, and trailing-byte stream; require the last accepted minor and status independently. If original source cannot be recovered, explicitly label a fresh Rust implementation as replacement, not recovered work. Do not add another standalone layer. Independent scientific review remains required before target execution.

## Checks actually executed / Run report

Live repository, PR states, branch search, commit, two source paths, Actions jobs/artifacts, workspace PR and index inspection, local listing and git DNS attempt, bounded file/KB searches; source-level manual inspection of Replay::accept, replay, Report, custody::authenticated and WireReader::read_event; hand calculation of the two diagonal controls. No Rust compilation, target arithmetic, independent review, aggregate CI or workspace official validator this iteration. GPT-6.2; exact build, effort, run hash, provider session and concurrency cap unknown, no effort or delegation controls exposed; peak one coordinator, zero delegates. Standing unchanged; no merge requested. Existing scoped obstructions, heuristic count and kernel-field retraction unchanged.

## Open threads

Recover original #473 source and run artifacts if possible; then qualify the integrated parent-owned custody and retained-terminal-minor check with pinned Rust 1.85.1 under existing limits. General Jacobian realization remains open.
