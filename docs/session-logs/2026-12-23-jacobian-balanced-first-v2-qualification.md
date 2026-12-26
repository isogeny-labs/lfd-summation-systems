# LFD-ECC2K130-JACOBIAN — versioned V2 qualification routing receipt

2026-12-23 UTC. **Instrument qualification dispatched; no scientific result accepted.** Scope unchanged: first normalized support, first A, (d,k)=(3,7), E_B=7, v=8,p=2. V1 cancellation remains censored; no V1 rerun.

## What was done

Live repository main b071f987cd338c90c9c701252dc6d975cdb9532a (PR base), root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief.py 3a3e94b050f1960a7ea721aea729f582f8885dfd read; docs/AGENTS.md, docs/session-logs/AGENTS.md, .github/AGENTS.md, .github/workflows/AGENTS.md returned 404. #165/#168/#173 merged; #700 open non-draft review hold, untouched. #709 eligible open draft at 378d2836215d64ad2e33f7e94740d0f1f5340952, previous writer released, ACTIVE-only claim af8447d98c92b9d357fac7665ce413bd0be0e76d. Workspace #876 draft at 1315be784fbabeb092ffa8a19d6698d18b3ad974. Connected search found same-lead historical session records; no dedicated research-KB/atlas tool exposed. Public search on finite-field Jacobian isogeny obstructions surfaced genus-2 classification and hyperelliptic obstructions (Borodin–May arXiv:2508.16886), not new applicable general genus-130 evidence. Local git ls-remote failed to resolve github.com, rustc/cargo/gh not on PATH; no local checkout or compilation.

## Runner routing and decision

Owner runner policy in .github/actionlint.yaml (60791ee177c41f3d5ba8e61c7db842d61c5ea063) and .github/scripts/check_runner_labels.py (982b1aa699e31685012f93b7929b672820f9324e) requires self-hosted only. Prior same-family job 156540614238 (run 50729732749) returned completed/success with Set up runner and bounded replay steps successful. Current main CI 50880275440 pending and Runner policy 50880275472 cancelled; V1 job 157424454461 cancelled with no steps or log URL. Actual present runner availability and cancellation cause remain unknown; no claim of outage or restoration. A single separately versioned corrected V2 push-triggered job is authorized within existing qualification scope; no hosted fallback, no duplicate dispatch, no retry of V1. This is a routing decision under uncertainty, not proof of available runner capacity.

## Frozen execution

Workflow commit 8e39c77c0804ced836f2cee2d944879557b217ca; five identities read back at that exact head:

- .github/workflows/jacobian-balanced-first-v2.yml: 3512d396ef7cf7c4da93f79442f2e297305b456a
- docs/session-logs/2026-12-23-jacobian-balanced-first-v2.rs: ec5fa218734a02a6fc7af8ae726b461092524a30
- docs/session-logs/2026-12-22-jacobian-normalized-e7-supports.csv: 4ce349341310fc08bf00005c9bec0467d08f6307
- docs/session-logs/2026-12-22-jacobian-e7-scale-lift-audit.md: 34736611ccc71d035bd26be4e477972a2922ec12
- docs/session-logs/2026-12-23-jacobian-balanced-first-v2-defect.md: 650337fc4c2826967395f30374b64ec75403ef06

The V1 workflow and source are unchanged. V2 workflow preserves push-only exact branch/path trigger, read-only contents permission, pinned checkout/upload actions and disabled persisted credentials; new V2 source and defect receipt pins added. CSV SHA256 a08c2fda7bc9a41e770b9378c3848c17ab37daac16d592e1c810f3eb5d8be099 unchanged. The exact commands remain rustc +1.85.1 --version --verbose; (ulimit -v 524288; timeout 90s rustc +1.85.1 --edition=2021 --test -O "$src" -o "$out/balanced"); (ulimit -v 524288; timeout 90s "$out/balanced" --test-threads=1 --nocapture). 10-minute job ceiling, 512 MiB/90 s per-process limits, no RNG. Capture both statuses/logs, hashes, toolchain, runner, terminal record and artifacts even on failure where available. Two Rust tests must pass and exactly one terminal record must be present. No changes to treatment, target or prior enumeration.

Run [51299781258](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/51299781258), job 158471599189, observed queued, artifacts 0. No accepted Rust execution. Static checks actually executed: exact prior workflow blob, branch/path trigger, no pull_request trigger, self-hosted expression/no hosted labels, two resource caps and job limit, two-test success gate, four input pin literals, credential setting, five remote blob identity comparisons. All passed. Official runner-policy checker, actionlint, Rust compilation/tests, independent scientific review and aggregate CI not executed in this runtime.

## Open threads / Run report

Next terminal verification: confirm exact workflow head and five input pins, artifact/archive/log hashes, toolchain, build and run status, 2/2 tests and terminal record. For witness, independently replay disjoint masks, histogram and moment equalities before any spectral checks; for full exhaustion, verify 424270 scanned and <=2121350 mask checks, zero censors, then reject only the first A in the relaxation. Cancellation/timeout/failure remains censored and no exclusion. Preserve labeled-lift gate and ICU/exact-reader/root/VIPR requirements. 94 relaxed histograms, 426/585 conditional, 159 unresolved, zero solver-certified unchanged; general realization open.

GPT-6.2; served build, effort, provider session ID and concurrency cap unknown; no delegate/effort override tool exposed. One coordinator, zero delegated workers, one queued V2 job. Run hash prior unknown-field convention rh1-ff81d94ea8f923bf not recomputed. No merge requested; release bounded writer after recording this receipt. Workspace results follow-up required.
