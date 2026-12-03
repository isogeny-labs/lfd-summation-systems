# Deterministic F4096 regular-lift archive replay preparation

2026-12-02 Pacific; LFD-ECC2K130-JACOBIAN only. Successor to #362. **New Rust source and runner are uncompiled/unexecuted in this session.** This gate concerns the genus-three dimension-two control, not the 130-dimensional ppav.

## New exact simplification

For the elliptic curve E/F2 of trace -1, the recurrence s_0=2, s_1=-1, s_n=-s_(n-1)-2s_(n-2) gives
`2,-1,-3,5,1,-11,9,13,-31,5,57,-67,-47`.
Thus #E(F4096)=4097+47=4144, coprime to 3. Consequently multiplication by 3 is a bijection of E(F4096), even though it is geometrically a degree-nine etale map. Each rational point of the explicit C has exactly one rational point of the common pullback W above it. This is a rational-point statement, not a geometric splitting of W. It permits a linear-sized lookup table, not a nine-way or quadratic search. Also W(F4096) and C(F4096) have identical cardinalities. Removing the four rational Artin-Schreier branch fibers discards exactly four rational lifts; the inherited noncircular lower bound 1395 regular rational points therefore still guarantees >=1391 after those omissions. The 271-point gate is unchanged.

## Frozen input and protocol

- Source [Rust verifier](2026-12-02-jacobian-regular-lift-replay.rs), Git blob 2aa88ccada6726484e755cc1bf02893feeb155e0, source commit 8f78cc6b280e27a3567538979ca3c1db7bff3afb.
- F8 coefficient receipt 9cced54a84e533205039e9e6152ec07978c7196d (SHA256 e04569a54dddd61bf18ea81f3d4365e27660319590d04a2ea84193e6b60052c6); explicit map proof cef7362d1c45eb0834e1dde871d83021d2d3d6c4; label proof 3e011a318929a95f78d740a58cd8bf58fcd7efe2; zero bound dcb10aae63d5f803473319ace6a9777413633bf7. The original projector and descent receipts are unchanged.
- F4096 polynomial x^12+x^6+x^4+x+1 (binary 0x1053), chosen before execution; source qualifies it by all monic divisors through degree six and inverse checks, and chooses the least encoded root t of t^3+t^2+1. F8 embedding multiplication tested for every pair of codes. If qualification fails, retain failure and change modulus only in a separately identified correction.
- Build the Artin-Schreier roots table by increasing v; enumerate E using y=x*v when x!=0, plus O and (0,1), check count and curve membership. Index all [3] fibers by unambiguous point encoding; assert singleton fibers and full image. For each r code 6,3,5, scan u and then v in ascending encoding, skip h(u)=0 and infinity, evaluate f_r and -f_(r^4), and solve X'=x+cY' from the indexed Y'. Check the original two curve equations and T(X',Y') identity. Exclude O and (0,1) on either coordinate. Choose the first 271 distinct (u,v,Y') with regular charts, **independently of section values**, and print all chosen tuples, section values and encountered rejection reasons. All three columns use the same samples; assert A+B is the XOR of the first two outputs. Predicted zero columns B,A,A+B respectively; require a nonzero value for each of the six matched wrong-column cases. No RNG, seeds, benchmark or paid compute.
- Bounds: at most 4096 u and 8192 v candidates per conjugate; 4144 preindexed E points; 813 selected lifts total. Prior 270 pole-degree bound and exact geometric-integrality/section descent premises remain in force. A nonzero predicted value or insufficient samples is a control/implementation failure, not evidence of genus-130 nonexistence. Earlier tangent and arithmetic checks are not replaced.

## Reproduction

The existing pinned runner `scripts/check_jacobian_orbit_jet_replay.sh` now appends a separate gate without changing the prior qualification. It pins source and receipt, records compiler, compile/run exit status, stdout/stderr and SHA256 hashes, and caps execution at 120s. Run from repo root with Rust 1.85.1 installed:
```sh
bash scripts/check_jacobian_orbit_jet_replay.sh /tmp/jacobian-regular-lift
```
Standalone:
```sh
src=docs/session-logs/2026-12-02-jacobian-regular-lift-replay.rs
rustc +1.85.1 --version --verbose
git hash-object "$src"
sha256sum "$src" docs/session-logs/2026-12-02-jacobian-f8-execution-receipt.md
rustc +1.85.1 --edition=2021 -D warnings -C overflow-checks=yes -C opt-level=2 "$src" -o /tmp/jac-lift
timeout 120s /tmp/jac-lift
```

## Run report and open threads

Main at preflight 9b313d677011c002027ab7dc9acff8a330581976; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs, experiments and session-logs scoped AGENTS 404. #165/#168/#173/#362 merged; #362 released its writer, open Jacobian PR search empty before tracking. #368 tracking commit a309d058ac526e3dea3ede92dfb3df1f2bcaa22e; connector isolated branch. Research-KB README d49407ff63d4738f83831757ce5f9ffc255be1a6 read; direct KB/atlas not exposed, source search not exhaustive. Workspace AGENTS 46e1c6820c4d135bf115bc33e9d61790fd86fe14 and results index 0a957951a5bed1196592da53002472d6199f7d63 checked; prior #362 is indexed. Index handoff separate. GPT-6.2; build/effort unknown, no exposed worker cap or delegation or effort controls, peak one coordinator, zero delegates, session ID unavailable. Local git ls-remote failed DNS; rustc and gh not in PATH. Actual validation: remote pinned-source reads, handwritten trace and coprimality proof, inspection of enumeration/control selection and runner contract; no compiler or execution result, timing, independent review or genus-130 conclusion. No merge requested.

Next recover exact CI artifact for the new source/runner and verify actual status, all 813 tuples, label zero counts, six wrong-column rejections and hashes; preserve all failures. Independently review the noncircular proof and archive fidelity. The genus-130 ppav-to-Jacobian question remains open. Release the bounded writer at publication.
