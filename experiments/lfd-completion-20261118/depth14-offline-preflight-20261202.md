# Depth-14 D6 offline source and historical receipt preflight

Lead LFD-DEPTH14-INPUT-CERTIFICATE only; k=14, D=6, p=65537 and 163841. Scientific completion 0/2. Local-only and no paid compute. Successor to merged #240; #247 was externally marked ready before evidence delivery, so no substantive edits there. Main at audit ac53cb255e1a0165375e87bd698adb9029642331. AGENTS.md 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief.py 3a3e94b050f1960a7ea721aea729f582f8885dfd read; scoped docs/experiments/completion AGENTS and shared daily log return 404. #166/#167/#233/#240 merged; ACTIVE previous writer released; no open same-lead draft at startup. Organization exact lead search returned LFD records only; independent research-KB/atlas service not exposed. Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0 and results index a8b9ddad2e5abc39e3c6ae04df3097d7540188ae read; no depth14 entry, no new settled result to promote.

## New offline checks

Read the actual ten paths in the frozen runner at blob 99a546f1fffa7036075d4a58063539f2d5a3bf65, at the above main commit, and matched all ten Git blob IDs to its pins. Static source graph: index has 4 test attributes; trace has 4 and imports index; forest has 7; seeds has 3 and imports index; quotient has 4 and imports seeds. Expected suite invocations therefore 4,8,7,7,11 (37 including repeats). This checks source enumeration, not compile or discovery by a Rust test binary.

Historical source/receipt verification extends the previous runner's identity checks (which pin identity JSONs and generator inputs but do not actually read archived historical records or generator-source bytes). At the same main commit fetch UTF-8 contents of the following paths, then compare SHA-256 of exact returned bytes against the two frozen identity JSONs. Hash computation used a bounded JS SHA-256 implementation, checked against the standard empty and abc known-answer values, only for metadata authentication, not scientific computation. All five distinct content hashes matched:

| Path | SHA-256 |
|---|---|
| csd/ic_bounds_lift_independent.py | 035d9c49883009a3e52a9c09916dbf21aae504fdd1f90d345972de03bbc974ad |
| experiments/ic-bounds-k14/runs/unit-p65537-k14-D6.json | a04379218e676b7dc82d84959644e09d1fa557d3b8b949e03e7a082861bdc660 |
| experiments/ic-bounds-k14/runs/unit-p163841-k14-D6.json | aba3d125cdae766d2b67f71bed2668b465347a99e420768133b676862d676433 |
| recovered-depth14-20261201/forest/depth14-p65537-D6.txt (relative to completion dir) | a878bcd04861493e4798275f0d69454c1870c4c0d813135b1e9f943675f006bb |
| recovered-depth14-20261201/forest/depth14-p163841-D6.txt | a11b35b4252ad5ac43af547beec8cb825d91847f7e81ed23dbf95a02d4b6d3fd |

Reproduce by fetching these paths at the pinned commit, saving unchanged UTF-8 bytes, and running sha256sum on each. Both original ordered basis hash pairs agree across requirements, identity JSON and actual archived receipt; both target tuples agree. Both archived receipts report rank 448922, not independently established here. All four frozen basis hashes preserved: p65537 eeac52ef422214ffe21d411fa9b6da488de2b63e20871875dbd94e81cb3d8c38 and a58c6c7d982c6f3e1144d8a79223e23aeba34bd965f940ffe8a9182defd0fb24; p163841 e0c4afd72517d56c3b0f78369ce9aaee4a7872b087cdaf383b4c682e5676c170 and 44a89923b4cee5ef2a831892a83a24f0df98a325fbcbafbc70ec0bb77efde905. Both flags false. Receipt authentication does not authenticate unavailable basis bytes, replay derivations, or establish closedness.

Local original ZIP extraction into isolated temporary directory: unzip -q then sha256sum -c SHA256SUMS passed 6/6 entries. git hash-object on both generator texts returned c79d3976aa836ccece58c594203937ff5ef7ef92 and adef3d639b3c5c44ca42fa4ec2d1115c2259c474. No changes to frozen inputs, no new solver or optimization. command -v rustc cargo gh git returned git only; filesystem search /usr /opt /home/oai found no compiler or cached Rust package; git ls-remote failed DNS exit128. No Rust compile or scientific tests, no new lift or benchmark, no RNG, no paid compute, no CI dispatch.

## Disposition and next action

The offline prerequisite checks pass. Do not keep creating speculative algorithms or duplicate preflights while the execution blocker is unchanged. Execute the frozen runner from #240 on an authorized local Linux host with actual pinned rustc executable, SHA256 and exact verbose version output. Retain full receipt, logs and binaries. Qualify existing controls before any replacement D6 closure work; authenticate historical basis and derivation archives if recovered, otherwise construct independently checked replacement inputs and rerun/bind the lifts. Both original obligations remain open. No review/merge requested.

Run report: GPT-6.2; exact model build and thinking level unknown (not exposed); run hash rh1-ff81d94ea8f923bf computed with unknown fields explicitly; provider session ID and concurrency cap unknown; one coordinator, no worker launch controls, no independent review. Connected GitHub used for isolated branch/PR after local checkout DNS failure. No scope expansion.
