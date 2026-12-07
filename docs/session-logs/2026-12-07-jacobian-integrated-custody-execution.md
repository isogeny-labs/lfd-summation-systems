# Integrated retained-minor qualification: recovered execution receipt

Lead LFD-ECC2K130-JACOBIAN only; 2026-12-07 UTC. Successor to merged #475; #165/#168/#173 also merged. Main preflight 81d29461d72b90085d8bcf8bad59ddd797add5a5; no open same-lead draft before #476; latest #475 writer released. Older active markers on merged predecessors superseded. Root AGENTS (16dce767a08cc83c1157f1f9f2465051ba118615) and goal_brief checked; scoped docs/session-logs/frame-ring/tests AGENTS 404. research-kb exact lead PR search empty, lead-atlas repo 404. Workspace #432 open draft, prior index #475. No foreign lease. 

## What was done

Recovered actual [push run 47729968111](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47729968111) job 146336844293, successful, source head a2a294fcee5241ea4a76416ce4e313c3e1c9ad8c. Workflow blob 2a8cfe79efede3da642e2bc341ca500f137a2157. Downloaded artifact 16021586225, 4525 bytes, SHA256 3c3c639f430f6c9e08786650aa3b078289f18ac936484b9368d550f4982287ed independently reproduced with Python hashlib; zipfile.testzip returned None, all nine CRCs good. Archive head matches run, both build.status and controls.status are 0. Logs independently retrieved and agree. All five expected/worktree/tree Git pins matched, and post-build sha256sum -c passed all five:
- Cargo.toml 8269ab07c2dcde44c861a1fab80af98f353c40c4
- Cargo.lock 89e181e5d6589a3a95dbb77cd5baec8c8967b148
- src/lib.rs d310a94c22cf7c105c5f660e37a0a031d47523f3
- tests/frame_integrated_custody.rs 8aa73545488ab197efdf437423350518733e4b58 (also matches current main)
- tests/support/frame_witness_generator.rs 8f4f7d2b5d8faba224ce6a67c52e4eb91338b73e

Rust 1.85.1 locked release build 3.05 s; cargo +1.85.1 test --release --locked --test frame_integrated_custody --no-run. Single test executable SHA256 4abfb78644da82f87067ccf1e74b5e9f0132e1602c68598be61d5c89d2eccfc8. (ulimit -v 524288; timeout 120s /usr/bin/time -v target/release/deps/frame_integrated_custody-7ead76818d8ce73d --test-threads=1 --nocapture). 16 passed, 0 failed/ignored/measured/filtered; elapsed 0.08 s, peak test RSS 3668 kB, exit 0. GNU sha256sum 9.4. No RNG or new run requested. Logs include full_minor_and_status, prefix_and_full_hash, external_pins, all previous 13 tests. This establishes the synthetic integrated predicate qualification only, not actual producer supervision or target execution. Earlier missing 20/20 receipt remains unverified.

Aggregate CI at #475 head afc4d6826b317fbdd7c21e9b19b977bd39c6a3cc run 47730103308 failed: Python self-tests job 146337289182 step 51 Saved hashes, audit report, sweep counts, submission abstract and PDF metadata failed; subsequent steps skipped. Lean and Jacobian orbit/jet/genus-three jobs succeeded; aggregate check failed. No claim of aggregate validation; no edits to other leads.

## Decisions and open threads

Do not repeat qualified synthetic run. Next qualify real OS parent supervision on bounded matched fixtures (successful exit, nonzero exit, signal, timeout with prefix, finalized bytes), ensure no descendant writers remain before digest/replay; independently review trusted executable, status and target inputs. Do not dispatch dimension-130 target arithmetic until applicable authorization and review. General Jacobian realization open, no new geometric inference or standing change.

## Run report

GPT-6.2; exact build/effort/session/run hash/concurrency cap unavailable, peak one coordinator and zero delegated workers, controls not exposed. Git ls-remote failed Could not resolve host github.com; rustc absent from PATH; connector branch used instead of local worktree. Tests executed previously on hosted pinned run, verified this iteration via exact logs, downloaded bytes and metadata; no fresh Rust execution, no independent scientific review or official workspace validator. No frozen source changes, no merge requested.
