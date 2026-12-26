# Middle-scroll character-bound execution archive custody

Lead LFD-ECC2K130-JACOBIAN, draft #523. Independent archive-byte inspection of existing run, not a fresh scientific execution or a different lead. Prior head 755574167a6bafcb50c04a327a18fe0fea035539; ownership claim d909d1265181039c5e66f690629bd6860bb3aa98; workspace #432 claim 483f79fd9aa8a2ee3b054b609aa2b4fb53256c30. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; scoped docs/session-logs AGENTS absent (404); #165/#168/#173 and historical #436/#474 merged, #523 open draft. Main/head canonical and ACTIVE checked. Live KB README and workspace history survey docs/notes/ic-lead-stack-rank-20261212/inputs/hist_ecc2k130.md.txt blob f333372088d5594863730105a074b84431d4ebb9 checked; survey is stale relative to current draft and does not establish closure. Dedicated KB retrieval not exposed. Local git ls-remote DNS failure exit 128; rustc and gh not on PATH. Connected GitHub used.

## Actual downloaded bytes

Artifact [16735785914](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49254748636/artifacts/16735785914), run 49254748636 job 151533460399, execution head 749d06091a17dc437bcf4c771cd885069919a3a5. Connected artifact download, then Python stdlib hashlib/zipfile on the downloaded ZIP. Actual length 1821, SHA256 d34c139a7a8268ddc9866e5ed6d4b89e73e494043eed9ce61e1419666e857d35 equals prior upload/API digest. zipfile.testzip() returned None; nine distinct entries; each read and hashed:

| Entry | Bytes | SHA256 |
|---|---:|---|
| binary.sha256 | 128 | 0eb60ac81ce7c62da75eeece901efea9eaa4f477ce80ceaac02558142ecf54ff |
| build.log | 0 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| build.status | 2 | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa |
| head.txt | 41 | 04bb49634cce1ea25e947584739094a69b2aaee83cf737c5e8328dbd0709cc28 |
| run.log | 766 | a4d2ef02a1421a983117a7816a10425bf1dd5a4c5d577232d53ae45417cdfebf |
| run.status | 2 | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa |
| source-blob.txt | 41 | 510d125403795933a1cc65b1cafe0272ef17ffe23d30e215e47ed0bc2143cce8 |
| source.sha256 | 136 | 002a3b46d5f80ed2fa105a5c8c82a3ec9345b123ebc19bc858671b1dc6c952c9 |
| toolchain.txt | 196 | e569d7e196207e57f20aae13320a6b747b909de88c603c401bdb14ee3eeb121c |

Both build and run status exactly 0 newline. Archived source Git blob 9d930183695045881b3400631aef824bb597a0b4 matches the live source at execution commit and current draft. Source SHA256 recorded as 2065df5ee67faafc10811bb15fe096cfe680704158357ccb90ad819df963b24e; binary digest 93bc003bc082e41872028e5200921fc9178555a2450e7c95b23bf33d0e33b8e6; neither SHA256 independently recomputed from raw source/binary bytes (binary absent from ZIP). Toolchain Rust 1.85.1, commit 4eb161250e340c8f48f66e2b929ef4a5bed7c181.

Archived output reports two passed tests, zero failed, 1573 local cases = 736 zero + 837 nonzero, 140752 coset elements. Squareful rows degrees 0..10: 1,0,2,2,4,4,10,8,20,20,40. Verified 11 rows, divisor totals equal (n+1)*2^n, weighted totals <= divisor totals; inferred input count sum 2^n=2047, also asserted by source. An initial parser restricted matches to lines starting with degree= and failed because the degree-zero row is prefixed by the Rust test name; corrected using re.findall over complete log, all assertions passed. This is archive-parser failure, not a Rust failure.

Reproduce receipt with Python 3: read ZIP bytes; hashlib.sha256(bytes).hexdigest(); zipfile.ZipFile(path).testzip(); assert len(namelist())==len(set(namelist()))==9; hash each z.read(name); assert build.status and run.status equal b'0\n'; compare head.txt and source-blob.txt with pinned GitHub refs; parse run.log with regex degree=(\d+) squareful=(\d+) divisors=(\d+) weighted=(\d+); check counts above. No new Rust, target dispatch, independent geometry reviewer, aggregate CI or standing promotion. Prior source tests check direct and stationary-coset sums and finite squareful controls, not target degree 63 or inherited geometry.

## Disposition

Execution archive custody gap closed for the bounded middle character-bound replay. Conditional correction bound remains as previously stated; no new geometric exclusion or Jacobian construction. Next derive balanced-scroll H=0,1 conditional count, with matched controls and explicit inherited assumptions. General realization open. Model GPT-6.2, exact build and thinking level unknown, provider session ID and worker cap not exposed; no agent/effort override, peak one coordinator, no new hosted job. Run hash rh1-ff81d94ea8f923bf recomputed from frozen schema. Keep draft.
