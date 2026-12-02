# Executed full quintic Frobenius naturality gate

Lead LFD-ECC2K130-NONGALOIS-COVER only. #266 merged as 19ad042ce67f38819895f64edae04a367decbc4f; final head 37f93cbaebe77b9523d23e43de65a9a2a43d2806. Tracking #271 is a focused successor; prior checkpoint explicitly released the writer. Current root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; scoped docs/research/lead/predecessor directory AGENTS returned 404. #84, #159, #162, #176 and #178 live merged states reconciled. Exact lead PR search in knowledge returned empty; lead-atlas source not located. Workspace #260 remains draft.

## Source-bound execution

CI run 46862674813, job 143395981272, step 18, succeeded. Run associated with final #266 head 37f93cbaebe77b9523d23e43de65a9a2a43d2806. The source at that ref and current main has Git blob 5addb5068f552bc7a5154c9c46ae8aa9a29f954a. The runner printed SHA256 7066eaf56b5018a78c959254f0dbfa0f6123c9c63eb7131bb4b93d0b88de0c1c. Both tests passed; rank P=11, 11/11 naturality identities, 11/11 single-column corruptions rejected, rank-deficiency control rejected. All three jobs of that CI run succeeded; earlier run 46862476703 cancelled and is not treated as a pass. No new local Rust run.

## Scope audit

The verified map P injects the sign quotient cohomology into the fiber-product cohomology and intertwines Frobenius. The quotient is therefore a well-defined F-module. Under the prior odd-degree finite-map and normalization hypotheses, trace composed with pullback equals multiplication by 5=1 over F2, so the injection splits Frobenius-equivariantly. Only with that geometric trace splitting may one subtract fixed dimensions to infer the relative fixed dimension. Naturality plus injectivity alone does not suffice: take F on a 2-dimensional space with columns (1,3) in binary, and P=(1) from the one-dimensional identity module. Then both checks pass, but the fixed-space difference is zero while the quotient fixed dimension is one. This is an exact written negative control; not a new Rust execution. Thus the receipt reinforces compatibility, not an independent proof of trace splitting or the geometry. The previously recorded nonsplit rational-primary result retains its conditional standing; neither negative Phi5 fixture is reopened. No inference of primitive order-131 nonsplitting follows.

## Raw source-bound CI excerpt

```text
2026-12-02T10:37:22.4236673Z 
2026-12-02T10:37:22.4236877Z test result: ok. 2 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
2026-12-02T10:37:22.4237403Z 
2026-12-02T10:37:22.4275616Z ##[group]Run src=research/ecc2k130-nongalois-followup/sign-quintic-naturality-20261202/controls.rs
2026-12-02T10:37:22.4276588Z src=research/ecc2k130-nongalois-followup/sign-quintic-naturality-20261202/controls.rs
2026-12-02T10:37:22.4277210Z sha256sum "$src"
2026-12-02T10:37:22.4277866Z rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test "$src" -o "$RUNNER_TEMP/quintic-naturality"
2026-12-02T10:37:22.4278781Z timeout 90s "$RUNNER_TEMP/quintic-naturality" --nocapture --test-threads=1
2026-12-02T10:37:22.4316595Z shell: /usr/bin/bash -e {0}
2026-12-02T10:37:22.4316804Z env:
2026-12-02T10:37:22.4317030Z   pythonLocation: /opt/hostedtoolcache/Python/3.11.18/x64
2026-12-02T10:37:22.4317384Z   PKG_CONFIG_PATH: /opt/hostedtoolcache/Python/3.11.18/x64/lib/pkgconfig
2026-12-02T10:37:22.4317717Z   Python_ROOT_DIR: /opt/hostedtoolcache/Python/3.11.18/x64
2026-12-02T10:37:22.4318039Z   Python2_ROOT_DIR: /opt/hostedtoolcache/Python/3.11.18/x64
2026-12-02T10:37:22.4318326Z   Python3_ROOT_DIR: /opt/hostedtoolcache/Python/3.11.18/x64
2026-12-02T10:37:22.4318618Z   LD_LIBRARY_PATH: /opt/hostedtoolcache/Python/3.11.18/x64/lib
2026-12-02T10:37:22.4318868Z ##[endgroup]
2026-12-02T10:37:22.4382773Z 7066eaf56b5018a78c959254f0dbfa0f6123c9c63eb7131bb4b93d0b88de0c1c  research/ecc2k130-nongalois-followup/sign-quintic-naturality-20261202/controls.rs
2026-12-02T10:37:22.6671133Z 
2026-12-02T10:37:22.6671548Z running 2 tests
2026-12-02T10:37:22.6674337Z test tests::full_frozen_naturality ... P_columns=[1, 20000000081, 40000000100, 80000000200, 100000000413, 200000000033, 400000000040, 800000000020, 1000000000040, 2000000000000, 4000000000000] rank=11 naturality=11/11
2026-12-02T10:37:22.6675352Z ok
2026-12-02T10:37:22.6676474Z test tests::matched_rejection_controls ... single_column_corruptions_rejected=11/11 rank_deficient_rejected=1/1
2026-12-02T10:37:22.6677095Z ok
2026-12-02T10:37:22.6677215Z 
2026-12-02T10:37:22.6677558Z test result: ok. 2 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
2026-12-02T10:37:22.6677820Z 
```

## Run report and checkpoint

Model GPT-6.2 family; serving build and effort unknown, no effort control exposed. Agent cap unknown, peak one coordinator, no delegation tool exposed. No new paid compute, timing, or new fixture search. Previous frozen deterministic replay uses no RNG; exact commands above. Prior affine closure #84, alternative-complement constraints #159, sign genus and conductor slack 2(131-gD) from #176 unchanged. Standing: proposal pending independent review. Bounded writer released on publication. Next: qualify a distinct primitive-positive geometry with an exact spectrum screen; do not rerun either closed negative fixture. Full S131 existence, frozen Weil match, target action, evaluatable map, relation yield and complete transfer cost remain open.
