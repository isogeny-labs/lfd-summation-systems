# LFD-ECC2K130-JACOBIAN — exact scalar entropy relaxation boundary

2026-12-26 UTC. Written negative certificate for the scalar relaxation, NOT a Gram completion, polarization, Jacobian, or target exclusion.

## Custody and question

Main 0002a4a47eae4558e3044dd03a4c3c40015ce661; AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615 (same branch), docs and session-logs scoped AGENTS 404. Main canonical b5955a0ad954aa779c1f8ed5f5e22b08d1887f40. #165/#168/#173 merged; same-lead live search #722 latest open draft, prior head c2c9ed3ccd6ceac26d49d24e5a70f6995888d56f, ACTIVE-only claim 1dde0b3eb3ca79cb2642001c64959d5ffa01fa4d. Older entries not live ownership. Prior sextic proof blob 6d1d9cbbcb3e8ce5b9487c9a0523a1cb96f919a1; paired entropy definitions blob 802525a2dc59423e0bd35dc63892c58d73946a74. Workspace #936 open draft bf404c59740526fde63a28c9ad03312e40e450fc. Research-kb README 26c5d3324bb74cab6fbbeededd67dc01d6363104 accessible; exact lead PR search empty, crypto-autoresearcher exact code search empty, standalone atlas repo 404; dedicated catalog interface unavailable. Public search returned adjacent lab material only. Local git ls-remote DNS failed; rustc and gh absent. Connected branch used. Panel 51890774316 job 160431446906 queued, zero artifacts at both checks. No duplicate dispatch.

Question: can stronger universal relative-entropy inequalities alone advance the 1026 cutoff to the next admissible M=1034 using only Holder, the scalar weighted triangle bound, uniform reference probabilities and necessary norm lower bound? Acceptance: exhibit exact strictly positive rational probability vectors satisfying these scalar conditions but with norm above the required bound; falsification if any exact comparison fails. No frozen input changes.

## Counterexample to sufficiency of the scalar relaxation

Use m=65, T=393/2, Q=6419/4, C^2=343, ell=146505763881528721. The inherited relaxed requirements are s=L^2 >= 41203561/(2M), 0<=L<T, U=T+L,V=T-L, B=UV/4225, u_i=1/65, p,q positive probability vectors, d_p=||p-u||_1, d_q=||q-u||_1,
U*d_p+V*d_q >= 4(Q-s/65)/sqrt(343), and N=B^65 exp(-65(KL(u||p)+KL(u||q)) >= ell*131^7.

Choose M=1034, L=3529/25, s=12453841/625, U=16883/50,V=2767/50. In p choose 50 coordinates of mass (1187/3250)/50 and 15 of mass (2063/3250)/15. In q choose 36 coordinates of mass (629/1300)/36 and 29 of mass (671/1300)/29. All masses strictly positive and sum to one. The deficits in the first groups yield d_p=101/125 and d_q=7/50 exactly; the choice of group alignment is immaterial for the scalar constraints.

Holder holds strictly: 12453841*2068 > 41203561*625. The weighted sum W=4384013750/15625000 is positive; E=6419/4-s/65 is positive, and exact cross-products give 343 W^2 > 16 E^2. Thus the weighted scalar inequality holds with strict margin.

No logarithm approximation needed: N=(UV)^65 * (1187/162500)^50 * (2063/48750)^15 * (629/46800)^36 * (671/37700)^29. Exact integer-power cross products give

    B^65 > N > (311/100)^65 > ell*131^7.

This is a strict feasible point of the *scalar entropy relaxation* even when the actual KL values are used, not just the sextic bound. Every valid universal KL lower bound must be <= the actual KL at this point. Consequently no improvement consisting solely of replacing the KL inequality or tightening its numerical minimization can prove exclusion of M=1034 from these scalar hypotheses. This does not show the weighted scalar optimum or the full panel boundary, and does not establish actual M=1034 occurrence.

## Scope and controls

The vectors are not asserted to have c_i=|b_i| for any inherited frozen support, to satisfy sum c_i^2=Q, the individual deviation bounds, exact pair matching, signed cyclotomic structure, norm integrality or Gram constraints. N here is a positive rational relaxation value, not a claimed algebraic integer. Any such additional constraint could eliminate this point; this is precisely why scalar-only entropy refinement is insufficient. Existing 1026 certificate is not contradicted (the witness has M=1034 only); constant p=q=u gives the expected zero entropy AM-GM equality but fails the positive weighted deficit condition here.

Same-coordinator exact BigInt rational arithmetic check: 12/12 assertions true (Holder, positive V, both probability sums, both exact distances, positive E, squared weighted inequality, two strict norm comparisons, strict AM-GM, all group masses positive). The exploratory decimal values were not used in the proof. No Rust scientific target computation, randomized run, independent review, new dispatch or frozen contract changes. No measured exclusions or scientific standing changes: 28/317 written conditional supports, 3640/41210 signed lifts, 426/585 conditional branches,159 unresolved,94 relaxed histograms,0 solver-certified full branches.

## Open threads / Run report

Next: verify terminal frozen panel receipt and compare all 28 certificates. For further analytic progress retain coordinate-level pairing and second-moment information lost in the scalar triangle relaxation, rather than iterate universal KL coefficients for the next cutoff. Separately qualify existing overlays, preserve censors, independent review and aggregate CI. General realization open. GPT-6.2, build/effort/session/cap unknown; one coordinator, zero delegated workers, one queued external job. Run hash not recomputed; no exposed effort or delegation override. Keep draft, release writer.
