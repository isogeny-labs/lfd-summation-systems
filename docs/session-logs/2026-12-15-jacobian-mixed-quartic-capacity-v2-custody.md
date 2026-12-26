# Mixed-quartic V1/V2 execution archive and source custody

2026-12-15 UTC. LFD-ECC2K130-JACOBIAN only. This is a byte-custody certificate, not a fresh experiment, independent scientific replication, target construction or general obstruction.

## Preflight

Live main 41720e549a8d51d821f8f7a129f67a15a9d85f81; #165/#168/#173 merged, exact-lead PR search identifies #523 as sole open result, head 40c580dc8c282acaa2fdf1050598611d9bf4d475; workspace #432 head 28a13c621bc7740b11cdb851078757f4ae8b5b50, both open drafts and released markers. Historical active markers #474/#436/#461 refer to merged PRs. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read; scoped docs and session-log AGENTS 404. Workspace AGENTS f424667ae419767404f759858daeb9c525eabc59 read; workspace docs/results scoped 404. KB and knowledge README 94edb76b4993a96d20c02509fd8db0a98644c832 and 4940005baa03a770032dbb82d131a17548a83831 retrieved; dedicated KB and atlas unavailable, attempted crypto-autoresearcher docs/lead-atlas.md 404. No comprehensive novelty claim. Read-only archive inspection preceded the ownership updates; before substantive publication both existing draft markers claimed (research 895c770a70437cb127c2b8cf814c3302301f2185, workspace 4e645728ba2945ee3cfb88a99dd9922aba90aee8). No new or duplicate writer branch.

## Byte-level checks

Downloaded the actual two ZIPs via the connected GitHub artifact endpoint. Python 3 standard-library pathlib.read_bytes, hashlib.sha256, zipfile.ZipFile.testzip and per-entry read/hash; matched fresh service artifact metadata and the archived previous receipts.

| Artifact | Bytes | SHA256 | ZIP members | Build/run |
|---|---:|---|---:|---|
| [16863511495](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49508758578/artifacts/16863511495) | 1474 | 82aba3b9da1ca8e99f575fe69fa1e70e7140148c29721cf28179dee6b694d2a0 | 6/6 CRC pass | 1 / absent |
| [16863072701](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49508877954/artifacts/16863072701) | 2129 | 85bc1403ea854e79c84129f96619306485524baeb3decca862a02fd871ae251c | 9/9 CRC pass | 0 / 0 |

Both archived toolchain files report rustc 1.85.1, commit 4eb161250e340c8f48f66e2b929ef4a5bed7c181, x86_64-unknown-linux-gnu, LLVM 19.1.7. V1 build.log SHA256 e38259217d064f765faedef1614b466fb59abaae6e77dd33ab407982e638e2f5 contains E0689 before science; V2 run.log SHA256 295b422a4b09259eb266ee2d5ac9f5270f603a411ee8000dfd2c3a34535111b4 confirms 3/3 tests, 2880 local controls, 221184 synthetic shared boxes and actual 9437184 marked tables across two degree-19 fixed determinants. Low/cubic/joint counts 52992/13504/2592 and 66304/16864/2336. Actual category groups: delta=0 [0,0,0,0,3840,960,0,1792,896,2048], delta=1 [0,0,0,0,0,0,0,896,448,0]. Accepted/rejected groups 4256/6624. No new count claimed.

Raw source via base64 GitHub fetch at each archived head and preceding research head; decoded bytes and independently evaluated SHA256 in JS (abc control ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad). Eight comparisons including repeated V3 current head comparison all matched:

| Source | Bytes | Blob | SHA256 |
|---|---:|---|---|
| mixed-quartic-capacity-check.rs | 8810 | 28d558350dd8532bdec85617458b65de76819e43 | 0a9164ca2c49b86812a32b08181eb895c51672a5929ef980f55401506fe58957 |
| mixed-quartic-capacity-check-v2.rs | 8814 | 3eb3fe56ea7b2e1322607c89840b0674d36a0a17 | 84e6d685f67a1199328c0abeb56a8252b1001beb28eb7de4737e85f78cf23207 |
| fixed-p-cubic-check-v3.rs | 10207 | 5f95c3d0af27691b5701492fb5a14dcf315ca64c | 00e631bca0d59213a183c081cd8f403bf5a8056254bdf7c00990cd0ab5e86170 |

Archived heads: V1 9d62c32bee288191eda2cab285522bac2d02b811; V2 888b09b5e4c460ddde49011ee3e4bc27f0c2fcc7. Exact UTF-8 source comparison confirms the only difference V1 to V2 is line 101, replacing `let u=8+2*a*b;` with `let u:u32=8+2*a*b;`. Initial string comparison used a space after the colon and returned false; actual line comparison identified and corrected that comparison. V2 binary SHA256 recorded 8a1dd31e9538b3431e7896e5f5da9bbdabb1c0cc4e74a9ee724d38811b846137 but binary bytes absent, no independent executable rehash. No frozen inputs changed.

## Open threads

General realization remains open. Next qualify missing actual quartic category coverage in a distinct frozen larger-degree deterministic control, with an independent root classifier, or derive exact correlated counts. Existing caps and observed small populations do not establish a target bound beyond the conditional proof; no target dispatch. Independent scientific review, full Weil match and aggregate CI remain pending. Local git ls-remote failed DNS and rustc was absent on PATH; connected GitHub branch updates used. GPT-6.2, exact served build, thinking and provider session ID unknown; no exposed effort override or delegation/cap, peak one coordinator and zero delegates. No fresh Rust run. Keep draft, no merge requested.
