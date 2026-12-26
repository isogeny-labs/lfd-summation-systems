# LFD-ECC2K130-JACOBIAN: exact cubic-moment offset-shell obstruction

2026-12-20 UTC. Conditional on the inherited (d,k)=(3,7) original-E minimum formulation and coefficient polygon. This is a written, exact, finite-shell proof, not a numerical execution or Jacobian verdict.

## Custody and scope

#165/#168/#173 and #523 are merged. #523 externally merged at 2026-12-20T16:55:25Z, head 6a8ac50c824482daea02042fa52f22abc3d3d73f, merge/main 15c8046db6ab17b7394eea3f118962a1cc49ce8c. Main canonical blob 2d227a130c9ef81da13cd161a0bcf926fd242adc includes focused first-moment receipt (6653a5d2d82a5d0a72c1068ea21217d6841717e8, run 50651850551). #523 final claim released; open-PR searches for lead ID and jacobian returned no results. Successor #700 tracking commit 26cc120ef41c6d4f01dd9e796d41be8f712df821, claim bound at 2df29a4fa281ee668f0e7489657bfc2085c66cc7. AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615 and tools/goal_brief.py read; docs and session-logs scoped AGENTS both 404. Workspace #432 open draft at d1f2ecb1c279acd5e9037984547af2b9fa4857d3, index b09786465c65f67497651f8c1635f9ad36d215e3; historical assessment docs/notes/ic-lead-stack-rank-20261212/inputs/hist_ecc2k130.md.txt read, not current authority. Dedicated research-kb/atlas MCP unavailable; repository code searches in research-kb and knowledge returned no lead ID. Public search found Newton identity background, not a new target theorem. Local git ls-remote failed DNS; rustc and gh unavailable. No clone, no external solver, no hosted experiment or randomization this run.

## Statement

For e=7 or 9 signed nonzero residues r_i modulo p=131, distinct and without opposites, assume sum r_i = sum r_i^3 = 0 mod p. These conditions hold for every nonzero Fourier frequency of the remaining B_j in {-1,0,1} under M1=M3=0. Then
```
|sum sin(2*pi*r_i/131)| <= e - T_e/131^2,
T_7=3279, T_9=3361.
```
In the inherited normalization cap4 for 4*b_l^2 can be replaced by 1299 at e=7 and 2171 at e=9 (old first-moment caps 1307 and 2185). These are safe upper bounds, not claimed optimal or attained.

## Proof

Negate all residues if necessary to make the sine sum nonnegative; both odd moments still vanish. If any sine is negative then sum <= e-1, which is smaller than the claimed upper bound since both T_e<17161. Otherwise r_i are increasing distinct integers in [1,65]. Put x_i=4r_i-131. The inherited cosine bound cos(pi*x/(2p)) <= 1-x^2/p^2 on |x|<=p gives the result if sum x_i^2>=T_e. The sum of r_i is a multiple of 131. For e=7 the sum of x_i is congruent to 131 modulo 524, and for e=9 it is congruent to -131 modulo 524. If the absolute sum is not 131 it is at least 393. Cauchy gives sum x_i^2>=393^2/e> T_e. Hence only sum r_i=262 needs consideration for either e.

At this fixed sum, minimizing sum r_i^2 over distinct increasing integers has a unique solution: write t_i=r_i-i, so t_i are nondecreasing integers. If max t-min t>=2, increase r_i by one at the last minimum t and decrease r_j by one at the first maximum t. This preserves order, bounds and sum, and strictly reduces square sum by 2(r_j-r_i-1)>0. Iterate to t-range <=1, whose sorted sequence is fixed uniquely by the sum. Thus every candidate can be reached by a chain of reverse smoothing (outward transfers: decrease smaller r_i, increase larger r_j by one, retaining distinctness), each raising sum r_i^2 by 2(r_j-r_i+1)>=4. Enumerating all legal outward transfers is an overapproximation to the reverse chains, so suffices for lower-bound certification. At fixed sum, changes in sum x_i^2 are 16 times changes in sum r_i^2; the latter changes are even.

### e=7

Unique minimizer (34,35,36,37,39,40,41), with x=(5,9,13,17,25,29,33), sum x^2=3119 and sum x^3=83915=640*131+75. As x^3=64*r^3 mod131 and 64 inverse=43, its cubic moment is 81 mod131. The complete first outward-transfer list (source a decreased, b increased; square cost) is (34,37;8), (34,41;16), (39,41;6). Indeed only 34 and 39 can decrease, only 37 and 41 increase, and a<b is required. Any path of cost less than 10 has at most one step because the first costs at least 6 and subsequent steps at least 4. Cubic change on a transfer is 3(b^2-a^2+b+a). At cost 6 it is 720, giving cubic residue 15; at cost 8 it is 852, giving residue 16. Neither vanishes. Including the base, this exhausts all configurations with cost less than 10. Therefore sum x^2>=3119+16*10=3279.

### e=9

Unique minimizer (25,26,27,28,29,30,31,32,34), x=(-31,-27,-23,-19,-15,-11,-7,-3,5), sum x^2=3009, sum x^3=-73451=-560*131-91, residue 40 and cubic r moment 17 mod131. The only legal outward transfers are (25,32;16), (25,34;20): possible decreases 25,34, increases 32,34. At cost 16 cubic change is 1368, residue 75; cost 20 change 1770, residue 84. A second step can reach total cost <=20 only from the cost-16 tuple (24,26,27,28,29,30,31,33,34), at cost 4. This requires b=a+1, and the only legal consecutive pair is (33,34); the resulting tuple is exactly the direct cost-20 tuple. Third steps cannot reach cost <=20. Thus all candidates of cost <=20 fail M3, and parity requires cost >=22. Therefore sum x^2>=3009+16*22=3361.

### Exact cap conversion

Since b_l=±sqrt(7) times the sine sum, cap4=ceil(28*(e*17161-T_e)^2/17161^2). The denominator 17161^2=294499921. For e=7 numerator 28*116848^2=382296742912 lies strictly between 1298*294499921=382260897458 and 1299*294499921=382555397379. For e=9 numerator 28*151088^2=639172344832 lies strictly between 2170*294499921=639064828570 and 2171*294499921=639359328491. This verifies the ceilings using integer comparisons.

## Controls, limitations and open threads

Matched deductive control: each of the two unique minimum tuples obeys M1, distinctness and no-opposite conditions, but not M3, so dropping M3 makes this particular shell-exclusion argument invalid. The noncentral-sum and negative-sine alternatives were retained with independent inequalities, not pruned by heuristic concentration. All first transfers and the only relevant second transfer explicitly listed. M5 was not used; no claim of full moment feasibility. Bounds are slightly stronger than the prior first-moment bound, but neither energy nor any histogram or branch is newly counted as excluded until replay of the exact packing comparator. Prior standing 426/585 conditional, 159 unresolved, zero solver-certified; 828 relaxed histograms from the previous receipt, not a count of vectors. No actual geometry, independent review or aggregate CI. Frozen input, resource and ICU/exact-reader/authenticated-root/VIPR gates unchanged.

Next: implement a pinned Rust 1.85.1 outward-shell checker with M1/M3/M5 and matched controls (baseline minimum, one-step paths, omission of M3, duplicate/opposite rejection, noncentral sums), replay existing exact packing comparator at 1299 and 2171 under unchanged 512 MiB/90s limits. Extend shells only within the bounded budget, reporting censored cases. No repetitions of completed energy sweeps.

## Run report

GPT-6.2, exact served version, thinking effort, provider session ID and concurrency cap unknown/not exposed. No delegate or effort override available; peak one coordinator, zero delegates/hosted jobs. Prior unknown-field run hash rh1-ff81d94ea8f923bf not recomputed. Verification: same-coordinator exact hand arithmetic, finite-shell deductive controls above, live source/custody checks. No Rust execution or independent scientific verification. Keep draft, no merge requested.
