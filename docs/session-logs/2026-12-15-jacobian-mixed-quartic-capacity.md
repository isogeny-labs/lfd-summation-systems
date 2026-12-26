# Mixed-category common-lift capacity envelope

LFD-ECC2K130-JACOBIAN, 2026-12-15 UTC. Conditional written aggregate theorem for the widest (64,68) fixed determinant trigonal marked-table model; not a general Jacobian exclusion.

## Custody and scope

Research #523 predecessor cee6e0961fffd0c6d92cd39e1aa62bdb51f1601c, main c480975d7b83d30c0636dcdfb4b0f159aafed122, ACTIVE claim 4f4ebac4bd59c3d070eabd63d8f0cba0bca31d53; workspace #432 predecessor 1a20f7aaec02b43406f99a02cda566434edea4cf, main 1c1166fd3a1bad5e3e086aca791dfe57375112e3, ACTIVE claim 72b50f03c43b16a4ba74c755133ebd9677be71df. #165/#168/#173, stale #474/#436 confirmed merged; exact-lead PR search yielded #523 only. Both draft heads and released writer markers checked before claim. Root research AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 on main and branch, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; scoped docs/session-logs instructions 404. Workspace main AGENTS f424667ae419767404f759858daeb9c525eabc59, branch a5f308e46747341cedbd1ce42659dd0d22075e57, results scoped AGENTS 404, router 60de984b7fbd18fef83409ebda94f9564abc01e4. KB README 94edb76b4993a96d20c02509fd8db0a98644c832, knowledge README 4940005baa03a770032dbb82d131a17548a83831, workspace lead-distillery LEADS ed379e7894915590339d0b0c2006779f0d2601c1 inspected; exact-lead searches in KB, knowledge and crypto-autoresearcher returned no hits; dedicated KB and atlas interfaces unavailable, no comprehensive novelty claim. Local git ls-remote failed DNS (exit 128), rustc/cargo not on PATH; connected isolated branches used. No new randomized or scientific computational treatment, no frozen contract change or target dispatch.

Inherited premises: quartic profile 34f88dac7e83131b05477ce17900866f13f8f8f5, cubic aggregate 9fff52faa827d6647634c9194375d55258923978, previous quartic ceiling 2a6413b6d2672c7797ac3ec63a7561ecf2c5a099, V3 execution receipt 3a537a00db985b1748c16fa892f512539d6f4580 and custody 84ef1fe90172ad18b9f5f863607a72d5d1557f09. Chose the next mixed-category bound after the verified small cubic analogue, not new experimental execution.

## 1. Capacity argument on the actual common lift set

Fix the entire first column and passing low-place/infinity jet. There are N_delta=8 or 32 common lifts for delta=0 or 1. At each quartic place write Z for V=0, C for V nonzero and c=P/V^2 cube, N for V nonzero and c noncube (N as a category is distinct from N_delta). For every passing lift exactly one of the three places is split (S), exactly one transposition (T), exactly one inert (I). Thus if S_i,T_i,I_i are the respective local counts on the *same* lift set, the joint number J cannot exceed min(N_delta, sum S_i, sum T_i, sum I_i) or the cubic-pair upper count. No independent events or free choice of the placewise residues is required.

For delta=0 injectivity of the quartic affine hyperplane in the 16 residues gives upper capacities (S,T,I) Z=(8,8,0), C=(1,8,3), N=(3,4,7). The T caps are from the inherited slice formula; using 7 rather than a sharper inert cap in the N category is harmless. For delta=1 surjectivity with two preimages gives exact capacities Z=(16,16,0), C=(2,24,6), N=(6,12,14). Thus the following conservative cap table holds for all jet offsets:

| Unordered category multiset | delta=0 cap out of 8 | delta=1 cap out of 32 |
|---|---:|---:|
| ZZZ | 0 | 0 |
| ZZC | 3 | 6 |
| ZZN | 7 | 14 |
| ZCC | 6 | 12 |
| ZCN | 8 | 20 |
| ZNN | 8 | 28 |
| CCC | 3 | 6 |
| CCN | 5 | 10 |
| CNN | 7 | 14 |
| NNN | 8 | 18 |

Each entry is the min above applied to the stated upper or exact capacities. In particular ZZC has only one possible inert place, at most three local inert residues, regardless of the split/transposition behavior of the two zero places. CCN has only five unrestricted split residues in total, hence at most ten actual common lifts with a split fiber in delta=1. These constraints do not assert attainable counts.

## 2. Integrate the pointwise minimum, not the product of marginal probabilities

Write z=1/17, c=16/51, n=32/51 for the normalized quartic residue category masses, as in the preceding degree-22 weighted law. (Here c denotes a probability, not the local cubic constant.) The main-law probabilities of the five mixed cases that can lower the old envelope are
 p_ZZC=3 z^2 c; p_ZZN=3 z^2 n; p_ZCC=3 z c^2; p_CCN=3 c^2 n; p_CNN=3 c n^2.
The multinomial weights follow only from the CRT residue main law, not independence of splitting events.

For each first column retain the cubic envelopes u0=(3+e)/8 and u1=(1+a1*a2)/4 from the previous theorem. Replace each by min(u_delta, capacity/N_delta). The previous proof already imposed the CCC and ZZZ caps. For all other categories not in the five listed above the capacity does not lower the cubic envelope. For ZZC, delta=0 reduces u0 by e/8 and delta=1 reduces u1 by u1-3/16 (always positive). For ZZN and CNN, delta=1 capacity is 7/16, for ZCC 3/8, and CCN 5/16. No other delta=0 tightening.

Under the cubic residue main law, a_i has mass 1/9 at 1, 32/63 at 1/2, 24/63 at 0. Its masses sum to 1 (7+32+24=63). Therefore a1*a2=1 has mass 1/81, =1/2 has mass 64/567, and =1/4 has mass (32/63)^2; remaining mass at zero. These yield u1 values 1/2,3/8,5/16,1/4 respectively. No offset or Walsh sign is assumed random. The expectation of (u1-7/16)_+ is 1/1296; of (u1-3/8)_+ is 1/648; of (u1-5/16)_+ is (64/567)/16 + (1/81)*3/16 = 4/567+1/432. For ZZC use E[e]=71/567, E[u1]=2249/7938. In the CRT main law the cubic and quartic category variables factor, so the resulting decrement from the previous combined envelope U is exactly

 D = [ p_ZZC*(142/4536+2249/7938-3/16)
     + (p_ZZN+p_CNN)/1296
     + p_ZCC/648
     + p_CCN*(4/567+1/432) ] / 3.

Here U=(1-z^3)*313/882 - c^3*(142/4536+2249/7938-3/16)/3 is the preceding ceiling before error. Every term in D is positive. This is a decrement in an upper envelope, not a measured or guaranteed rejection fraction of actual tables.

## 3. Uniform aggregate bound

The new per-V functions remain in [0,1], so the inherited degree-22 residue law still has per-degree absolute error <=30,146,560. The same 61 nondeficient terms and doubled deficient term give error <=63*30,146,560+1=1,899,233,281 before multiplication by 2^68. The same F=9*2^131 and low count estimate |T_low/F-1/81|<2^-54 give

 T34/T_low < U - D + 2^-28.

Indeed the main envelope in T34/F is (U-D)/81 and the inherited error <2^-35; 0<=U-D<1 since it is the average of nonnegative pointwise envelopes. The ratio estimate uses exactly the previous slack. Approximate decimal ceiling 35.27% (previous about 35.35%); the rational expression is authoritative. Strict improvement follows from D>0 irrespective of decimal rounding. No lower bound, no exact number of unmarked curves, no elimination of the full trigonal family, and no general Jacobian verdict.

## 4. Written positive/negative controls and next gate

Capacity controls: ZZZ has zero inert capacity; ZZC cannot exceed 3/8 or 6/32 even if the zero-place S/T bits are complementary; CCC cannot exceed 3/8 or 6/32 even if split supports disjoint; CCN delta=1 cannot exceed (2+2+6)/32. Coincident local split sets can only decrease that union. ZNN has a cap above the cubic maximum, so do not subtract merely because a mixed category occurs. At u1=5/16 in CCN the decrement is exactly zero; at u1=3/8 it is 1/16; at u1=1/2 it is 3/16. For delta=0 ZZC equal polar gives 1/8 decrement and unequal gives zero. These are hand-checked identities and inequalities, not executed Rust controls or independent review.

Next bounded step: freeze a deterministic Rust 1.85.1 replay of all ten category caps and all cubic envelope labels, and qualify on actual small fixed-P common lifts that include the quartic profile (degree-19 cubic analogue alone does not give full independent quartic coverage). Derive any additional restrictions using actual correlations, not products; full integer Weil match and actual target tuple remain open. No fresh scientific execution, independent reviewer, aggregate CI, standing change or target dispatch. Model GPT-6.2, exact build/effort/provider session ID/concurrency cap not exposed; peak one coordinator, zero delegated workers, no effort override or delegation interface; run hash not recomputed. Keep draft.
