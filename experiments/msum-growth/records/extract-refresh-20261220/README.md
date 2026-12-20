# Refreshing the engine extract to the current upstream (2026-12-20)

`second-engine/` is a verbatim extract of `isogeny-labs/crypto`. The extract was
taken at commit `7014d5dd2a` on 19 November 2026; upstream has since changed about
1,900 lines of `hky_fp_tower_fast2.rs`, adding an AVX-512 `axpy` written with
intrinsics, a lead-cover skip criterion with its own proof, products formed in
ascending-kappa waves within a batch, a `fp_gemm` dependency and retuned defaults.

This directory records the refresh of the four engine files to upstream
`d6b9ed2753a6c2c62b525c3b5c0363703d9cce73`, with `src/cryptanalysis/fp_gemm.rs`
newly extracted (1,410 lines, no crate-internal dependencies of its own).

## The certified cells reproduce

Frozen driver `msum_direct`, `--verify on --sym on`, unit instance U1
(`p = 2013265921`, seed 0), on this 4 vCPU host:

| cell | profile | rank | 1 in V | closed | verify_nonzero |
|---|---|---|---|---|---|
| k = 5, D = 7 | `1 16 121 576 1941 4944 9949 16384` | 16,384 | yes | yes | 0 |
| k = 6, D = 7 | `0 0 0 0 0 3 2375 19958` | 19,958 | no | yes | 0 |

Both are the recorded values. The cost counters are not the recorded ones and are
not expected to be: upstream changed the reduction schedule, so multiply-adds and
rows reduced measure a different path to the same space.

| cell | | multiply-adds | rows reduced | peak RSS |
|---|---|---|---|---|
| k = 5 | extract of 19 Nov | 61,671,676,073 | 27,505 | 219 MB |
| k = 5 | upstream of 20 Dec | 53,241,395,973 | 20,268 | 223 MB |
| k = 6 | extract of 19 Nov | 159,825,612,464 | 28,501 | 2,530 MB |
| k = 6 | upstream of 20 Dec | 215,666,426,288 | 28,290 | 1,945 MB |

The k = 6 cell is the interesting row: upstream spends 35 percent more
multiply-adds and 23 percent less memory than the extract this repository has been
building on. Memory is what the current work is short of, so the refresh is worth
having on its own, before anything is re-applied on top.

## State of this branch

This is the baseline only. `hky_coef.rs` (the 16-bit path) and
`hky_fp_tower_sym3.rs` (the S_3 isotypic prototype) are not in it, because they were
written against the November file and have to be re-applied to the new one. They are
preserved on `claude/msum-engine-elem16-20261219` and on the branches of the four
memory pieces. **Do not merge this branch until they are back**, or the 16-bit path
merged in #693 would be lost.
