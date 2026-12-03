# Equal-degree archived-span cross-check

2026-12-03 UTC. LFD-ECC2K130-SHORT-TRANSFER only. PR #367. Written proof cross-check, not scientific execution. The previous source-bound qualification receipt remains valid for its unchanged source. This does not change the frozen experiment.

## Exact specialization of the rank-two lemma

Let u,v be the two archived vectors in H, normalized to the same denominator, with q(u)=q(v)=A=1163 and additive target action a. Write B=q(u+v)-2A. The recorded normalized residues in REPORT.md are distinct, positive, and not opposite modulo r: the first is between 3*10^38 and 4*10^38, the second between 10^38 and 2*10^38, and r>6*10^38. Hence a(u), a(v), a(u+v), a(u-v) are all nonzero. This uses the previously qualified archive residue replay, not a new numerical degree calculation. Multiplication by the common denominator 263 preserves these nonzero tests modulo r. Positive definiteness and equality of degrees imply that rational dependence would force u=+v or u=-v; the residues exclude both. Thus the rank-one branch is impossible for these frozen archives if the replayed premises hold, and |B|<2A.

For independent equal-degree vectors, put b=|B| and choose epsilon=1 for B>=0, -1 otherwise. For integer x,y set s=x+epsilon*y and t=x-epsilon*y; then s,t have equal parity, and

q(xu+yv)=((2A+b)*s^2+(2A-b)*t^2)/4.

If s=0 and the vector is nonzero, t is a nonzero even integer, and q>=2A-b with equality at u-epsilon*v. If |s|=1, t is odd and q>=A. If |s|>=2, q>=2A+b>=A. This proves that the exact nonzero minimum in the generated span is min(A,2A-b). Both a basis vector and the minimizing signed difference have nonzero target action, so the same expression is the exact target-preserving minimum for these archived vectors. No minimizer/action ambiguity remains within this generated span.

In particular, the existing ignored Rust calculation must agree with

    d_min = min(1163, q(u+v), 4652 - q(u+v)).

The identity follows from q(u+v)+q(u-v)=4A. The restricted degree-58 event is therefore equivalent to q(u+v)<=58 or q(u+v)>=4594. The calculation still must evaluate the cross degree from the frozen model, verify membership and action, and satisfy the full existing bounded predicate for any qualifying witness. The expression is a separate mathematical cross-check for the already implemented reduction, not a measured value or a replacement for the verifier. No claim on the saturated span or full lattice is implied.

## Checks, scope and next action

Coordinator reviewed the algebra by splitting s=0, |s|=1, |s|>=2; checked the residue inequalities against the exact decimal strings in REPORT.md; checked the equal-degree dependence argument against positive definiteness and the existing rank-two lemma. No new scientific computation, Rust execution, random seeds, timing runs, or independent review. No code or frozen inputs changed. Retain the qualified ignored test, existing resource ceiling and applicable admission. Next: execute the unchanged pinned test on an admitted Rust 1.90.0 runner, compare its output to the independent closed-form identity, retain raw output/exit status or censoring, then assess the restricted outcome before any broader search. A degree-58 full-lattice witness remains unresolved; the genus-130 Jacobian realization, actual evaluatable map and whole-method improvement are distinct open gates.

## Run report and custody

GPT-6.2; reasoning effort and agent concurrency cap not exposed; peak one coordinator, no delegated workers or independent reviewer. Main dc4f2feaa050c0180cddd3b52269fb8466cf6ac8; main ACTIVE 8971a039ed318919e0cd40e9ac4d23196c967664; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; scoped docs/experiments/parent/lead/verifier/tests AGENTS 404. PRs #133/#134/#136/#164/#170/#174 confirmed merged; live search returned #367 as matching active draft. Prior head ceec407b57f19a7939e3117bccb679290a2be797, branch ACTIVE 6ac4ca72ba94c8f4f7d2bb70e525b98fc75173d0 writer released; tracking cbe7f23870e943acdc5653a5df43e8ee7fbc466f. REPORT 8f00d42adeb394b0234e8682bfcae2bb9974dc7a, latest located session 2026-11-28 be9ac2050694067e1efa57bf9b6704c9ca39bb8f, preflight 26c266b1d2ede5a819ae266454e295c5b78a29b5, qualification receipt c9d5a10e7dd18e3c46d82c71982a6c851910ab96, unchanged test a3565080dcfd95d3110cd63ea8c806e17c9bd1ea. Workspace AGENTS 46e1c6820c4d135bf115bc33e9d61790fd86fe14; index 0a957951a5bed1196592da53002472d6199f7d63 has no exact-lead entry and no landed numerical result to index. Research-KB README d49407ff63d4738f83831757ce5f9ffc255be1a6 and knowledge ACTIVE 598bac7f7ee43f7a4ea88d7ad7ff8a97d03cd017 reviewed; live KB/atlas and runner/agent tools absent, org code search fallback not exhaustive novelty clearance. Local command -v rustc cargo gh git returned git only; git ls-remote HEAD exit 128 (Could not resolve host: github.com). No admitted execution environment available. Connected GitHub isolated branch used, no paid compute. No new numerical result; keep draft and release bounded writer.
