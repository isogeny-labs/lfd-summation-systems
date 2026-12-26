# LFD-ECC2K130-JACOBIAN — bounded selected shard metadata receipt

2026-12-19 UTC. Toolchain qualification, not a new scientific exclusion.

## What was done

Read current default main 9587dbc3131f1c817f146bd859645b13cb08886b, canonical main blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01 and successor #523 canonical blob faebaeb403c83afc8240e0838f4238065d1fe39b, terminal resolver receipt 7e6bf66f4a41426ffe4452e8b93ba87c3f4348e4, root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615 (same on branch and main), goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd. Scoped docs/AGENTS, docs/session-logs/AGENTS and .github/workflows/AGENTS missing (404). #165, #168, #173 and #522 closed/merged, only #523 matched open search; existing draft at 6b4ce3502402ab87fd58fcb7d64e8c52bca86fa0; workspace #432 draft at 32c32392611a144b02acb4f10b1b4cb0bb297319, workspace main 0a3cd9b0f63995fd3d8a0fab38404a9c5996ea13, AGENTS f424667ae419767404f759858daeb9c525eabc59; scoped docs/AGENTS and docs/results/AGENTS absent. Both prior ACTIVE markers released, claimed with commits 7ed08dc2082db10e7d63f1f48f865e69f09cfa71 and ca600c64785d7f433dd91b29c58fda435641cade. Dedicated KB/atlas services not exposed; exact lead search in research-kb, knowledge and crypto-autoresearcher empty, sources.toml cff6583e2f50653d96f3292e4535d0e6e6f08586 accessible; crypto-autoresearcher README UTF-8 decode error, workspace docs/lead-atlas.md 404; not evidence of novelty. Local git ls-remote DNS failure; git present, rustc/cargo/gh/conda absent. Connected isolated branches, no local worktree.

Question: can the root and first nonvirtual dependency effective records be acquired directly without exhaustive traversal? https://conda.org/learn/ceps/cep-0016/ and https://docs.conda.io/projects/conda/en/stable/dev-guide/deep-dives/sharded.html specify content-addressed shards. Metadata tooling only; no new scientific computation or RNG. Frozen root package identity unchanged. Use one hosted sequential process, existing 524288 KiB virtual memory cap and 90 s timeout per attempt, per-request 15 s/8 MB compressed and 32 MB decompression output limit. Conda 26.9.4 required, actual Python 3.14.10, msgpack 1.2.4 observed. No archive installation or execution, no target dispatch.

## Preserved attempts

- ff0b8dddc6cd8898959bdcd2afa81f24e9903907, run 50554429403 job 155990524805: exit 1, missing Python zstandard module; no fetch. Artifact 17336502496, 642 bytes, SHA256 733b24e6b7ebcbcd4232b2ac8f111112f4d63a4e3d3b663bf98460c9d3c8dbab.
- 4a486e5c456eb3b39f713330f4ee8aa6e1b8741f, run 50554493806 job 155990723696: replaced missing module with pinned upstream capped_decompress (conda/_private/zstd.py tag 26.9.4 blob fc5e56032f1eddebe8cf47e315478a38765c80ea). Linux index downloaded and decompressed, assertion failed because empty base_url joined to index filename. Artifact 17336566727, 580493 bytes, SHA256 6fa339993f79a892fea7a715530cfebbd3177c4138fcd5009c3be3085b89a409.
- bb56653571e535e4cfc0510302d6969b7c288fd6, run 50554563646 job 155990940790: corrected empty package base and captured index info; revealed both base_url and shards_base_url empty. Incorrect custom join for shard produced index filename as directory, curl exit 22. Artifact 17336477898, 581126 bytes, SHA256 c2a5c59ec928518f83f51a44ca0214aad9b28d0680278ed9c1f93b7369ce4c86. This is a harness URL error, not evidence that the package is unavailable.

## Successful distinct remedy

Workflow .github/workflows/jacobian-conda-selected-shards.yml commit b4138db38fdd9fbdb767d8e1c7c5e2e966dbe332 blob 4264edb13979b9b7616074f57f2a3971fa1b5f79 uses pinned Conda _shards_base_url rather than custom join; upstream shards.py blob 1d7675c27cc273dd0ba32ff5629f1931e194f6eb and misc.py bc38214dddee89ab19f75ca0b2c9e32181927b6a at 26.9.4 inspected. Both empty URL fields resolve to containing directory. [Run 50554621864](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50554621864), job 155991127394, success. Both indexes created_at 2026-12-19T22:33:31Z; four downloads and exact root identity assert passed:

| Input | Bytes | SHA256 |
|---|---:|---|
| linux-64 index | 588233 | 8e2066a9142b6bbf2648f0195685c78e57fe6438881b4e19102ed686d8cdfc45 |
| noarch index | 999662 | be10d4482950e57bddcb335562c0de78701d88cbfe650f46cbb296fd82aae877 |
| SCIP shard | 6066 | 3fdd1446c64419c48c465b63129c9bb91128835f6ac05fb58fdf7545fe54ba1e |
| GMP shard | 1814 | 79818c2bad52eea663f30645c2edb7e9345d0b197ff4f62489d65498dda3020a |

SCIP 60 active records / 1 removed; root scip-10.0.3-h311443d_0.conda retained with exact frozen hash and size. GMP 18 active records / 1 removed; noarch GMP absent. The lexicographically first nonvirtual MatchSpec of root is gmp >=6.3.0,<7.0a0; pinned Conda MatchSpec accepted four records. Both shard compressed digests match index addresses and one-bit mutation checks passed. No full lock. root.json SHA256 6319f52107877acff4765358738a18f601d88bc58e8378eef36fcd3d95f4279d; first-dependency-matches.json 613e771aa6406d0acc77f0a1fd9c3fff01a68f64f9940ef35dcf3a26c2f6fa29. Artifact [17335933288](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50554621864/artifacts/17335933288), 1587350 bytes, SHA256 d4bc1cce1f182a3ae465099d968ce3c87a4a5997b2f6a15c17e1f4309ac35172. All four artifact sizes/digests agree with service and upload logs; ZIP contents not independently inspected. Active record selection checks removed lists and legacy package maps; v3 revisions not traversed, so not global candidate enumeration. Observed snapshot custody, not signed metadata or binary provenance; no full host/constraint checking, independent scientific review or executable qualification.

## Open threads

Recover successful artifact bytes; independently replay compressed index/shard and effective-record hashes, freeze candidate selection for remaining direct dependencies against the same saved indexes (avoid drift), extend finite MatchSpec closure with host and conditional constraints, then authenticate all selected archive bytes before actual signed-integer and precision readback plus same-file root/VIPR. No target solve until qualification. 415 conditional exclusions / 170 unresolved / zero solver-certified; general genus-130 realization open, standing unchanged. Workspace index main/branch each 464 unique IDs, checked all main array values included in branch before append; merge reconciliation and full validator still required.

## Run report

GPT-6.2; exact served version, effort, provider session and concurrency cap unknown; no runtime effort override or delegation exposed; peak one coordinator and one sequential hosted job (four distinct attempts), no new scientific Rust, timing claims or independent reviewer. Run hash not recomputed. Both drafts remain open, no merge requested. Existing PR bodies exceed ordinary size limits (261711/261698 characters); preserve them and append report as comment. No mathematical exclusion or standing change.
