# Direct sign resolvent: conditioned weight-class bounds

Lead LFD-ECC2K130-JACOBIAN. Conditional written mathematical result for the exceptional ordinary quadratic sign-resolvent branch profile (1,131). No general Jacobian exclusion.

## Custody and question

PR #523, branch research/jacobian-signature-receipt-20261210, predecessor 6db3266d753cee9f43c777fdc9305716fe0f599a; ACTIVE-only tracking claim 86595c0ff40d88b4cf4bc25a22d74c13d1703afb. Main c480975d7b83d30c0636dcdfb4b0f159aafed122; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs and session-log AGENTS fetches returned 404. Historical #165/#168/#173 merged; exact open lead search identifies #523. Workspace #432 predecessor 2b30593c8a94c3f267c7a990a0400445c2d4c04b; workspace tracking dfb66dfb926cc3420dea203bbb17a6f308fc3b81. Prior trace-dual proof blob 72f5dec6d6cca17c08db77eef23cc93c649db0b9, difference-code proof 7be4ab80c715e6458529fa82ef1fdf5db774b3aa, adjacent-degree proof 0d52d544e0792531ffaf9aac460a9555e97f0e99. KB and knowledge README retrieved; exact org-wide GitHub search returned LFD source records, no dedicated KB/atlas interface exposed. No absence claim. Both prior bounded writers released.

Question: improve a count-only necessary sign sieve without assuming independent high-degree coordinates or inferring labeled vectors from point counts. Inherit the exceptional marked AS model y^2+y=t+b+r/p with p monic irreducible of degree 131 and deg r<131, b in F2. The linear trace-bit map has parameter dimension 132. Inherit the exact relation criterion: any nonzero dependence supported on distinct places q has even total degree >=264 (p divides derivative of their squarefree product). The affine translation is Tr_q(t). All statements here are conditional on these premises.

## 1. A general bound on the Fourier weight moment

For an affine binary sign fiber a+V in F2^n, H=V^perp, omega a primitive complex cube root, put F=E[omega^wt(X)] for uniform X in a+V. Character expansion gives |F| <= 2^-n sum_{h in H} (sqrt(3))^wt(h). Each weight residue mod 3 has probability <= 1/3+(2/3)|F|. The same bound holds using split bits rather than inert bits (complementing is an affine translation).

Two additional constraints on H matter. If |H|=M, the sum of all weights is <= nM/2, since each nonzero coordinate functional on H is balanced. If H has minimum distance d, distinct words of weights u,v satisfy u+v<=2n-d: their supports intersect in at least u+v-n, hence their distance is <=2n-u-v. In particular at most one word has weight > n-d/2. Finally for 0<=w<=k, convexity gives 3^(w/2) <= 1+(w/k)(3^(k/2)-1). These are deterministic code bounds, not generic-rank or random-code assumptions.

## 2. Stronger uniform degree-eight sieve

Condition on any fixed admissible labeled signs through degree seven. The 41 previous coordinates have total degree 232 and are independent. By the previous weighted Plotkin certificate on all 71 bits through degree eight, the projected dual H of the conditional degree-eight sign fiber has dimension <=3. Every nonzero word in H lifts to a dependence using degree<=7 bits and its selected degree-eight bits. Hence 232+8 wt(h)>=264, so d(H)>=4 if H is nontrivial. Thus n=30, M<=8, sum weights<=120, and distinct weights sum<=56. The trivial dual gives |F|=2^-30 directly.

Let m be the largest nonzero dual weight. The following upper bounds on S=sum 3^(wt(h)/2) deliberately use conservative chords including weight zero:
- m<=28: S<=8+(120/28)(3^14-1)<8+120*3^14/28.
- m=29: all other words have weight<=27, and their sum of weights<=91, so S<=7+3^(29/2)+(91/27)(3^(27/2)-1)<7+7*3^14/4+91*7*3^13/(27*4), using sqrt(3)<7/4.
- m=30: all other words have weight<=26 and their sum<=90, so S<=7+3^15+(90/26)(3^13-1)<7+3^15+90*3^13/26.

All three conservative upper bounds are strictly less than 2^30/50 (integer checks below). The inherited required split weight is 2 mod 3, with weight 2 excluded by nonnegativity. Consequently the true allowed sign fraction in every such fiber is <1/3+2/(3*50)=26/75. This improves the previous <2/5 bound, with no assumption that H is trivial or that its seven nonzero words can all have weight 30. Each nonempty affine fiber has constant preimage multiplicity, so the number of marked AS equations per fixed p passing the necessary signs through degree eight is strictly less than

(26/75)*10773*87381*2^91.

This is >225/26 (~8.65) reduction relative to the exact degree-six survivor count (since 87381/2^18<1/3), versus the previous >7.5 lower bound. It is an upper bound on marked equation count, not a measured speedup or curve count.

## 3. A separate uniform degree-nine sieve conditioned through degree six

The target recurrence gives s_9=5 and N_C(9)=518. Under the inherited exact cubic profile, the rational branch contributes 2, the two rational cubic-irreducible fibers contribute 6 total, the two degree-three transposition fibers contribute 6 total. Thus 56 degree-nine places satisfy 3x+y=(518-14)/9=56, x+y+z=56, z=2x. Here x,y,z denote split-complete, transposition, irreducible cubic place counts. Allowed split weights x+z=3x are 0,3,...,54, i.e. exactly residue 0 mod 3.

Condition on any fixed admissible degree<=6 sign vector (23 independent coordinates, weighted length 106). The conditional degree-nine projection dual H has length 56. Any nonzero dependency lifts to a dependence of weighted length <=106+9 wt(h); hence its minimum distance is >=18. To bound its dimension, take any 45 of the 56 degree-nine bits together with the 23 base bits. The shortened dependency code has weighted length 106+45*9=511. The weighted Plotkin inequality with distance>=264 gives M<=528/(528-511)=528/17<32, hence dimension<=4. The selected 68-row map has rank>=64; adding the remaining rows cannot reduce rank. Therefore the conditional degree-nine rank is >=64-23=41 and dim H<=15. This is not a bound on degree-nine rank conditional on all degree-seven or degree-eight bits.

Here sum weights<=56*2^14=917504, and at most one word can have weight>47 because distinct words have weights summing <=94. The same convex chord now gives
S <= 2^15+3^28+(917504/47)(3^(47/2)-1)
< 32768+3^28+ceil(917504/47)*ceil(7*3^23/4)
< 2^56/20.
The last bound was verified by integer arithmetic below. Thus |F|<1/20 and the degree-nine allowed sign fraction, conditioned on every admissible degree<=6 labeled vector, is <11/30. The corresponding count is <(11/30)*10773*2^109 marked equations per fixed p. This is a new uniform degree-nine necessary filter, not an additional independent multiplicative reduction after the degree-eight sieve. In particular, the smaller aggregate bound in section 2 remains the best one here; the overlap of these two filtered sets is unresolved. No sign count determines the cubic character or exact Weil polynomial.

## 4. Checks, controls and remaining obligation

Same-coordinator written proof of affine character expansion, support-lift distance, shortened weighted Plotkin, convex chord and exact cubic point profile. Matched controls: c=0 gives a full independent binomial fiber and the moment 2^-n; identical dual columns are allowed, so no assumption of distinct columns is needed for the weight-sum bound; two distinct weight-29 words in length 30 have distance <=2 and are ruled out by d>=4; a weight-30 word allows weight 26 but not 27. For degree nine, the full weighted Plotkin length 976 through degree nine is not usable; the shortened 511-length subset has positive denominator. The allowed cubic profiles (x,y,z)=(0,56,0) and (18,2,36) pass the exact equation; (19,-1,38) violates nonnegativity. The degree-nine bound cannot be multiplied by the degree-eight bound because its conditioning is weaker. The two separate bounds do not prove simultaneous incompatibility.

Executed exact shell integer boundary checks (arithmetic verification of written inequalities, not a scientific simulation):
```bash
D=$((1<<30)); a=$((3**14)); b=$((3**13)); c=$((3**15))
[[ $((50*(8*28+120*a))) -lt $((28*D)) ]]
[[ $((50*(7*108+7*a*27+91*7*b))) -lt $((108*D)) ]]
[[ $((50*((7+c)*26+90*b))) -lt $((26*D)) ]]
D9=$((1<<56)); a9=$((3**23)); b9=$((3**28))
u=$(((7*a9+3)/4)); v=$(((917504+46)/47))
bound=$((32768+b9+u*v)); [[ $bound -lt $((D9/20)) ]]
```
All four assertions passed with bash set -eu; degree-nine conservative numerator 3239137282358585 < 3602879701896396. Run hash recomputed with printf/sha256sum over run-hash/v1, model=gpt-6.2, version=unknown, thinking=unknown: rh1-ff81d94ea8f923bf. Model GPT-6.2; exact build, effort, provider session ID, worker cap not exposed; peak one coordinator, zero delegates. rustc/cargo/gh not on PATH; no Rust or executable finite-field experiment, randomized inputs, concrete p/B, independent review, aggregate CI, target dispatch or frozen changes. No change to standing.

Next: bound the joint degree-eight/degree-nine weight-residue distribution conditioned on degree<=7, rather than multiply separate filters; seek a projected dual joint weight enumerator or explicit obstruction for a specified p/B and its unique cubic character. The coprime incidence <131, actual identity-bound geometry/full local module, independent review and general Jacobian realization remain open. Keep draft, no merge requested.
