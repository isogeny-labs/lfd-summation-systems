# LFD-ECC2K130-JACOBIAN — cubic execution receipt and finite singularity gate
2026-12-02 UTC. Dimension-two nonprincipal control only; general genus-130 question remains open.

## Executed evidence
Frozen head b4c4f1c3920932b73deaeafdb19d60cab4c45cdd, run 46927426685, original job 143626308181 cancelled before step 18 (retained). Exact retry job 143654969122 completed successfully, step 18 success at 2026-12-02T18:00:52Z. Lean job 143654970931 cancelled at cache step 4; aggregate 143656148174 failed. Not a full CI pass.
https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46927426685/job/143654969122
Toolchain rustc 1.85.1 (4eb161250e340c8f48f66e2b929ef4a5bed7c181), x86_64-unknown-linux-gnu, LLVM 19.1.7.
Command: rustc +1.85.1 --edition=2021 -C opt-level=2 -C overflow-checks=yes -D warnings docs/session-logs/2026-12-02-jacobian-cubic-cusp-replay.rs -o "$RUNNER_TEMP/jacobian-cubic-cusp"; timeout 120s "$RUNNER_TEMP/jacobian-cubic-cusp" > "$RUNNER_TEMP/jacobian-cubic-cusp.log" 2>&1. Exit 0, exact PASS.
Four immutable files fetched at frozen head, SHA256 independently recomputed (abc known-answer check) and matched runner. Git blob and SHA256 respectively:
- 2026-12-02-jacobian-cubic-cusp-replay.rs: 05c76afa9161048fd7e506a32b1a08db1f21da35 / d8289c4dac5c8010a28faa4104f35f9afd0fdf0ff2306c5da77dbcc095fc3e0d
- 2026-12-02-jacobian-f8-execution-receipt.md: 9cced54a84e533205039e9e6152ec07978c7196d / e04569a54dddd61bf18ea81f3d4365e27660319590d04a2ea84193e6b60052c6
- 2026-12-02-jacobian-double-tangent-cusps.md: b53f0f9e9b57cde5315e47fcc75e52160e39ac5c / 24f10790b894b6e947bff02d11728d409c33227c1f3e7d910dd764ff322d2fea
- 2026-12-02-jacobian-origin-jet-replay.rs: ac6a62e75dbbfc6c1124fcc563cb607f548d6b45 / 01eb8a0733547c6e5ecef9793d9e2f37830dbb549929f1601cfe282fa13f0b20
Complete stdout/stderr reconstructed by removing timestamps and preserving LF; SHA256 734fc1da45b068e394cd5f036bf40089e78bd17ebf35fbdeba4fe049cbf10af5, exact match. 78 lines. Initial extraction accidentally included earlier step output and failed hash; corrected by starting after cubic source hash.
62 jets, 372 base scalar comparisons, 24 additional cubic coefficient comparisons, six nonzero cubic restrictions, six synthetic zero-cubic controls, 62 pole-drop controls. Tangent covariance passes [0,3]. Frozen criteria unchanged. This is executed evidence, not independent geometric review.

## New written finite singularity gate
Conditional on #310 integrality and rational cusp certificates, D has arithmetic genus 6, geometric normalization genus >=2 and delta at origin exactly 1. Total remaining geometric delta <=3. Each non-origin singularity belongs to a closed point of degree d, contributing d times a positive integer to geometric delta. Thus only d<=3 could occur.
The #310 trace-kernel polynomial P(X)=X^4-X^3-X^2-2X+4 has P(1)=1: B(F2)={0}. No other rational singularity. #B(F4)=P(1)P(-1)=7. Over F8, B is split E^2; elliptic trace at degree three is (-1)^3-3*2*(-1)=5, hence #E(F8)=4 and #B(F8)=16. Exactly 3 degree-two closed points and 5 degree-three closed points exist, totaling 21 non-origin geometric points; the sets are disjoint since gcd(2,3)=1 and B(F2)={0}.
If the premises hold, one additional degree-two orbit of delta=1 gives normalization genus 3; one degree-three orbit gives genus 2; neither gives genus 5. Both or two degree-two orbits would exceed the budget. Genus 4 is impossible. Therefore exactly eight orbit representatives per divisor suffice for a complete non-origin singularity screen, 24 divisor/orbit tests in all. Evaluate value and both intrinsic first derivatives in correct local trivializations, including boundary. An affine-only screen cannot certify smoothness. This is a hand-derived finite reduction, not an executed point enumeration. Controls: degree-four orbit alone exceeds budget; dropping normalization genus >=2 invalidates this gate. No randomness or timing.

## Run report
Main 254d0e5c730ca4736c516a9aef82eb977b10b18d; canonical blob acaeb99e68f2c4e87ebbbd6eecaba857206a4a72; AGENTS read, scoped docs/AGENTS and docs/session-logs/AGENTS returned 404. #165/#168/#173/#305/#310 checked, #310 merged and main ACTIVE explicitly released writer; exact-lead open search empty before tracking. Branch research/jacobian-cubic-execution-receipt-20261202, tracking d808d04dc547d6fa995d4282029a8e685471b4b8, linked tracking 8c5c7d8f148ec7999800c6def49d4e9979359d1e, PR #312. Workspace AGENTS read and record retrieved from #265 head ffff3b2cde50d8dc4fffbab810ff644b5de75598. Knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b has no Jacobian/atlas lines; direct KB/atlas tools not exposed; live source and session reports used. GPT-6.2, exact effort/build/cap and session ID unavailable; one coordinator, zero delegates, no exposed controls; prior run hash rh1-ff81d94ea8f923bf (same unknown fields). Checks executed: remote metadata/log retrieval, four input hashes and complete output hash comparison; hand point count and delta-budget proof. No new Rust run launched; no independent external review. Evidence standing measured-unverified unchanged. No merge requested.

## Open threads
Active; writer releases after publication. Independently review common-cover line-bundle identification and integrality. Next implement pinned Rust enumeration of B(F4), B(F8), verify cardinalities and orbit structure, then intrinsic first jets for eight orbit representatives per divisor including boundary; freeze controls. General genus-130 question remains open.

## Complete scientific stdout/stderr (LF terminated)
```text
A=101000011 A_inverse=110111111 axis_x=[4, 323, 498] axis_y=[0, 0, 0, 256, 64, 304, 340, 191, 0, 0, 384, 32, 408, 170, 0]
orientation=0 id=1 jet=[0, 0, 0, 5, 0, 6] order=2
orientation=0 id=1 cubic=[0, 6, 5, 0] tangent_restriction=6 zero_cubic_control=0
orientation=0 id=1 slope=3 invariant=false
orientation=0 id=2 jet=[0, 0, 0, 6, 0, 3] order=2
orientation=0 id=2 cubic=[0, 3, 6, 0] tangent_restriction=3 zero_cubic_control=0
orientation=0 id=2 slope=5 invariant=false
orientation=0 id=3 jet=[0, 0, 0, 3, 0, 5] order=2
orientation=0 id=3 cubic=[0, 5, 3, 0] tangent_restriction=5 zero_cubic_control=0
orientation=0 id=3 slope=6 invariant=false
orientation=0 id=4 jet=[1, 4, 7, 4, 1, 6] order=0
orientation=0 id=5 jet=[1, 4, 7, 1, 1, 0] order=0
orientation=0 id=6 jet=[1, 4, 7, 2, 1, 5] order=0
orientation=0 id=7 jet=[1, 4, 7, 7, 1, 3] order=0
orientation=0 id=8 jet=[1, 1, 1, 4, 1, 6] order=0
orientation=0 id=9 jet=[1, 1, 1, 1, 1, 0] order=0
orientation=0 id=10 jet=[1, 1, 1, 2, 1, 5] order=0
orientation=0 id=11 jet=[1, 1, 1, 7, 1, 3] order=0
orientation=0 id=12 jet=[0, 5, 6, 0, 0, 0] order=1
orientation=0 id=13 jet=[0, 5, 6, 5, 0, 6] order=1
orientation=0 id=14 jet=[0, 5, 6, 6, 0, 3] order=1
orientation=0 id=15 jet=[0, 5, 6, 3, 0, 5] order=1
orientation=0 id=16 jet=[1, 7, 2, 4, 1, 6] order=0
orientation=0 id=17 jet=[1, 7, 2, 1, 1, 0] order=0
orientation=0 id=18 jet=[1, 7, 2, 2, 1, 5] order=0
orientation=0 id=19 jet=[1, 7, 2, 7, 1, 3] order=0
orientation=0 id=20 jet=[0, 3, 5, 0, 0, 0] order=1
orientation=0 id=21 jet=[0, 3, 5, 5, 0, 6] order=1
orientation=0 id=22 jet=[0, 3, 5, 6, 0, 3] order=1
orientation=0 id=23 jet=[0, 3, 5, 3, 0, 5] order=1
orientation=0 id=24 jet=[0, 6, 3, 0, 0, 0] order=1
orientation=0 id=25 jet=[0, 6, 3, 5, 0, 6] order=1
orientation=0 id=26 jet=[0, 6, 3, 6, 0, 3] order=1
orientation=0 id=27 jet=[0, 6, 3, 3, 0, 5] order=1
orientation=0 id=28 jet=[1, 2, 4, 4, 1, 6] order=0
orientation=0 id=29 jet=[1, 2, 4, 1, 1, 0] order=0
orientation=0 id=30 jet=[1, 2, 4, 2, 1, 5] order=0
orientation=0 id=31 jet=[1, 2, 4, 7, 1, 3] order=0
orientation=1 id=1 jet=[0, 0, 0, 6, 0, 5] order=2
orientation=1 id=1 cubic=[0, 5, 6, 0] tangent_restriction=3 zero_cubic_control=0
orientation=1 id=1 slope=4 invariant=true
orientation=1 id=2 jet=[0, 0, 0, 5, 0, 3] order=2
orientation=1 id=2 cubic=[0, 3, 5, 0] tangent_restriction=6 zero_cubic_control=0
orientation=1 id=2 slope=2 invariant=true
orientation=1 id=3 jet=[0, 0, 0, 3, 0, 6] order=2
orientation=1 id=3 cubic=[0, 6, 3, 0] tangent_restriction=5 zero_cubic_control=0
orientation=1 id=3 slope=7 invariant=true
orientation=1 id=4 jet=[1, 7, 4, 7, 1, 5] order=0
orientation=1 id=5 jet=[1, 7, 4, 1, 1, 0] order=0
orientation=1 id=6 jet=[1, 7, 4, 2, 1, 6] order=0
orientation=1 id=7 jet=[1, 7, 4, 4, 1, 3] order=0
orientation=1 id=8 jet=[1, 1, 1, 7, 1, 5] order=0
orientation=1 id=9 jet=[1, 1, 1, 1, 1, 0] order=0
orientation=1 id=10 jet=[1, 1, 1, 2, 1, 6] order=0
orientation=1 id=11 jet=[1, 1, 1, 4, 1, 3] order=0
orientation=1 id=12 jet=[0, 6, 5, 0, 0, 0] order=1
orientation=1 id=13 jet=[0, 6, 5, 6, 0, 5] order=1
orientation=1 id=14 jet=[0, 6, 5, 5, 0, 3] order=1
orientation=1 id=15 jet=[0, 6, 5, 3, 0, 6] order=1
orientation=1 id=16 jet=[1, 4, 2, 7, 1, 5] order=0
orientation=1 id=17 jet=[1, 4, 2, 1, 1, 0] order=0
orientation=1 id=18 jet=[1, 4, 2, 2, 1, 6] order=0
orientation=1 id=19 jet=[1, 4, 2, 4, 1, 3] order=0
orientation=1 id=20 jet=[0, 3, 6, 0, 0, 0] order=1
orientation=1 id=21 jet=[0, 3, 6, 6, 0, 5] order=1
orientation=1 id=22 jet=[0, 3, 6, 5, 0, 3] order=1
orientation=1 id=23 jet=[0, 3, 6, 3, 0, 6] order=1
orientation=1 id=24 jet=[0, 5, 3, 0, 0, 0] order=1
orientation=1 id=25 jet=[0, 5, 3, 6, 0, 5] order=1
orientation=1 id=26 jet=[0, 5, 3, 5, 0, 3] order=1
orientation=1 id=27 jet=[0, 5, 3, 3, 0, 6] order=1
orientation=1 id=28 jet=[1, 2, 7, 7, 1, 5] order=0
orientation=1 id=29 jet=[1, 2, 7, 1, 1, 0] order=0
orientation=1 id=30 jet=[1, 2, 7, 2, 1, 6] order=0
orientation=1 id=31 jet=[1, 2, 7, 4, 1, 3] order=0
counts=[[16, 12, 3, 0], [16, 12, 3, 0]] slopes=[[3, 5, 6], [4, 2, 7]] tangent_pass=[0, 3] pole_drop_rejected=62
cubic_restrictions=[[6, 3, 5], [3, 6, 5]] cubic_compares=24
PASS: frozen cubic cusp replay (not a genus-130 Jacobian verdict)
```
