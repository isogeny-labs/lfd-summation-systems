# Source-bound normalized Frobenius control execution receipt

LFD-ECC2K130-JACOBIAN only, 2026-12-13 UTC. The previously published deterministic control checker has now been compiled and executed without changing its bytes or any frozen input. This qualifies the control instrument, not the target geometry.

## Custody and ownership

Research #523 open draft at initial head 0eee44382b916ba973ecea3fc69ea7fa63d86dab, branch research/jacobian-signature-receipt-20261210, live main c480975d7b83d30c0636dcdfb4b0f159aafed122. #165/#168/#173 confirmed merged; exact-lead search found #523 as open successor. Main and branch AGENTS.md blob 16dce767a08cc83c1157f1f9f2465051ba118615, docs, docs/session-logs, .github and .github/workflows scoped AGENTS returned 404. Prior writer released; research ACTIVE claim 699ca698bba0b3f242bf48c6337cb41bc95192e4. Workspace #432 draft initial head 0f4dacea7b0bc46a4f5607f976730a5de0c963e4, claim 76d1fb3a74d5e32ec6ff304b4f8ee93666b93ca4. Workspace root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57, docs/results scoped AGENTS 404. Current canonical checkpoint 802ed0282686377b133dd8e4dee38df51c8bb2be and source proof 674c4a9b64531d842fbb4472c074df1ccfabb543 read. Knowledge and research-kb README blobs 4940005baa03a770032dbb82d131a17548a83831 and 5fe9157330e77dd0cecf18aa7a2b2d8e761f read, dedicated KB/atlas search and agent delegation unavailable; no completeness claim. Local rustc/cargo/rustup/gh absent and git ls-remote returned DNS failure. Used existing isolated draft branch and bounded hosted-run pattern from prior signature replay; no shared lease imported.

## Executed frozen control replay

- Source: [2026-12-13-jacobian-normalized-frobenius-check.rs](2026-12-13-jacobian-normalized-frobenius-check.rs), git blob 708fbf8c5bfa76ba13590404b29a10082e323a96, SHA-256 423996feefbdb1c3e9b436b3b80bae79d377a6fb918717e487f5201ba418343c.
- Workflow: .github/workflows/jacobian-normalized-frobenius-receipt.yml, blob aaf8596d3d34639e8a817e463ce2b2d4785b1b9f, execution head 6a25e8c747a5b486746d34b34d131c3e8ec4857f. Push restricted to that branch and workflow file; contents read only; ubuntu-24.04, five-minute job, 120-second compile and execution timeouts, 524288 KiB virtual-memory cap on test process, one test thread.
- [Run 49122132111](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49122132111), job 151105606678 completed success; job log read, confirms checkout head and both source blob checks.
- Rust 1.85.1 (4eb161250e340c8f48f66e2b929ef4a5bed7c181), x86_64-unknown-linux-gnu, LLVM 19.1.7.
- Exact commands: `rustc +1.85.1 --edition=2021 --test docs/session-logs/2026-12-13-jacobian-normalized-frobenius-check.rs -o "$RUNNER_TEMP/jacobian-frob-check"`; `"$RUNNER_TEMP/jacobian-frob-check" --test-threads=1` (bounded as above).
- Build status 0 (empty compiler log), run status 0; binary SHA-256 3e9d19fa0ba0c733a6b3f0a90bf807d9b9befa2dd159ff0f61879bf50d042c54. Frozen source sha256sum -c passed after run.

```
running 3 tests
test exact_cyclotomic_controls ... ok
test frozen_square_and_nonsquare ... ok
test nonzero_chart_correction_and_negative_gates ... ok

test result: ok. 3 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.09s
```

Artifact 16679677166, 1655 bytes, SHA-256 817fa7a4dcd6ef269618ca5ec01a4a958c8f617402c5add716438ed107f8cedc, downloaded and checked locally using Python stdlib zipfile/hashlib: exact ZIP digest, all nine CRCs, embedded head, source blob, build/run status and 3-pass line verified. Artifact file names: build.log, build.status, binary.sha256, head.txt, run.log, run.status, source-blob.txt, source.sha256, toolchain.txt. No new scientific computation in Python; this is custody validation. No random inputs or benchmark timing; harness elapsed output is not a performance measurement.

## Interpretation and next obligation

The exact frozen test suite now reproduces rank 2/4, ordinary nonsquare but reducible genus-four control, coefficient gathering vs monomial push, nonzero gauge correction and wrong determinant/degree rejection, and synthetic 130-dimensional cyclotomic companion versus full-rank fixed-point-free reducible, identity and zero negatives. No target tuple or proof of normalized geometry follows from this. No stratum excluded. This iteration chooses executable control qualification rather than an unsupported new obstruction. Prior head CI run 49116222778 has a Python job failure at unrelated saved hashes/audit report/sweep counts/submission abstract/PDF metadata step; aggregate CI not asserted and not repaired outside this lead. Independent mathematical review not obtained.

Next: source-bound certified normalized tuple (with nonzero infinity correction and all maximality/ramification premises) or structural restriction on the five conditional scroll strata; no target dispatch or frozen change. The general genus-130 realization and coprime incidence questions remain open. Model GPT-6.2; exact build, reasoning effort, provider session ID and concurrency cap not exposed; peak one coordinator plus bounded hosted test job, no child agent or effort override. Run hash not recomputed. Keep draft, no merge requested.
