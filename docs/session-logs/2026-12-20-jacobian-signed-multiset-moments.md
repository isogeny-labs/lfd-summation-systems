# LFD-ECC2K130-JACOBIAN — signed-multiset Newton moment obstruction

2026-12-20 UTC. Conditional written theorem plus authenticated prior-run receipt comparison for the frozen original-E exact root. One additional branch (3,9) excluded; not a verdict on the weaker rounded LP, an actual ppav, or the general Jacobian realization question.

## Custody and scope

Default main PR base c480975d7b83d30c0636dcdfb4b0f159aafed122; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read; scoped docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404. #165/#168/#173 merged, #523 open draft at preflight 4d9ac4416e3058becd39fc4646d4e38c9a9c9f06, same-owner released writer claimed at 76f1ad0e847f593d3dec52207299ac2aab6139b7. Main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01, draft canonical baf61d1d432455471b887ec7e0c9bb822d00634c. Workspace #432 draft at 43e4e88b2ec3885dae7ea0840a8ba3ef2c4efa23, claim f0ff48c456bba9137ba2b2892c2338f2525a2ff5; AGENTS f424667ae419767404f759858daeb9c525eabc59, ROUTER 60de984b7fbd18fef83409ebda94f9564abc01e4, recovered theta custody note 7a79fe33ca29674af5a3462223e3b2acd8cc269f, branch index 41ff57ad6077e701333cbe9d03f1b65bb30d2495 and main index bc0a15e2a12ce578c3a35cab7d457803b6be2cb0 read; scoped results AGENTS 404. Exact-lead searches in research-kb, knowledge, crypto-autoresearcher returned empty; atlas README 404 and dedicated KB/atlas tool unavailable. Public search on Fourier moment constraints performed; no imported theorem or novelty assertion. Canonical scan found no prior signed-multiset Newton bound. Local git ls-remote failed DNS (exit 128); rustc/cargo/gh not on PATH. Isolated connector branches, no local worktree.

Frozen sources: moment theorem [three-pair moments](2026-12-18-jacobian-three-pair-moments.md) a62e5ab0560709a7c7fe2a6c0136477101c1edc1; [exact root](2026-12-18-jacobian-exact-feasibility-kernel.rs) 0a747e96888806b81562fbba94c8f6538e7f8750; [paired packing proof](2026-12-20-jacobian-paired-spectrum-energy-cutoff.md) 611740617fb21158d5a3ad730fbc0c739409cd67; [executed Rust](2026-12-20-jacobian-paired-energy-coverage.rs) 88b3905f2b500ab1f0f631dceacdee0e9fb272bd and [receipt](2026-12-20-jacobian-paired-energy-coverage-receipt.md) 8214ace206a8d6a9c47d102b3120953ac34717e8; unchanged manifest 8cc993ce2c351463618fc3d8b29c4f59a0851bdd.

## 1. New exact necessary condition

Let k in {1,3,...,129} be the inherited first nonzero ramified moment order, with M_s=sum(j^s B_j) mod 131 for odd s, j=1..65. In particular M_s=0 for odd s<k and M_k!=0. Put L=sum |B_j| and E=sum B_j^2. Then

    L >= k, E >= k, E == L == d (mod 2).

Proof: work in F_131. Form the multiset of L nonzero residues consisting, for each j, of |B_j| copies of sign(B_j)*j. There is no pair of opposite residues in its support: j and h in 1..65 cannot sum to 131, and a single coefficient has a single sign. For odd s its power sum p_s is exactly M_s. Suppose L<k; since M_k!=0, L>0. Then L<=128 and each 1,...,L is invertible modulo 131. Write e_i for the elementary symmetric polynomials of the multiset, e_0=1. Newton's identity i e_i=sum_(s=1)^i (-1)^(s-1)e_(i-s)p_s implies e_i=0 for every odd i<=L by induction: odd s terms vanish by p_s=0; even s terms have odd i-s<i and vanish by induction.

If L is odd, e_L=0 contradicts the product of nonzero residues. If L is even, the monic polynomial prod(X-r) has only even powers, so every root r has its opposite -r as a root (including multiplicities), contradicting the sign-disjoint support. Hence L>=k. The integer inequalities B_j^2>=|B_j| and B_j^2==|B_j|==B_j mod 2 establish the energy bound and parity using the inherited row sum. This strengthens the earlier support count m>=(k+1)/2 without replacing it. For even d, k odd implies E>=k+1.

The proof needs only odd moments, not the earlier even moments or exact spectral tests. It does not divide by an integer >=131; if L>=k the conclusion already holds. Repetitions from |B_j|>1 are essential and allowed. No assumption of distinct multiset roots is used. Scope conditional on inherited original-E moment identity, row sum, positivity and collision norm bound for the subsequent exclusion.

## 2. Matched deductive controls

- Sharp odd boundary: B_1=2, B_2=-1 has multiset (1,1,-2), p_1=0, p_3=-6!=0 mod 131, L=3=k, E=5. Its polynomial X^3-3X+2 is not even; do not reject equality L=k.
- Odd impossible low mass: L=1 gives nonzero p_1; L=3 with p_1=p_3=0 gives e_3=0 in characteristic 131, impossible for nonzero roots.
- Even impossible low mass: L=2 with p_1=0 forces opposite roots; this cannot occur in the encoded support. Artificial multiset (1,-1) shows why allowing both signs independently would invalidate the argument.
- For k=1 no new restriction beyond nonreal mass. Large L>=131 is not fed into Newton inversion. Zero coefficients excluded from the multiset.

These are written same-coordinator checks, not executed new Rust or independent scientific review.

## 3. Reuse of already executed exact comparison receipts

Read terminal hosted job 156195894887, run 50620202118 (source checkout 0695072f5ba9519f36ffea8d144a49707754438c, source hash 88b3905f2b500ab1f0f631dceacdee0e9fb272bd pinned by the workflow). The prior exact Rust run used 1.85.1, passed 2/2, and logged the full energy-case comparisons. No numerical recomputation or changed solver treatment this iteration. Metadata-only JS filtering matched the 170 ordered retained rows against the immutable manifest, extracted each preceding group of case records by its declared case count (excluding 30 control records), checked each group key/count, number of surviving cases and unique terminal tail retained, and compared the original cut/overlay flags. Total 2057 cases.

For an exact-energy case E<k the new theorem deletes it even if the determinant bound did not cut it. All E>=k cases retain their original decisions. The uncapped tail is always retained even when its start is below k, since it covers arbitrary larger energies by energy scaling. This conservative reuse avoids assuming the tail's representative energy is the only admissible value. Across all 170 retained rows, 702 finite case records become inadmissible, including 652 previously non-cut finite records. Eight prior excluded rows remain excluded. Exactly one additional row has no survivor: (3,9). The other 161 previously unresolved rows retain at least one non-cut case (not evidence of feasibility). No numeric comparison was recomputed.

Specific (3,9) exact prior log rows, abbreviated only to energy / comparison / tail:
    E=5 Greater false (sole survivor; forbidden by L>=9)
    E=7 Less false (also forbidden)
    E=9,11,13,15,17,19,21,23,25,27,29,31 Less false (each strict norm cut)
    E=33 Less true (covers every larger admissible odd energy)
The recorded c_upper_micro for E=9 is 1682044, and tail E=33 is 1697945. In particular no new numerical precision or floating-point decisions are used. All surviving possible energies for (3,9) have already been strictly excluded by the old executed packing comparison, establishing conditional infeasibility of the original exact branch.

New standing: 424/585 conditionally excluded, 161 unresolved, zero solver-certified. No change to previous scoped closures, weaker rounded relaxation, actual geometric realization, rarity heuristic or kernel-field retraction.

## 4. Next iteration and Run report

Implement a separate pinned Rust overlay with the new parity-adjusted energy floor (rather than editing frozen prior source/manifest); for k>33 use its actual new energy floor for the uncapped monotonic tail rather than reusing the earlier weaker tail bound. Verify all controls and retain censors, equality and previously surviving branches. This is a new treatment, not a repeat of the completed old sweep. Consider signed-multiset polynomial even/odd decomposition constraints if the revised tail is nondiscriminating. Independent review of inherited local/Deligne-module premises and the packing lemma remains outstanding. ICU acquisition/exact reader/authenticated root/VIPR gates unchanged; no solver installation, target dispatch, actual ppav, or aggregate CI.

Model GPT-6.2; exact served build, effort, session ID and concurrency cap unavailable; no delegation or model override exposed; peak one coordinator, zero delegates, zero hosted jobs in this iteration. No RNG, benchmark or new scientific Rust execution; no resource ceiling changes. Prior Rust execution read from live logs, not independently re-executed or artifact ZIP inspected. Run hash not recomputed. Both drafts remain open, no merge requested.
