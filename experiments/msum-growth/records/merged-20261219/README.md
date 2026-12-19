# Acceptance records: kernel pass on the 16-bit element path (2026-12-19)

The six cells run after merging `claude/msum-engine-elem16-20261219` (the engine
generic over the coefficient width) into `claude/msum-engine-kernel-20261219` (the
intrinsic kernels, tiled cascade, prefetch and swept closedness check). Driver `msum_direct_opt`, 4 vCPU host, `--verify on --sym on`.

The optimized driver is a second binary: `experiments/msum-growth/rust/src/main.rs`
is frozen byte-for-byte by the custody record of
`experiments/higher-summand-growth-20261202-universal-interchange/n12-recursion`
(`native-fragment-provenance.json`, 25,340 bytes, SHA-256 `2713725b…3fc8`), which
extracts a fragment of it, so the driver changes of this work live in
`src/bin/msum_direct_opt.rs` and the frozen file is left untouched. Both binaries
reproduce the k = 5 cell identically (`frozen-U1-k5.jsonl`, `opt-U1-k5.jsonl`).

Every cell reproduces its certified profile, and every closure counter that the
optimizations must not change is identical to the pre-merge baseline:

| cell | width | profile | rank | 1 ∈ V | verify_nonzero | multiply-adds | rows reduced | entries |
|---|---|---|---|---|---|---|---|---|
| U1 k = 5, D = 7 | u32 | `1 16 121 576 1941 4944 9949 16384` | 16,384 | yes | 0 | 61,671,676,073 | 27,505 | 20,353,728 |
| U1 k = 6, D = 7 | u32 | `0 0 0 0 0 3 2375 19958` | 19,958 | no | 0 | 159,825,612,464 | 28,501 | 126,407,912 |
| P1 `p7681-r` k = 5, D = 7 | u32 | `0 6 109 564 1929 4932 9937 16372` | 16,372 | no | 0 | 209,779,040,772 | 99,371 | 20,301,351 |
| P1 `p7681-r` k = 5, D = 7 | u16 | `0 6 109 564 1929 4932 9937 16372` | 16,372 | no | 0 | 209,779,040,772 | 99,371 | 20,301,351 |
| P1 `p7681-r` k = 6, D = 7 | u32 | `0 0 0 0 0 3 2375 19958` | 19,958 | no | 0 | 159,770,964,709 | 28,501 | 126,619,688 |
| P1 `p7681-r` k = 6, D = 7 | u16 | `0 0 0 0 0 3 2375 19958` | 19,958 | no | 0 | 159,770,964,709 | 28,501 | 126,619,688 |

The two unit rows match `records/m3-unit.jsonl` and the pre-merge runs of the same
binary sources; the four proper rows match `records/elem16-20261219/`. The 16-bit and
32-bit paths agree in every counter, as they must. Wall times from this shared 4 vCPU
host are not comparable between runs and are not reported here.
