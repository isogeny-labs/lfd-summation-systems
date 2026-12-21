# LFD-ECC2K130-JACOBIAN — cyclotomic scale sieve for maximal pair incidence

2026-12-21 UTC. Written conditional mathematical improvement for the original-E exact minimum (d,k)=(3,7), unsaturated E_B=7. No execution, support count, branch exclusion or general realization verdict.

## Custody

Live main canonical blob 2d227a130c9ef81da13cd161a0bcf926fd242adc, root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 (same on branch), goal_brief.py 3a3e94b050f1960a7ea721aea729f582f8885dfd read but not executed (no checkout). Scoped docs/AGENTS.md and docs/session-logs/AGENTS.md return 404. #165/#168/#173 merged; #700 current compatible open draft, sole matching open lead search, branch research/jacobian-moment-offset-20261220, prior head e791842f10650f6cf04b53da04e2c2cec1bbe396, prior ACTIVE 7cb9b2e8c7c030ba848a16c2d638046cfc087181 indicated released writer; tracking-only claim 0d9ecb036dd8c7de3dfa73f1041d1e16c0ffe9cc. Previous complement proof blob 0f0ad8aaa6ea72d7d3627edc066f853fc574cc4a read. Frozen inputs re-fetched: Rust source bac6cc13a00a5cbe57ea6f817d88675cca1da6c5, normalization/sign recovery 566b56530e08096b95e2db362ccb69eba73b5b0b, unsaturated receipt ef28dee21425b80abff434bd5a53b7f2fb5877d4, coverage manifest 8cc993ce2c351463618fc3d8b29c4f59a0851bdd. No prior unpublished result identified. Workspace #432 prior head 744f8d556f2b06b37234614847d1c0c228846817, index bc5df56b30faeb54abc75bf98a3a856711b62da6 (470 records and 297 open checkpoints on the lead record), tracking-only claim c6cac189c901d6d05de39384d58f926d1991ee71. Workspace main AGENTS c67ae22b2ae4561b1c0487bdc2900ad7bdfca688, branch AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57, scoped docs/results AGENTS 404, ROUTER 60de984b7fbd18fef83409ebda94f9564abc01e4. Historical survey f333372088d5594863730105a074b84431d4ebb9 retrieved; exact lead search in research-kb and crypto-autoresearcher returned no hits; dedicated KB/atlas tools not exposed, workspace docs/lead-atlas.md 404. Public web search on the named lead found related lab context but no newer same-lead evidence. Local git ls-remote failed DNS, rustc/cargo/rustup/gh unavailable; #704 merged and forbids hosted runner labels, no authorized self-hosted dispatch tool exposed. No new scientific execution. Connected isolated branch, not a local worktree.

## 1. Sharpen the necessary scale equation from degree 45 to six possible scales

The previous proof gives, for an eligible ordered ratio rho=r/s, s=t in F_131*, a necessary equation for incidence 24:
    
    beta*t^45 + alpha*t^7 - 1 = 0,

where alpha,beta depend on rho, not t. It follows from the unique formal complement sextic, whose scaled even coefficients are affine in t^38, and its seventh odd moment. We keep that proof and the prior incidence <=24 premise unchanged.

Since gcd(7,130)=1 and 7*93=651=1 mod 130, x=t^7 is a bijection on F_131*, with inverse t=x^93. Then t^45=x^25 because 45*93=4185=25 mod 130. Multiplication by x (nonzero) gives the equivalent equation

    alpha*x^2 - x + beta*x^26 = 0.

Define z=x^26. It belongs to the group mu_5 of fifth roots of unity, of cardinality five in F_131*. For a fixed z, the equation is the quadratic

    alpha*x^2 - x + beta*z = 0,     x^26=z.

A naive count is ten roots, but the Vieta constraint sharpens it. Suppose alpha,beta both nonzero and distinct roots x,y satisfy the same class constraint x^26=y^26=z. Vieta gives xy=beta*z/alpha. Raising to the 26th power, and using z^26=z, yields

    z^2 = (beta/alpha)^26*z, so z=(beta/alpha)^26.

Thus at most one of the five classes can contain two distinct admissible roots; all other classes have at most one. Repeated roots contribute at most one. Consequently there are at most six admissible scales t for any fixed rho, not 45. This proof is uniform over all alpha,beta.

Degenerate cases: if beta=0 and alpha!=0, the original equation alpha*x=1 has exactly one solution. If alpha=0 and beta!=0, beta*x^25=1 has either zero or five solutions by gcd(25,130)=5; equivalently each of the five quadratics becomes linear with at most one admissible root. Both coefficients zero give none. No division by a vanishing coefficient is used.

## 2. Global consequence and finite sieve

There are 128 eligible ordered ratios rho in F_131* minus {1,-1}. Every unordered eligible pair has two orientations, both counted in the incidence-24 set. Hence at most 128*6/2=384 unordered pairs can attain 24 (previous bound 2880). All other 8320-384 eligible pairs have incidence at most 23. Double count 21 unordered pairs per support:

    |F| <= floor((8320*23+384)/21) = 9130.

This improves the previous conditional bound 9249 by 119. It is not a measured count. No change to real-support, positivity, minimum or determinant feasibility; E_B=9 untouched.

The exact necessary scale sieve can be implemented without scanning 130 scales or relying on a general degree-45 root routine: for each rho, obtain alpha,beta from the existing complement coefficient system; enumerate five roots of unity z, solve the quadratic (or degenerate linear equation), keep nonzero roots with x^26=z, and map back via t=x^93. It is an exact solver for the inherited scale equation, not a sufficiency test for maximal incidence. At most six candidates per ratio then require the existing unique-sextic split, complement custody and actual support-incidence checks. No candidate enumeration or source change in this run; this is a postcondition/small independent audit for the frozen dual-arm Rust experiment.

## 3. Matched exact hand controls

- Exponents: 7*93=651=5*130+1; 45*93=4185=32*130+25; 26*5=130 and 26=1 mod5. The nonzero x assumption is indispensable for multiplying the equation by x and discarding spurious zero roots of polynomial reformulations.
- Two-distinct-root control: choose alpha=4, beta=-3, z=1. The roots x=1 and x=32 are distinct with x^26=1 (32=2^5); the quadratic is 4*x^2-x-3. At x=1 it vanishes; at x=32, x^2=107 mod131 and 4*107-32-3=393=3*131. Their product is 32=beta/alpha in F_131 and (beta/alpha)^26=1, confirming the exceptional-class rule. This is an artificial equation control, not an actual ratio's coefficients.
- Wrong-root control for the same alpha,beta: x=2 yields x^25=92 mod131 (2^10=107, 2^20=52, times 2^5=32 gives 92); beta*x^25+alpha*x-1=-269=124 mod131, nonzero. The class condition must also be tested on quadratic roots, not merely their quadratic equation.
- Degenerate controls: alpha=0,beta=1 yields exactly the five roots of x^25=1; alpha=1,beta=0 yields only x=1; both zero none. A repeated quadratic root is counted once.
- Integer check: 8320*23=191360; +384=191744; 9130*21=191730 and 9131*21=191751. The previous 9249 bound remains valid but weaker.

These are same-coordinator algebraic checks, not an independently executed test or scientific review. No RNG or timing; Rust 1.85.1, 512 MiB/90 s caps, all original input pins unchanged.

## Disposition and next action

94 relaxed histograms, 426/585 conditionally excluded branches, 159 unresolved, zero solver-certified unchanged. The exact e=7 normalized support count remains unknown. Do not use 9130 as a survivor count or as a general Jacobian obstruction. Qualify the existing frozen two-arm Rust checker on permitted isolated local/self-hosted infrastructure first. Verify actual support set equality, pair incidences <=24, <=384 unordered incidence-24 pairs, <=9130 total supports, and the unique sextic certificate on any actual incidence-24 pair. The five-class quadratic sieve is an independent optional postcondition for the inherited degree-45 equation; do not replace frozen source or qualification gates. Then independent receipt review and bounded real-sign completion. ICU/exact-reader/root/VIPR gates remain unchanged. No aggregate CI, solver, actual target geometry or independent review. General genus-130 realization open.

## Run report

Model GPT-6.2; exact served version unknown, thinking level unknown (not exposed); run hash rh1-ff81d94ea8f923bf (recomputed from the workspace run-hash/v1 canonical text with unknown version and effort). Provider session ID and concurrency cap unavailable; no delegate or effort control exposed. Peak one coordinator, zero delegates and zero execution jobs. Written proof only, no merge requested.
