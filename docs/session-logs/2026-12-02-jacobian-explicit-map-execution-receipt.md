# Exact explicit-map execution receipt (dimension-two control only)

2026-12-02 Pacific; LFD-ECC2K130-JACOBIAN, #359. **Executed and receipt-verified arithmetic, not independent geometric review and not a genus-130 realization.** The previously green but incomplete run 47021173354 remains excluded as evidence for this verifier.

## Frozen replay and custody

- [Run 47029196263](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47029196263), [job 143989644098](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47029196263/job/143989644098), steps 4–6 succeeded; aggregate check, Python and Lean jobs also succeeded. Checkout log explicitly identifies merge db03fb85c6d61917d5fe4692d58b645950d97599 (short db03fb8) of head a5d4a009a2441d814a8f75fd25a6d6739d07ee11 into base 8d62ba66b228c7549ab954e474e24ba4e42629f5.
- [Downloaded artifact 15682107757](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47029196263/artifacts/15682107757), 5902 bytes. Locally checked ZIP SHA256 0ddc80bb58e328821b6ea84c92fafd3af40121dc063704d8206bf69c1011f0e3 equals service digest and upload log. All ZIP members pass CRC. Direct artifact contents and full job log agree.
- Source docs/session-logs/2026-12-02-jacobian-explicit-map-replay.rs Git blob b2c928dd021f6f16da33397c39bec55160054306 (remote source read and runner pin); recorded source SHA256 f7e9cc0c9d6c2135f8a5cfa86bbac7b03e2464786ad60235335876cd0a7f8433. Runner blob 9e9a624fedf176b0b59e7ad9a3c9bfac3034c08e. No source change.
- Rust 1.85.1 (4eb161250 2025-03-15), full compiler commit 4eb161250e340c8f48f66e2b929ef4a5bed7c181, host x86_64-unknown-linux-gnu, LLVM 19.1.7.
- Exact compile command: `rustc +1.85.1 --edition=2021 -D warnings -C overflow-checks=yes -C opt-level=2 "$mapSource" -o "$replayOut/explicit-map"`; execute `timeout 120s "$replayOut/explicit-map"`. Compile exit 0, empty compile log; run exit 0. No random seeds (deterministic), timing claims, new execution or paid compute in this receipt audit.

## Exact output

```text
r=6 slope=2 wrong_order=6 ord_R=[-2, 4, 2, -4] ord_Z=[-1, -2, -1, -2]
r=3 slope=4 wrong_order=3 ord_R=[-2, 4, 2, -4] ord_Z=[-1, -2, -1, -2]
r=5 slope=7 wrong_order=5 ord_R=[-2, 4, 2, -4] ord_Z=[-1, -2, -1, -2]
PASS exact rational identities 3; wrong identity mutations 6; double-double orientations 6+6; degree-two residue gates 3; exceptional charts 12; slopes 3+3
```

The five output hashes were independently recomputed from the downloaded ZIP bytes, and stdout, status, blob-ID and empty-compiler-log hashes were also reconstructed from the job log and compared.

| File | SHA256 |
|---|---|
| explicit-map-compile.log | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| explicit-map-run.log | 42c46be4798c8b699b0372aa04f67e4a1c1ab51d2c3a9094fc79dd8fed35c0e4 |
| explicit-map-compile-status.txt | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa |
| explicit-map-run-status.txt | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa |
| explicit-map-git-blob.txt | c4613dccf60007f4caf46d44af0d53695c525acc61b14b0105c10c33594e88a8 |
| explicit-map-input.sha256 | 0e0e09f9b444517e8c13fe4bfe4ac47b1fb89480778230ff1f0fdd960ff17ddb |
| explicit-map-outputs.sha256 | 6c08c60b1c392d0e349b6ec4f51fc8df394d7ceb3f08f981c24537af674810c3 |
| toolchain.txt | e569d7e196207e57f20aae13320a6b747b909de88c603c401bdb14ee3eeb121c |

Local receipt checks: Python standard-library zipfile.ZipFile.testzip and hashlib.sha256 over downloaded members; shell printf piped to sha256sum for the exact four output lines (including final LF), 0+LF, blob ID+LF, empty bytes. All match. These are evidence-custody checks, not new scientific computations.

## Scientific disposition

The frozen finite assertions actually ran: three zero polynomial residuals, six nonzero mutated residuals, zero of six infinity-simple and three of six infinity-double orientations accepted, three degree-two residue rejections, twelve exceptional chart valuations/ramification indices, three differential identities, three correct and three disjoint wrong orientation slopes. The observed output confirms the conditional arithmetic portion of #346/#353. The one-double completeness proof in the preceding written note is not an executable assertion here. The archive labels A/B/A+B and the identification of the common-cover parameters still depend on geometric premises; matching three slopes is not independent global verification. Neither a genus-130 Jacobian construction nor a nonexistence bound follows.

## Run report

Main observed at 8d62ba66b228c7549ab954e474e24ba4e42629f5; default branch main; #165/#168/#173/#353 merged, #359 open draft, no newer same-lead PR in search. Root AGENTS and goal_brief read; docs and session-logs scoped AGENTS 404. Existing #359 released writer reacquired via f6d3f5ee1d2de3abf5669510586855ba77652b91; no parallel writer indicated by live record. Workspace index ce553fbe388e9965030bd2bf4fff14b793ca1db4 and #267 read; index update separate and pending at report creation. Research-kb README d49407ff63d4738f83831757ce5f9ffc255be1a6, knowledge ACTIVE 33137b36d2a0e87d3bdd6a14a08f3f387dc43580 read; direct KB/atlas facilities not exposed. No claim of exhaustive retrieval. Local git ls-remote fails DNS and rustc/cargo/gh not in PATH; connector recovered exact hosted evidence. GPT-6.2, exact build and reasoning effort unknown; no exposed agent cap or effort controls, peak one coordinator, zero delegates, provider session ID unavailable. No independent scientific reviewer. Run hash metadata schema not independently recomputed this iteration; prior identifier rh1-ff81d94ea8f923bf is a predecessor reference only. No merge requested.

## Open threads

Independent geometric audit of common-cover archive labeling and global descent (prove regular-grid zero bound before treating sampled vanishing as an identity). Retain the current general genus-130 question as open. This receipt closes only the execution/custody gap. Release bounded writer; keep draft pending review.
