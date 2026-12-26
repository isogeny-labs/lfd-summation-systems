# LFD-ECC2K130-JACOBIAN — V3.1 terminal qualification receipt

2026-12-25 Pacific / 2026-12-26 UTC. **Executed bounded negative result, first normalized row / first A only; no new general Jacobian exclusion.** Prior V3 failure remains censored; V3.1 is a separate successful run.

## Custody and preflight
Main 0002a4a47eae4558e3044dd03a4c3c40015ce661; root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read. docs/AGENTS and docs/session-logs/AGENTS 404. #165/#168/#173/#700/#709/#719 merged; compatible #722 open draft at 0612fd284339c459bd0c9987e556a151635316de, previous writer released; ACTIVE-only claim 11f52a33014ea4c80b09bb79b831c1f5178b9007. Workspace #936 open draft. Exact lead search in research-kb and crypto-autoresearcher returned no results; dedicated KB/atlas interface not exposed. Historical workspace lead-stack-rank survey and result records found via connected search, not current execution evidence. Local git ls-remote DNS exit 128; no rustc or gh on local PATH. Connected publication used; no duplicate dispatch.

[Run 51725617007](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/51725617007), job 159902420515 completed success. Checkout e2f1e566fbeba5065925b9daa04017e196b19a78; workflow blob 76783ef04a847315575f8f609247f49faac8f7fb. Artifact [17886508409](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/51725617007/artifacts/17886508409), 2655 bytes; downloaded ZIP SHA256 7924d316340a3337749462096633cc6ec1cef4a42e36629decb799b02ed0731e matches service digest. unzip -t passed all ten entries; Python zipfile.testzip returned None. Local SHA256 of build.log e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 and run.log a08c0108955323a46fa356ef2e8a09c683cbe74a30d5d587eff6cee6a577aec6 match archived logs.sha256. Binary SHA256 d5d7b4da29906bb2128acfafcac3bedfb3c9ac9cb770580cd01811e74563af45 reported only (binary absent). Runner wrx90; Rust 1.85.1 (4eb161250e340c8f48f66e2b929ef4a5bed7c181), x86_64-unknown-linux-gnu, LLVM 19.1.7. build.status=run.status=0; build.log empty.

All nine Git input blob IDs independently fetched at pinned checkout and matched workflow. Frozen CSV has 317 support rows. Reversing the single sqrt7 tuple replacement reproduces old V3 source exactly in fetched UTF-8 representation. Archived input SHA256 list below; runner verified CSV before and all inputs after, not independently recomputed all SHA256 in this coordinator.

```text
fa52d27a55c532c937166e9af0f464dcfae676ee2b08c13f46cd136dd1dce266  docs/session-logs/2026-12-25-jacobian-balanced-first-v3-1.rs
536e67e8646f3570e7f37dc68b83ec1bb6436938501913d13523d26e498b74b5  docs/session-logs/2026-12-23-jacobian-balanced-first-v2.rs
a08c2fda7bc9a41e770b9378c3848c17ab37daac16d592e1c810f3eb5d8be099  docs/session-logs/2026-12-22-jacobian-normalized-e7-supports.csv
1987f3c769788f4a09833a8a03117b124bfac1559e24810fa13743cca8e1f71e  docs/session-logs/2026-12-22-jacobian-e7-scale-lift-audit.md
379343ccf2acf7e08f4c83edbacc9e34ca6de4132f39d8c740c1ce2985b2dca9  docs/session-logs/2026-12-23-jacobian-balanced-first-v2-defect.md
d3b9eb655640e220f3198b9f673408bc100c2bb77cedebc484c80bdb0f482104  docs/session-logs/2026-12-24-jacobian-balanced-first-v3-proof.md
abb9cabd9fed3748b42d68c34701d28a7f8650523482023a5d183781c2799070  docs/session-logs/2026-12-24-jacobian-balanced-first-v2-spectral-rejection.md
0eb6bc36a23cb156bf4c21885bafc3fc5d83108757e8db00edd351b1f0fed138  docs/session-logs/2026-12-24-jacobian-v3-strict-spectral-margin.md
5274f55d36e58feb1aeb86221cd27144b4b8a8503bb76f82cdf2fa66daff2e92  docs/session-logs/2026-12-25-jacobian-v3-terminal-endpoint-defect.md
5340019b3c210f6e9c5dddf076a463074060c7e58f6686d1e38fd009d5c07f65  docs/session-logs/2026-12-24-jacobian-balanced-first-v3.rs
```

## Actual execution and acceptance
Exact runner commands: (ulimit -v 524288; timeout 90s rustc +1.85.1 --edition=2021 --test -O "$src" -o "$out/balanced"); (ulimit -v 524288; timeout 90s "$out/balanced" --test-threads=1 --nocapture). Deterministic, no RNG. Archived stdout (including leading blank line):

```text

running 3 tests
test first_row_first_a ... input,row=support,0,43,69,53:82:94:95:97:116:118,square_set=[38, 43, 58, 59, 94, 108, 117],A=[38, 43],target=[112, 72, 59],v=8,p=2
index,rows=424270,keys=395092,max_bucket=4
witness,pos=[7, 20, 33, 77],neg=[16, 49, 109, 113],row_sum=-3,energy=39,even_moments=0:0:0
terminal,witness,scanned=1,checks=1,censors=0
ok
test matched_controls ... ok
test v3_full_first_a_spectral_filter ... witness,pos=[7, 20, 33, 77],neg=[16, 49, 109, 113],row_sum=-3,energy=39,even_moments=0:0:0
terminal,v3,scanned=424270,checks=78923,overlaps=18980,matches=59943,rejected=59943,positive=0,undecided=0,censors=0
ok

test result: ok. 3 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s
```

Replayed workflow AWK terminal acceptance locally against archived run.log: one terminal row, bad=0, 78923=18980+59943, all 59943 disjoint matched completions classified rejected, no retained masks, no censors. Source checks positive and ambiguous matched controls and validates the known V2 witness; its first spectral upper endpoint is strictly below -3/4. Rejection uses interval upper endpoint <=0 (necessary strict positivity); ambiguity retained. This qualifies the repaired first-row/first-A test, not all A choices, all supports, nor all polarization classes. The earlier V2 witness is only a moment witness. No new independent scientific reviewer or independent enumeration; binary not reproduced. The 0.04s is reported test elapsed time, not an isolated performance benchmark.

## Open threads / Run report
28/317 written conditional supports, 3640 signed lifts, 426/585 conditional branches, 159 unresolved, 94 relaxed histograms, zero solver-certified full branches unchanged. Preserve historical V3 failure, all frozen inputs and certificates. Next: recover exact original panel/overlay contract and check qualification/review/admission against this terminal receipt; prepare separately pinned panel run under unchanged 512 MiB/90s per bounded job limits, retaining all censors and comparing written certificates, no automatic broadening or duplicate dispatch. No new Rust execution by coordinator, no general realization verdict, no independent scientific review, no aggregate CI, no official workspace regeneration. GPT-6.2, actual served build/effort/session/cap unknown; one coordinator, zero delegates, no override exposed; run hash not recomputed. Keep draft, release writer after checkpoint.
