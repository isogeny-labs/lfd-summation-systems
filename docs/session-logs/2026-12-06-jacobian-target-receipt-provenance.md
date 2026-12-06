# LFD-ECC2K130-JACOBIAN — determinant provenance and treatment binding audit

2026-12-06 UTC. Binding-only written/byte custody audit. No new target determinant or frame computation. Successor to merged #470, tracking PR #471. General realization open.

## What was done
Read the immutable receipts at 609f506aee7b4fb8b01e03f451190d745e44e655 and 6bf97d10742482b8b6f7ed2675927e1fb12b0886, and branch copies. They match byte-for-byte and Git blob IDs (5b96e0fc0a818204befa71134bac89a2a70210f6, 00b4c3fd2dca69ac720c0a84e19124e675e4f663). The live Actions metadata independently reports completed/success for jobs 145579441525 (run 47489722797, artifact 15920480004 SHA256 7afa42b1d4bc7931cfc201aa6c953c88433419aeaed0b5466b7dd23356c774f6), 145561799114 (run 47484153617, artifact 15916609922 SHA256 bc0a864f06c6099d230dfc3e2d40d22de92ec38ccd1617eea0fc9d26e012ab5b), and 146237004897 (run 47698539796, artifact 16007821893 SHA256 e7726c8cb5b0200f2c1914ddf53326a7f9fea90c5bfdd5b297d184c33ad945f9); all three artifacts unexpired. Prior receipts record actual ZIP verification; no fresh ZIP download or independent modular determinant rerun here. The driver det_h and DA/DB/DN literal strings agree with the exact archived receipt lines, including PLU (1,0), norm 1. The H receipt establishes exact det H via certified inert-prime elimination and signed CRT, the B receipt establishes both lift determinants separately; neither receipt alone suffices to authorize a new witness stream. Actual ordered B byte pins were qualified by #470. H archive digest is inherited, not freshly reconstructed.

## Exact logical distinction and matched controls
For fixed authenticated H and ordered B, K=B*HB, det K=det H times N(det B). The per-column exact replay induction certifies each principal determinant Delta_j: from K_j v=Delta_j e_j and v_j=Delta_{j-1}, the adjugate identity gives det K_j times Delta_{j-1}=Delta_j times det K_{j-1}. Since Delta_0=1 and previous certified minors are nonzero, cancellation proves the claim. This gives an independent terminal consistency comparison, not a substitute for row-by-row replay. At j=130 it must agree with the arm-specific product of the already independently qualified determinants. At j<130, no equality with the full determinant is required or implied. The two receipts supply different roles: mathematical determinant evidence is conditional on their source/run provenance and the same matrices, whereas a hash only commits to bytes.

A syntactically complete certificate can still be from the wrong arm; use the existing H=diag(3,5), B=I vs B'=((1,0),(2,1)) control (same terminal determinant 15). Altering receipt text and regenerating a matching header/manifest is not authorization when expected receipt/manifest pins are independently fixed. In a separate synthetic control H=diag(3,5), B=I, valid prefix Delta_1=3 differs from det H=15; a timeout after the first complete row must retain prefix 1 and never declare terminal success. Conversely a valid two-row complete terminal with externally observed nonzero or missing status must remain nonqualified, even if determinant agrees. These are written matched controls, not newly executed tests. Reject missing/mismatched source, arm, receipt bundle, manifest, or H/B digest before row reads; verify complete replay terminal and separately parent-observed status, stream digest and immutable artifact identity before qualification. Do not conflate zero process exit with exact replay or a complete terminal with durable output.

## Proposed exact byte binding (not frozen contract or target admission)
Reuse JFWIRE01 fields 0 and 1 as already qualified. Candidate field 2: SHA256 of ASCII JFDREC01 followed by LF, canonical unsigned decimal byte length of the exact UTF-8 H receipt followed by LF, its exact bytes, canonical unsigned decimal byte length of the exact UTF-8 B receipt followed by LF, then its exact bytes. No implicit separators, normalization or extra terminal byte. Fixed order H then B; verify length prefixes, exact EOF and both independent pinned Git commits before use. Both arms use the same bundle because the B receipt records both arms. Arm identity and selected determinant belong in field 3. This is injective framing of the receipt pair; the bundle hash is not an independent proof of determinant truth. Candidate bundle fits the existing per-metadata cap. Do not replace either immutable receipt with a summary or Git blob ID alone.

| Input | Exact bytes | SHA256 |
|---|---:|---|
| H receipt | 104115 | ba5b2009ca5c2228a58ce3d376eaa5556b6a3d053fc0f74ac867fb7cda93210c |
| B receipt | 11401 | bfc1d15f63c1754a2169b4f36046c9101ae47884759300fdd14f44fb03ab111f |
| JFDREC01 bundle | 115538 | 8dc0bd9f4b802b4dd52560dcb24fa3f754fdd9a5206d4aa2a0b263f692e941dd |

These are connector-side deterministic UTF-8/SHA256 byte calculations, not scientific computation. Empty and abc known-answer SHA256 controls passed. Independent Rust/GNU SHA256 replay is pending. The following manifests are candidate exact ASCII LF-terminated bytes (one LF after each line including final, no fences); external expected hashes must be reviewed and loaded from immutable trusted policy, not computed from untrusted stream metadata. Exact keys/order, no duplicates or unknown keys. These manifests explicitly do not grant target admission; source and policy provenance still require independent review. The candidate limits are unchanged from #467/#470 and frozen parent constraints; future admitted harness needs its own separately pinned executable/outer status and stream custody receipt. Do not alter frozen producer or use these manifests as authority to dispatch.

### direct candidate manifest

1840 bytes; SHA256 5b43dd33cb3221189f00dd3db97f14b5a3076a9677756b451f47b7b2e36b29c2

```text
schema=JFTREAT01
dimension=130
ring=Z[alpha];alpha^2+alpha+2=0
h_sha256=e01ecb571710b79dff8ee11033ad5c3218b5aaebe0b24c3131ed4b3655f6a452
h_receipt_sha256=ba5b2009ca5c2228a58ce3d376eaa5556b6a3d053fc0f74ac867fb7cda93210c
b_receipt_sha256=bfc1d15f63c1754a2169b4f36046c9101ae47884759300fdd14f44fb03ab111f
receipt_bundle_sha256=8dc0bd9f4b802b4dd52560dcb24fa3f754fdd9a5206d4aa2a0b263f692e941dd
h_receipt_commit=609f506aee7b4fb8b01e03f451190d745e44e655
b_receipt_commit=6bf97d10742482b8b6f7ed2675927e1fb12b0886
crt_sha256=87eff42c9aa6bc29a4f36cc7a2286c96e1cdd805c7654eff33c4a874f2537d15
plu_sha256=c8a9cf17b4c9173ca9fa64f8fd91b1bc8b97ae17c160149f7b13d24f246a637c
ordered_b_encoding=row-major-canonical-decimal-pairs-LF-v1
det_h=38531015900842053623
producer_lib_blob=d310a94c22cf7c105c5f660e37a0a031d47523f3
auth_test_blob=a3a3a2aa57e2863fa2d448912c82bc561db795ec
generator_blob=8f4f7d2b5d8faba224ce6a67c52e4eb91338b73e
cargo_lock_blob=89e181e5d6589a3a95dbb77cd5baec8c8967b148
rust=1.85.1
core_bits=131072
accumulator_bits=8388608
invocation_seconds=120
address_space_kib=524288
outer_seconds=900
candidate_row_bytes=25165824
candidate_stream_bytes=134217728
candidate_gram_payload_bytes=25165824
candidate_metadata_bytes=4194304
candidate_ordered_b_bytes=8388608
target_authorization=NOT_GRANTED_BY_THIS_MANIFEST
arm=direct
ordered_b_sha256=248ff212ab681eb8bf52da4241e5ed378bc95048a174edc26133ff2781910e82
det_b_a=1826810132817146320283646397473940843417905818580108376198717025313460983975843229792688945194161664341
det_b_b=447632519998707651612495212668709692403621222072085821978415754625652504215533269829739796613431340362
det_b_norm=2920245383972073559019557230577022090162608611592944685441534038916470347740298232149643240849491847139171290934607139996453097634763857628614529482969612870705300306458122485726964531091013144690562114927
```

### plu candidate manifest

1430 bytes; SHA256 90d642500c921f557e32de059c43387747befc82fe0b933b02eebf8f5f1eec79

```text
schema=JFTREAT01
dimension=130
ring=Z[alpha];alpha^2+alpha+2=0
h_sha256=e01ecb571710b79dff8ee11033ad5c3218b5aaebe0b24c3131ed4b3655f6a452
h_receipt_sha256=ba5b2009ca5c2228a58ce3d376eaa5556b6a3d053fc0f74ac867fb7cda93210c
b_receipt_sha256=bfc1d15f63c1754a2169b4f36046c9101ae47884759300fdd14f44fb03ab111f
receipt_bundle_sha256=8dc0bd9f4b802b4dd52560dcb24fa3f754fdd9a5206d4aa2a0b263f692e941dd
h_receipt_commit=609f506aee7b4fb8b01e03f451190d745e44e655
b_receipt_commit=6bf97d10742482b8b6f7ed2675927e1fb12b0886
crt_sha256=87eff42c9aa6bc29a4f36cc7a2286c96e1cdd805c7654eff33c4a874f2537d15
plu_sha256=c8a9cf17b4c9173ca9fa64f8fd91b1bc8b97ae17c160149f7b13d24f246a637c
ordered_b_encoding=row-major-canonical-decimal-pairs-LF-v1
det_h=38531015900842053623
producer_lib_blob=d310a94c22cf7c105c5f660e37a0a031d47523f3
auth_test_blob=a3a3a2aa57e2863fa2d448912c82bc561db795ec
generator_blob=8f4f7d2b5d8faba224ce6a67c52e4eb91338b73e
cargo_lock_blob=89e181e5d6589a3a95dbb77cd5baec8c8967b148
rust=1.85.1
core_bits=131072
accumulator_bits=8388608
invocation_seconds=120
address_space_kib=524288
outer_seconds=900
candidate_row_bytes=25165824
candidate_stream_bytes=134217728
candidate_gram_payload_bytes=25165824
candidate_metadata_bytes=4194304
candidate_ordered_b_bytes=8388608
target_authorization=NOT_GRANTED_BY_THIS_MANIFEST
arm=plu
ordered_b_sha256=d636e5ec0825cdfed3b6257495639f931079cf324c6813362a88f6ad8ec479c9
det_b_a=1
det_b_b=0
det_b_norm=1
```

## Run report / limitations
GPT-6.2, exact build/effort/session/run hash/concurrency cap not exposed; one coordinator zero delegates. Startup main fb6d89b243818d99f0e39a998d841678676d06b7, root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs/session-logs/crate scoped instructions 404. #165/#168/#173/#469/#470 merged; stale writer rows #436/#463 confirmed merged and superseded; same-lead open search empty before #471. Tracking commit 98bebcdce5b96d12a7ffe63f050427e6240ac2d7. Workspace #432 and recovery note search reviewed, dedicated KB/atlas interface unavailable. No RNG, Rust build, target arithmetic, independent reviewer, aggregate CI, or standing change. No new paid compute or target dispatch. Historical determinant receipt identity and live job/artifact metadata checked, no fresh download or independent determinant proof replay. No target geometry verdict.

## Open threads
Next implement a separate Rust pinned receipt-bundle and manifest reconstruction test using immutable input receipts, both exact candidate manifest digests, strict byte framing and cross-arm / receipt mutation controls. Then parent-owned process status, stream digest and terminal/prefix matrix of matched controls; independent review and authorized paired target execution under unchanged caps. General genus-130 realization open; all scoped obstructions, random-model heuristic and kernel-field-size retraction remain unchanged. Keep draft, no merge requested.
