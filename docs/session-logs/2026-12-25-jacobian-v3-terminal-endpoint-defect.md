# LFD-ECC2K130-JACOBIAN — terminal V3 failure and exact endpoint repair

2026-12-25 UTC (December 24 Pacific). **Censored spectral enumeration, not a negative result.** A substantive changed blocker: the queued V3 job now terminated; the square-root interval is wrong. A separate minimal source successor is prepared, uncompiled and unexecuted. The original source, workflow, tests, support inputs and prior evidence are not edited.

## Custody

Main b071f987cd338c90c9c701252dc6d975cdb9532a, canonical main blob 2d227a130c9ef81da13cd161a0bcf926fd242adc. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read; docs/AGENTS and docs/session-logs/AGENTS returned 404. #165/#168/#173 merged, #700 open non-draft review-held, untouched. #709 compatible draft at 1b2019413167e8602b2eee2d011d7df26e179b3b; ACTIVE-only claim 4ea8275bf9606a78ad9439ce83511ffb70a58179. Workspace #876 at ba00789fc52ca8d7a5befadf24b11146f58f4119 with 323 checkpoints; root instructions read, results/records scopes 404. Dedicated KB/atlas MCP not exposed; connected exact-lead searches of research-kb and crypto-autoresearcher empty (not proof of absence). Historical workspace survey blob f333372088d5594863730105a074b84431d4ebb9 and recovery record 7a79fe33ca29674af5a3462223e3b2acd8cc269f read; historical only. Local git ls-remote exit 128, DNS could not resolve github.com; rustc absent. Connected isolated PR branch used. No local checkout or new job.

## Terminal receipt

[Run 51576308242](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/51576308242), job 159407061196 completed failure. Pinned checkout 11ec5838a69fe4285ed8f83b209a5b2dc07b3fc5; workflow blob 668fc3c3544e22a872fad0e9cf7d9d7daf14ea78. Artifact [17815857180](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/51576308242/artifacts/17815857180) 2640 bytes. Downloaded ZIP, local sha256sum matched service and upload log 499c297c32b0e655ae2f508ca628b9df12512ec8ba9f24954cf5ddec8f1a171c. unzip -t checked all ten entries; Python zipfile.testzip returned None. Local hashlib recomputation matches archived build.log e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 and run.log ee44cf2c7535f510e13289e942229a0fca0f802d27c27e1c31fdaa6ed397bf96. Binary digest 5ebec0e4a7b49c1d887bd822155f07f522be191da15de1b4946d1383523b0088 is reported by runner, not recomputed (binary not archived). Seven Git blob IDs fetched independently at pinned checkout match workflow; archived SHA256 input list exists, runner CSV SHA256 check passed, final post-run sha256sum check skipped by failure. No independent recomputation of all source SHA256 values in this run.

- build.status=0, run.status=101; Rust 1.85.1 (4eb161250e340c8f48f66e2b929ef4a5bed7c181), LLVM 19.1.7; build.log empty.
- Exact workflow commands: (ulimit -v 524288; timeout 90s rustc +1.85.1 --edition=2021 --test -O "$src" -o "$out/balanced"); (ulimit -v 524288; timeout 90s "$out/balanced" --test-threads=1 --nocapture).
- Two inherited tests passed, V3 failed before spectral traversal. Archive run.log (verbatim):

```text

running 3 tests
test first_row_first_a ... input,row=support,0,43,69,53:82:94:95:97:116:118,square_set=[38, 43, 58, 59, 94, 108, 117],A=[38, 43],target=[112, 72, 59],v=8,p=2
index,rows=424270,keys=395092,max_bucket=4
witness,pos=[7, 20, 33, 77],neg=[16, 49, 109, 113],row_sum=-3,energy=39,even_moments=0:0:0
terminal,witness,scanned=1,checks=1,censors=0
ok
test matched_controls ... ok
test v3_full_first_a_spectral_filter ... 
thread 'v3_full_first_a_spectral_filter' panicked at docs/session-logs/2026-12-24-jacobian-balanced-first-v3.rs:46:5:
assertion failed: l * l < 7 * SCALE * SCALE && h * h > 7 * SCALE * SCALE
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
FAILED

failures:
    v3_full_first_a_spectral_filter

test result: FAILED. 2 passed; 1 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.33s

```

No terminal,v3 line; no valid matches/rejected/positive/undecided counts. The inherited witness is not a positive spectral witness; its prior exact negative certificate remains in force. Treat the failed V3 scope as censored, not exhausted. No new mathematical support or branch exclusion.

## Root cause and controlled repair

For S=10^9, the frozen sqrt7 function uses l=2645751310 and h=2645751311. Exact integer square differences n^2-7*S^2 are:

| n | difference |
|---:|---:|
| 2645751310 | -5633283900 |
| 2645751311 | -341781279 |
| 2645751312 | 4949721344 |

Thus **both original endpoints are below sqrt(7)**. The assertion correctly prevents unsound intervals. The correct outward one-unit enclosure is [2645751311,2645751312]/S, proven by strict signs. Same-coordinator exact scalar checks via JS BigInt and Python integer arithmetic agree, not scientific Rust execution or an independent reviewer. The previous V3 proof's claimed old rational enclosure is false and its frozen-source cross-certificate cannot qualify V3. The strict algebraic negativity margin is unaffected by this numerical defect. The static width argument only uses width one and upper endpoint <3*S, both retained by the corrected bracket; the same bound is conditional on the remaining interval audit, not a measured result. Preserve the old proof as historical, superseded only for this endpoint claim.

[Separate V3.1 source](2026-12-25-jacobian-balanced-first-v3-1.rs) changes exactly one tuple in the V3 source; reversing that replacement reproduces V3 byte-for-byte in the fetched UTF-8 representation. Original assertion, V2 include, all controls, traversal, inputs and output contracts unchanged. This source is uncompiled/unexecuted. Do not relabel or rerun the failed V3 as valid. Next separately pin V3.1 source and unchanged dependencies, verify endpoint regression and preserve the same toolchain and caps before a new authorized qualification; require all three tests, terminal,v3, 424270 scanned, checks=overlaps+matches, matches=rejected, positive=undecided=0, matches>=1, no retained masks, zero censors. Discrepancies require investigation. Only then qualify the original frozen 317-support panel and reviewed overlays; no duplicate dispatch this iteration.

## Open threads / Run report

426/585 conditional branches,159 unresolved,94 relaxed histograms, ten/317 written conditional supports (1300/41210 signed lifts), zero solver-certified unchanged. General genus-130 realization remains open. No target geometry, new Rust execution by this coordinator, independent scientific review, official workspace index regeneration or aggregate CI. Labeled-lift/ICU/exact-reader/root/VIPR gates unchanged. GPT-6.2, served build/effort/session/cap not exposed; no delegated workers or effort override available, peak one coordinator, zero new execution jobs. Run hash not recomputed. Preserve all failed/censored observations; draft/no merge, release writer after evidence commit.
