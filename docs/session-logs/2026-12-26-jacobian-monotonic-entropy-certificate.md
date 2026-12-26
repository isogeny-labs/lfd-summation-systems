# LFD-ECC2K130-JACOBIAN — monotonic entropy certificate
2026-12-25 Pacific / 2026-12-26 UTC. Written conditional refinement, no new measured support or general realization verdict.

## Custody
Main 0002a4a47eae4558e3044dd03a4c3c40015ce661; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief and main/branch ACTIVE and canonical sources inspected. Scoped docs and session-logs AGENTS 404. #165/#168/#173 merged; #722 sole open Jacobian draft at d3ce87e756a6bc85168a7777b2b203aa1fb8be65 before ACTIVE-only claim 6acc07ea92f36856df6ce373f6df655d22d942b4. Original panel job 160431446906 of run 51890774316 queued, zero artifacts at preflight. No duplicate dispatch. Pinned panel and CSV untouched. Workspace historical atlas search located older assessment, not current scientific evidence; dedicated KB interface not exposed. Public search returned adjacent lab pages, not new lead result. Local git ls-remote failed DNS (could not resolve github.com); rustc and gh absent. Connected branch publication, no local checkout.

## Proof
Inherit the exact [reverse-entropy bound](2026-12-24-jacobian-paired-norm-entropy-gap.md), blob 802525a2dc59423e0bd35dc63892c58d73946a74, with m=65, T=393/2, Q=6419/4, s=L^2, B(s)=(T^2-s)/4225, G(s)=(Q-s/65)^2/[343(T^2+s)]. If all paired eigenvalues are positive then 0<=s<T^2 and N<=H(s)^65, H(s)=B(s) exp(-4G(s)). Inherited norm lower bound N>2^106 and Holder s>=41203561/(2M); no additional positivity claim for the actual target.

**Monotonicity lemma on 20000<=s<T^2.** Put A=Q-s/65, D=T^2+s. Then 0<A<1605 and D>58000. Exactly
G'(s)=-(2A/(65D)+A^2/D^2)/343,
(log H)'=-1/(T^2-s)-4G'(s).
Each of 2A/(65D) and A^2/D^2 is strictly below 1/1000: 3210000<3770000 and 2576025000<3364000000. Thus -4G'<8/343000<1/20000, while 1/(T^2-s)>1/20000 since T^2<40000. Hence H strictly decreases throughout this interval. This replaces the iterative bootstrap by a single endpoint check; no assertion about monotonicity outside the stated interval.

**Endpoint at M=1002.** Set s0=41203561/2004. Then 20560<s0<20561 (2004*20560=41202240 and 2004*20561=41204244). Consequently A(s0)>1288, D(s0)<59175, and G(s0)>81/1000: 1000*1288^2=1658944000>81*343*59175=1644059025. Also B(s0)<18053/4225. The strict cubic Taylor lower bound at t=81/250 gives exp(t)>1+t+t^2/2+t^3/6=1.382156704>691/500 (exact terminating rationals). Hence
H(s0)<(18053/4225)*(500/691)<99/32,
where the final cross products are 288848000<289028025. The inherited exact inequality (99/32)^65<2^106 gives a contradiction for s>=s0. In particular all M<=1002 are conditionally excluded under these inherited hypotheses, improving the prior 994 cutoff by one admissible residue (M=2 mod 8). No assertion that a frozen row has M=1002. For M>1002, the existing 1/8 sixth-moment minorant gives sufficient rejection when 1002*(7M^2+14S)^2>=64*M^5; the previous threshold 994 remains sound. The new rule is strictly more permissive as a sufficient cut; do not change the frozen original classifier.

## Controls and limitations
The derivative comparison is only asserted for s>=20000 and s<T^2; a boundary with s=T^2 cannot have all pairs strictly positive. At M=1010 the Holder endpoint is lower than s0, so the proof does not extend by monotonicity alone; it is a non-certification, not a positive example. For constant c, the inherited entropy identity admits zero gap; no uniform decrement without hypotheses is asserted. Exact hand cross-products and derivative signs checked by this coordinator; no Rust run, new RNG, independent scientific review or target classification. Prior 994 proof not retracted; no frozen files or acceptance thresholds changed.

## Open threads / Run report
28/317 written conditional supports (3640 signed lifts), 426/585 conditional branches,159 unresolved,94 relaxed histograms,0 solver-certified full branches unchanged. The 994->1002 theorem is conditional on inherited Gram model, entropy and norm premises, not a general ppav obstruction. Next verify terminal original panel receipt and all 317 actual rows, then separately qualify existing moment overlay and versioned entropy overlay, reporting incremental counts (including M=1002 occurrence if any) and censors; independently review inherited norm/Gram and entropy arguments. Aggregate CI, official workspace index regeneration, general realization remain open. GPT-6.2, exact served build/effort/session/concurrency cap unknown, one coordinator zero delegates, one queued external job; no effort override or delegation interface. Run hash not recomputed. Keep draft, release writer after publication.
