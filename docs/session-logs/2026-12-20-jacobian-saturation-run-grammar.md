# LFD-ECC2K130-JACOBIAN: negative-saturation support run grammar

2026-12-20 UTC. Conditional written counting certificate for the original exact minimum root (d,k)=(3,7), E_B=e in {7,9}. This is a necessary constraint for minima with at least one negative saturated pair, not a ppav or Jacobian verdict.

## Custody and tracking

Main base 15c8046db6ab17b7394eea3f118962a1cc49ce8c, canonical main blob 2d227a130c9ef81da13cd161a0bcf926fd242adc. Live #165/#168/#173/#523 merged; #700 is open draft, no reviews, predecessor head d7456fa0f0f99090615bc12bfc05bbfa93739b5a; prior minimum-multiplier proof d8b8878bb617d6c4f99560bb7dc9755faedfdf37 and canonical f19e472bc151ae6c7f9b98b1a4466279991ba9c2 read. ACTIVE released then claimed in 359215db2c080dd95235a299a0004436aab1eef7. AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, scoped docs and session-logs AGENTS 404, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read, not executed. Workspace #432 released at e275db344653064d8b1f56e30c896bb507188b74 and claimed at 67dc644c28bf8ca5c5e3b6cfc97c383016831841; workspace AGENTS f424667ae419767404f759858daeb9c525eabc59, ROUTER 60de984b7fbd18fef83409ebda94f9564abc01e4 read. Recovery custody note 7a79fe33ca29674af5a3462223e3b2acd8cc269f read. Repository searches across research-kb/knowledge/crypto-autoresearcher/workspace recovered historical notes but no current dedicated lead certificate; dedicated KB/atlas tools not exposed. Public search consulted cyclotomic form background (https://www.numdam.org/item/JTNB_2000__12_2_519_0/); no external theorem or novelty claim imported. No unpublished predecessor artifact identified. Local git ls-remote failed 'Could not resolve host: github.com'; rustc and gh absent. Isolated connected branches, no local checkout.

## 1. Exact local support grammar

Inherit the premises and notation of [minimum-multiplier propagation](2026-12-20-jacobian-minimum-multiplier-propagation.md) and the [focused cap](2026-12-20-jacobian-focused-moment-cap.md), [full odd-shell receipt](2026-12-20-jacobian-full-odd-shell-receipt.md). In particular, every true minimum in this original root at (3,7) has E_B=7 or 9 (conditional on the preceding cuts). Suppose C_j=-3 for some j != 0. The previous proof establishes that w=(1+z^j)v is another minimum with exactly the same valuation 7, and B_(2j)=-B_j, C_(2j)=1.

Reindex by this j, which is invertible modulo 131. Set b_i=B_(ij), i mod 131. Then b_0=0, b_-i=-b_i, b_1 !=0, b_i in {-1,0,1}. The transformed imaginary coefficients are b'_i=2b_i+b_(i-1)+b_(i+1), also in {-1,0,1}. At any nonzero b_i, neither neighbor may equal b_i (even the other neighbor of opposite sign would leave absolute value 2), and at least one neighbor must equal -b_i. Hence every cyclic nonzero run has length at least two and alternates sign. If a zero gap has length one, its adjacent nonzero endpoints must be opposite (otherwise b'_i=+/-2). These conditions are also sufficient for the local transformed B polygon |b'_i|<=1: a nonzero endpoint yields b'_i=b_i, an interior yields zero, a singleton gap yields zero, a longer gap yields one nonzero at each of its two distinct boundary positions and zero elsewhere.

Let R count cyclic nonzero runs and G_s count singleton gaps. The full support of b' therefore has cardinality 2R+2(R-G_s), and its half-energy is e'=2R-G_s. The new minimum has e' in {7,9}; this is a global extra constraint, not merely a local sign test. It is essential to use the established energy cuts for both minima. For u=0 (no saturated pair), this argument does not apply.

## 2. Count the normalized half strings exactly

For the 65 slots i=1,...,65 let t count nonzero runs, a=1 if b_65!=0 else 0, and s count internal singleton gaps between these t runs. The first run starts at slot 1. Reflection across 0 and the edge (65,66) gives R=2t-a and G_s=1+2s: the gap at 0 is singleton since b_1,b_-1!=0; the terminal reflected gap, if present, is even and at least two. A terminal run reaching 65 joins its reflection, so its half length may be one; all other half runs must have length >=2. In particular the first run has length >=2 in every counted case (t>=2). Thus

    e' = 4t - 2a - 1 - 2s in {7,9},
    0<=s<=t-1, 2t-a<=e.

Let m=t-1-s, z=65-e, f=m+1-a, L=z-s-2m-(1-a). The number of half strings for a fixed (e,t,a,s) is

    choose(e-t+a-1,t-1) * choose(t-1,s) * H(L,f) * 2^(t-s),

where H(L,f)=choose(L+f-1,f-1) if L>=0,f>=1, H(0,0)=1 and H=0 otherwise. Explanation: distribute e-(2t-a) excess nonzeros among the t runs; choose the s singleton gaps; distribute leftover zero slots among the m long gaps (minimum 2 each) and, if a=0, the terminal gap (minimum 1). There is no leading gap. A singleton forces the next run's starting sign, whereas longer gaps permit both signs; hence the power of two. The reflection imposes no further sign choice at the terminal edge. These parameters specify strings uniquely, with all signs counted.

Hand tabulation (rows with zero count omitted; arithmetic independently re-expressed as products in the last column):

| e | a | t | s | e' | count |
|---|---|---|---|---|---|
|7|0|2|0|7|4*1*56*4=896|
|7|0|3|2|7|3*1*1*2=6|
|7|0|3|1|9|3*2*55*4=1320|
|7|1|3|1|7|6*2*1*4=48|
|7|1|3|0|9|6*1*55*8=2640|
|7|1|4|2|9|1*3*1*4=12|
|9|0|2|0|7|6*1*54*4=1296|
|9|0|3|2|7|10*1*1*2=20|
|9|0|3|1|9|10*2*53*4=4240|
|9|0|4|3|9|4*1*1*2=8|
|9|1|3|1|7|15*2*1*4=120|
|9|1|3|0|9|15*1*53*8=6360|
|9|1|4|2|9|10*3*1*4=120|

Totals for e=7: 950 with e'=7, 3972 with e'=9, 4922 total. For e=9: 1436 with e'=7, 10728 with e'=9, 12164 total. Combined 17086 normalized strings before moment constraints and real-coefficient tests. Previously even after imposing b1!=0 and b2=-b1, the unconstrained normalized half domain has 2^(e-1)*choose(63,e-2) strings. These are not actual minima; no full support or branch is excluded in this iteration. The count is exact for the stated imaginary grammar, an upper bound for actual saturated-minimum candidates. Choosing one saturated index for reindexing is only a necessary search normalization: power-sum vanishing is invariant under nonzero scaling of the residue indices. It is not a claim that all reindexed lattices are identical or that distinct choices of j give disjoint original vectors.

## 3. Further real coefficient restriction

Set c_i=C_(ij). For any other saturated index i not in {1,-1}, c_i=-3 requires c'_(i)=-6+c_(i-1)+c_(i+1)>=-3. Neither neighbor is index 0, so each is <=2. At least one neighboring b must be nonzero of opposite sign. A supported neighbor has odd c<=1 (positive saturation forbidden). Hence equality in the sum is forced: one supported neighbor c=1, b=-b_i and one unsupported neighbor c=2, b=0. Thus each other saturation is a run endpoint, and its transformed c'_i=-3 and b'_i=b_i. This additionally supplies signed real constraints for an eventual exact intersection. No claim of sufficiency for real moments, positivity or determinant.

## 4. Matched deductive controls and open threads

- Run of length 2 with signs (+,-) has two nonzero transformed endpoints; length 3 (+,-,+) has two endpoints and zero interior. A same-sign adjacent pair is impossible at any nonzero site, even if the other neighbor is negative. An isolated nonzero gives absolute transformed coefficient >=2.
- Singleton zero between (+,+) violates the polygon; (+,-) yields zero. A gap of length 2 has two distinct nonzero transformed positions, so it must not be counted as singleton.
- Reflection controls: a=0 gives twice t cyclic runs and a terminal even gap; a=1 gives 2t-1 runs and no terminal gap, even when last half-run has length one. The singleton at 0 is mandatory and cancels by oddness. The a=1,t=4,s=3 (or t=5,s=4) rows have f=0 and positive leftover zeros, hence zero possibilities. No sign division by two in the table.
- For e=7, admissible t<=3 when a=0 and <=4 when a=1; for e=9 <=4 or <=5 respectively. Solving e'=7 or 9 for s gives exactly the tabulated nonzero rows plus the impossible all-singleton a=1 cases. Counts are hand arithmetic, not a program run. No randomization, seed manifest not applicable. No Rust execution or independent scientific review; no target geometry, solver or aggregate CI.
- Chose this support grammar in place of the previously proposed histogram replay because it yields an explicit finite normalized candidate set for u>=1. Next: Rust 1.85.1 deterministic generation of all 17086 half strings by the formula, direct cyclic convolution control, exact M1/M3/M5=0 and M7!=0 tests, and brute-force reduced-length grammar controls; then combine surviving supports with linked real constraints and split-polynomial degree, and separately handle u=0 by the pending exact histogram intersection. Preserve frozen caps 512 MiB/90s, no changed inputs or solver gates. The full 159-branch frontier is unchanged (426/585 conditional, zero solver-certified). General realization remains open. No new branch, energy or histogram cut claimed.

Run report: GPT-6.2; served build, thinking level, provider session ID and concurrency cap unknown, no exposed override or delegate tools; peak one coordinator and zero hosted jobs. Run hash not recomputed. Written proof and matched hand checks only. No merge requested.
