# Exact rank-two target-preserving minimum: archived-span preflight

Lead LFD-ECC2K130-SHORT-TRANSFER only. 2026-12-02 local / 2026-12-03 UTC. Successor to merged #358. This is a written, conditional lattice lemma and bounded experiment preflight, not a computed minimum in the pinned lattice. The 17/17 verifier qualification is inherited, not rerun.

## Lemma (proved, subject to pinned lattice/action identification for its application)

Let H be an integral positive-definite degree lattice, with degree quadratic form q and additive action a into an abelian group. For independent u,v in H, take S=Zu+Zv (the generated span, not its saturation in H). Define A=q(u), C=q(v), B=q(u+v)-q(u)-q(v). Then q(xu+yv)=A x^2+Bxy+C y^2, with A,C positive integers, B integral and 4AC-B^2>0.

Unimodular basis changes give a reduced basis e,f with coefficients A',B',C' satisfying 0<A'<=C' and |B'|<=A'. For completeness, shear v by subtracting k*u, with k a nearest integer to B/(2A), to make the new cross coefficient B-2kA satisfy |B-2kA|<=A. The new C is C-kB+k^2 A. If C<A, exchange the basis vectors and repeat. Each exchange strictly decreases the positive integral first degree; after a shear without exchange the reduction conditions hold. Track the unimodular basis change and action under every operation. Ties in nearest integer may be resolved toward the smaller integer; no randomness is required.

For y=0 and x nonzero, q>=A'. For |y|=1, q>=C'+A'(x^2-|x|)>=C'. For |y|>=2, completing the square gives q>= (C'-B'^2/(4A'))y^2 >= (C'-A'/4)y^2 >=3C'. Thus A' is the exact minimum of q on S minus zero, and C' the exact minimum among vectors with nonzero f-coordinate.

Consequently the minimum of q on {w in S: a(w)!=0} is:
* A' if a(e)!=0;
* C' if a(e)=0 but a(f)!=0, since any nonzero-action vector then has y!=0;
* nonexistent if both actions vanish.

These conclusions need neither a distributional assumption about target actions nor a comparison of upper bounds on H and ker(a). The proof holds for arbitrary additive target groups. In the actual application the pinned target action and degree have the previously established conditional module/polarization interpretation.

Rank-one caveat: if two nonzero equal-degree archive vectors are dependent over Q, they equal each other up to sign by positive definiteness and homogeneity. Their generated span then has that same minimum, with target action decided directly. A zero discriminant must use this separate case, not the rank-two reduction. A negative discriminant contradicts the claimed positive-definite model and is an error, not an experimental miss.

## Restricted discriminating experiment (not executed)

The initial fixed arm is the two distinct archived numerator vectors U0*263 and F0, from UNIT_RESULT.json and FULL_RESULT.json (both recorded degree 1163). The flag-1 counterparts are matched duplicate-archive controls, not extra independent samples. First check original archive byte pins, degree and action via the qualified model-bound harness; then compute the third exact degree q(u+v), handling zero sum explicitly rather than calling a positive-degree predicate on zero. Construct the binary form and apply the lemma. Track the unimodular transform; recompute both basis degrees and cross coefficient from original coordinates at the end; check determinant of the transform is +/-1, reduced inequalities, full-lattice membership and the two action evaluations. Use the existing separately ordered Cartan contraction and independent generator-based membership where applicable. Do not trust scalar degrees from the search. A nonzero-action minimizer with q<=58 must pass the complete qualified degree-58 predicate; otherwise report the exact restricted minimum and distinguish it from the full-lattice minimum. If a candidate is zero action or there is no target-preserving vector in a tested span, retain that outcome. The restriction can miss vectors outside S, including vectors in its saturation.

Preflight design choice: start with this one deterministic span, before considering any expanded family of spans or new lattice reduction. This is a small finite control, not a claim that rank-two spans are sufficient. No random seed is needed (no stochastic decisions); no changes to the frozen model, archive or qualification contract. Implement the new arithmetic in Rust with the existing lockfile and Rust 1.90.0; use exact integer arithmetic throughout. Do not execute a new experiment until its applicable admission/resource limits are confirmed. Proposed ceiling for this initial control is no more than the existing 120-second verifier test cap, not authorization to allocate new compute. Record exact command, inputs, outputs, exit status and any censoring; a timeout is not evidence of absence. No timing comparison proposed.

## Custody and checks actually performed

Main snapshot 9b313d677011c002027ab7dc9acff8a330581976; main ACTIVE blob 3701897ffd29a92c8d8caee51b26ce39cb31c6a4, prior writer released. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; scoped experiments, parent, lead and verifier AGENTS returned 404. PRs #133/#134/#136/#164/#170/#174/#358 read live and confirmed merged; exact-lead open PR search empty before new tracking draft #367. Tracking head 429c511d59d54a68e95eab681ccc95f2c061a2cc. No other lead modified. Connected GitHub branch in lieu of local worktree.
 
Source: REPORT.md 8f00d42adeb394b0234e8682bfcae2bb9974dc7a; FULL_CONTROLS.json 4282138245613960d110fdceae772898495627af; FULL_RESULT.json 1e7b72156a9ca303241f769dbec7db439073da56; full_lattice.py 481aa4712e9df3398af4d4a6414be28e902bfa16; verifier tests/model_input.rs 6fa2de454319d37b9d14c1772d06927f5e84c694; bounds proof 24be90b3d05122e2608f507f61287aea2fd69bfc; qualification receipt 2fd7e9feb5028423721c1133f0065962fcb01496; session 2026-11-28 be9ac2050694067e1efa57bf9b6704c9ca39bb8f. Archive U0/U1/F0/F1 identities inherited from qualified test source; no new arithmetic replay. Source-level review and written derivation only; no Rust code or numerical test was run. Local command -v rustc cargo gh git returned git only; git ls-remote failed Could not resolve host: github.com. No paid compute, experiment admission, independent reviewer, or benchmark.

Workspace AGENTS 46e1c6820c4d135bf115bc33e9d61790fd86fe14; results index 0a957951a5bed1196592da53002472d6199f7d63 inspected, no exact-lead entry or new landed result eligible for promotion; lead-testing registry c001cf0a8f2a60784837684940acaa82faab0bbe is the relation-method registry, not a new SVP admission; seed policy 3b7ad9cf36a86e1e4d059d9f6e3c6b981a620d07 read. KB README d49407ff63d4738f83831757ce5f9ffc255be1a6 and knowledge ACTIVE 598bac7f7ee43f7a4ea88d7ad7ff8a97d03cd017 read. Live KB/atlas tools absent, no exhaustive prior-art clearance. GPT-6.2; exact model effort/concurrency cap not exposed; peak one coordinator; no worker delegation or independent review; run hash unavailable.

## Disposition

Degree-58 target-preserving witness remains open, not proved by this lemma. No genus-130 Jacobian recognition, evaluatable map, or end-to-end improvement. The lemma proves an exact restricted minimum criterion, not the actual value for the frozen inputs. Next action: implement and qualify the deterministic two-archive-span calculation with exact degree, transform, membership and action checks under confirmed admission and toolchain, preserve its result or censoring, then decide whether a broader search is warranted. Keep draft, release bounded writer, no readiness/merge requested.
