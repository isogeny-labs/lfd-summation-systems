# LFD-ECC2K130-JACOBIAN — sticky OS custody execution receipt

2026-12-07 UTC. Successor to externally merged #480; dedicated tracking draft #481. Standing: executed deterministic instrument controls, not target arithmetic, a geometric obstruction, independent scientific review or a Jacobian verdict.

## What was done

Main read at 8ebd00f4086cffb871f55377a95c0b81a39ef44b; AGENTS.md blob 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief.py 3a3e94b050f1960a7ea721aea729f582f8885dfd. Scoped docs/AGENTS.md, docs/session-logs/AGENTS.md and frame-ring/AGENTS.md returned 404. #165, #168, #173, #479 and #480 merged; open Jacobian PR search empty before registration; stale active #480 line superseded because its PR merged. No second active draft observed. KB exact lead search empty, live KB MCP and executable atlas not exposed; org atlas search found tool references only, no claim of exhaustive prior-art review. No local clone: git ls-remote failed DNS; rustc not on PATH. Authenticated connector used for isolated branch.

Recovered exact [run 47780993068](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47780993068), job 146499641655, conclusion success, source head 0fb8310286a47fed94ccc8c4256043dd86f54ac7. Workflow blob d2c1757742664a33a66db8b1a5145eee60ecf745; source path docs/session-logs/2026-12-05-jacobian-frame-ring/tests/frame_os_sticky_custody.rs, fetched blob 715cf782a2d2af67f28bfbc49b34a257502a07a0 equals both workflow git pins. Archived source SHA256 3b219713d9aa8799b525f1fead9fc71350880d4001334c696277a4e4bf79db2f; binary SHA256 90432a5c43937f0de73dc11aaf35031837b5a9e65b60d23b02602c477680b4fe (recorded, binary not downloaded). [Artifact 16042425988](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47780993068/artifacts/16042425988), 2194 bytes; downloaded ZIP SHA256 independently computed c9f5abcf5dc310ae97b9796a96251b55076e3961185b133ca515c5342100ad8d, matches metadata and upload log. Python hashlib.sha256(p.read_bytes()), zipfile.ZipFile(p).testzip() -> None; eight entries read; build.status=0, controls.status=0, head.txt exact. Log and ZIP agree.

Pinned Rust 1.85.1 (4eb161250e340c8f48f66e2b929ef4a5bed7c181), ubuntu-24.04 x86_64. Commands: rustc +1.85.1 --edition=2021 --test -O "$src" -o "$out/controls"; (ulimit -v 524288; timeout 120s /usr/bin/time -v "$out/controls" --test-threads=1 --nocapture). Source SHA256 recheck passed in hosted log. Seven deterministic tests passed, zero failed/ignored/measured/filtered, 2.26 s elapsed, maximum RSS 2964 kB (not aggregate descendant RSS), exit 0. No randomness, no seed manifest applicable; matched exact-cap and extra-byte arms; no new compute or timing claim.

| Test | Archived result |
|---|---|
| actual_exact_cap_and_extra_byte | ok |
| actual_exit_and_signal | ok |
| cap_refuses_full_receipt | ok |
| clean_stream_does_not_certify_closed_stdout_descendant | ok |
| cleanup_faults_do_not_erase_initiating_timeout | ok |
| group_timeout_retains_finalized_prefix | ok |
| leader_exit_is_not_stream_eof | ok |

## Decisions made / discriminating result

The closed-stdout fixture writes a release marker only after capture returns. It then observes a descendant-created marker, while stream_clean was true and the marker absent at return. This is an executed counterexample to treating clean stream plus direct exit as natural descendant closure. No escape or migration is needed. The sticky-fault test includes a synthetic transition (Timeout, Overflow, Io) and an actual timeout; it does not demonstrate all three simultaneous OS faults. The source explicitly labels stream_clean necessary only. No cgroup-backed containment proof, no aggregate resource cap certification, no target dispatch.

A necessary next acceptance criterion is a separately witnessed natural empty containment domain after clean EOF and success, with membership established before any producer execution and no migration out; killed-empty is not natural-empty. If delegated containment is unavailable, report unavailable rather than infer it from PGID or EOF. Integrate the resulting actual persistent observations into the existing qualified capture-to-replay gate; do not add another synthetic-only layer. Preserve all frozen producer/arithmetic sources and controls. General realization open; scoped obstructions, rarity heuristic and kernel-field retraction unchanged.

## Run report / open threads

GPT-6.2; served build, effort, provider session ID, worker cap and run hash not exposed; peak one coordinator, zero delegates. No fresh Rust tests, independent review, aggregate CI or target execution. Receipt verification is coordinator-side, not independent scientific peer review. Workspace index handoff: update only existing same-lead open checkpoint, preserve all standings and concurrent records; official validator not yet run. Keep draft, no merge requested. Writer released after publication; next bounded iteration is actual delegated containment qualification or, if runner unavailable, a focused scientific proof obligation admissible without target execution.
