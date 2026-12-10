# LFD-ECC2K130-JACOBIAN — exact chosen-unit and trace-numerator binding

## Scope and reconciliation

2026-12-10 UTC. Main AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, main ACTIVE 1e2f616d4f6df346c1d81f85dfeeb5409dd9860b and main canonical report fetched. Scoped docs, session-logs, experiments, experiment directory, .github and workflows AGENTS all returned 404. #165/#168/#173 merged; #523 sole open matching draft, base c480975d7b83d30c0636dcdfb4b0f159aafed122 and initial head 11b6062079567d75ad427a142361069fb4667639. Prior bounded writer released, claimed through ACTIVE-only f6c22de84089d0e9ab2bd1e718e359859eac3dfe. Exact lead search in knowledge/workspace found the recovery note only; dedicated research-KB/atlas service unavailable, no exhaustive novelty claim. Producer ppav_unit.py blob 9eecd45721f1e6acfeadff6c671c497d269700e3 and pinned explicit_ppav.json blob 8b81c7415eafe7dc98d05ba4b84bd616a13b5333 read. An attempted historical producer commit lookup 6198cb05b5ea4cda9c325dc0beab7f5a366d6302 returned 422; used live files instead. Local git ls-remote failed DNS; rustc/cargo/gh absent on PATH. Isolated authenticated remote branch instead of local worktree.

Reconcile the previous checkpoint's matrix-digest gap: the existing live exact-H v2 receipt (docs/session-logs/2026-12-04-jacobian-target-exact-h-v2-receipt.md, blob abf03d05ee80f3f2ea16f77e30485f4020cd79a1) already records independent Rust reconstruction of H and full principal-matrix bytes using the SAME archive blob. It records a downloaded/checked ZIP, 16900 integral entries, 33800 CRT checks and principal SHA256 4ab7dd31504657e5ad4f180a96dbd9e5838d4cfaeb9c7fe7fccde26b988b94a4 (run 47448133305, job 145442759620). Do not rerun or claim fresh verification of that artifact here. The missing upstream link is the actual chosen unit's expansion and m numerator; address both independently below.

## Exact denominator-cleared certificate

Write theta=zeta_7^3*zeta_131^75, alpha=zeta_7+zeta_7^2+zeta_7^4. In Q(theta), let U be the archived two-block polynomial with integer coefficients, expressed in 1,alpha over zeta_131. For chosen a and H={CRT(h,1): h=1,2,4}, verify the following exact identity, rather than reproducing the producer's multiplication and division by Phi_917:

    U * product_(a,h) (theta^h-theta^-h) = product_(a,h) (theta^(a*h)-theta^(-a*h)).

The denominator is nonzero and every factor ratio is the same normed circular unit as the producer (geometric sum). Thus this identity uniquely binds every archived U coefficient to the chosen factors, and the real-unit property follows from the product. The checker separately verifies the 69 distinct sorted admissible indices, subgroup, and exact 80-index sign correction using integer residues in the upper-alpha embeddings (the independently established negative set of m). It reads decimal integers as strings, never through floating-point JSON numbers.

Efficient exact check: work in the cyclic group algebra Z[C_917], but compute coefficients modulo 2^640 with ten u64 limbs. Multiplication by each binomial is two signed cyclic shifts. Expand alpha into its three monomials and map each term to theta^k by the unique CRT solution 3k=r mod7,75k=j mod131. Reduce both results to the independent tensor basis zeta_7^r*zeta_131^j, 0<=r<6,0<=j<130, by replacing the last power in either block with minus the sum of all earlier powers. The fields of coprime conductors are linearly disjoint, so this tensor basis is independent. The reduction sends each group monomial to coefficients in {0,1,-1}; each output entry's absolute value is bounded by the input group-ring l1 norm.

Why this is exact, not a probabilistic modular test: the parser caps absolute input coefficients at <10^120<2^400. At most 520 monomial terms give ||U||_1<2^410. There are exactly 207 binomials on either side, so the left norm is <2^617 and the right <=2^207. Every reduced difference is strictly less than 2^618 in absolute value, hence zero mod 2^640 iff literally zero. The +1 mutated constant control remains inside this bound. No CRT prime search or arbitrary-precision multiplication needed. The algorithm has a fixed 917-word (640-bit word) cyclic representation; no randomness, no timings claimed.

## Independent m numerator formula

Set z=zeta_131, beta=-1-alpha, X=z^2. Since (X-1)*sum_(j=1)^130 j X^j=131 in Q(z), we have

    131*m=131*alpha+(1+2*alpha)*sum_(j=1)^130 j z^(2j).

Reduce z^130=-sum_(r=0)^129 z^r. For r=0..129 let j_r=r/2 if r even, (r+131)/2 if odd. The constant block coefficient is j_r-65 and the alpha block coefficient is 2*(j_r-65)+131*[r=0]. The checker compares all 260 entries to these closed formulas; no matrix inversion or original polynomial division.

## Executed receipt

Rust source docs/session-logs/2026-12-10-jacobian-unit-binding.rs, commit 8b277e7191c1f195870276a24a3ba3302645c4b6, blob c9c5708f84e567d36aa84c0a2ba50bc6fa28c139. Append-only workflow .github/workflows/jacobian-unit-binding-receipt.yml at 28c5cdf72cc241c8e28da8bb5fe3e1ef84913808 pins source and archive blobs, Rust 1.85.1, 120s compile/run caps, 512 MiB virtual memory for execution, read-only checkout permissions. Exact command: rustc +1.85.1 --edition=2021 -O <source> -o <binary>; timeout 120s <binary> experiments/ecc2k130-weil-factor/explicit_ppav.json under ulimit -v 524288. Matched controls: a=1 gives 1 for full norm subgroup; a=2 with h=1 gives theta+theta^-1; +1 mutation of U rejected. All assertions including 80 signs and 260 m coefficients passed.

Hosted run https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/48570265284 job 149236066291 completed success at workflow head 28c5cdf72cc241c8e28da8bb5fe3e1ef84913808. Logs read and source pin/actual checkout/compiler identity 4eb161250e340c8f48f66e2b929ef4a5bed7c181 confirmed. Successful frozen checker step entails compile/run status 0 and source SHA256 recheck. Actual stdout:

    chosen=69 signs=80 unit_coefficients=260 denominator_cleared_identity=true m_coefficients=260 mutation_rejected=true

Artifact 16415189503, 1744 bytes, service-reported SHA256 2ba7b42897cf94b0fb4f2bac5ae8bfdac57316e1f2e011a53a6a127a473bab26, expires 2027-03-10. Upload confirmed; ZIP not independently downloaded this iteration. No aggregate CI or independent reviewer obtained.

## Disposition and next iteration

The concrete unit expansion and trace numerator are now bound by an independent algorithm. In conjunction with the prior same-archive exact-H v2 receipt and the 2026-12-10 independent local line certificate, the archived concrete principal form has a substantially improved arithmetic provenance chain. This is not new matrix execution, independent scientific review of all Deligne/positivity premises, or a Torelli verdict. Keep general realization open and cases I/III unchanged. Next seek a polarization-sensitive geometric discriminator on this bound representative, or an independent check of the remaining geometry/Deligne premises; retain global cycle and authorized containment/replay gates, no target dispatch. Do not repeat unit expansion or matrix-digest reconstruction merely because prior checkpoint omitted the older receipt.

Run report: GPT-6.2; exact build, reasoning effort, provider session ID and worker cap not exposed. Peak one coordinator, zero delegates; no override/delegation interface found. Run hash rh1-ff81d94ea8f923bf recomputed with Python hashlib from frozen run-hash/v1 text model=gpt-6.2, version=unknown, thinking=unknown. Decision: denominator clearing in cyclic group algebra with provably sufficient 640-bit residues, reuse existing matrix receipt, bounded hosted Rust due local DNS/compiler failures. Keep draft and release writer after publication; no merge requested.
