# LFD-ECC2K130-JACOBIAN: ramified norm-residue support filter

2026-12-09 UTC. Conditional on the rational parity-pullback geometry and the preceding reduced norm-witness certificate. We obtain a necessary binary linear condition on the base support of the witness before solving its polynomial norm identity. This is a fixed-curve filter, not a general Jacobian or divisor-relation exclusion.

## Run report / custody
PR #521, research/jacobian-prym-gluing-review-20261209, initial head f2ab1cf9554e7654ced3d622b308eaedb66b373a, main 8ba95a697edbb2e0c1ebb62367c97bc800695a21; #165/#168/#173 closed, #521 newest open same-lead PR; #521 prior writer released. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief.py blob 3a3e94b050f1960a7ea721aea729f582f8885dfd; scoped docs and session-logs AGENTS 404; main ACTIVE task lines present on branch; tracking commit f191cf5f65b62f9830d345119d5200a13b6735b0 before analysis. Prior proof blob ef2b27dcb8fc753b20d629c613d6d823c3582d5e, canonical blob e7b2705af0e31322a8e08c81e756e81f581b188d. Workspace #432 initial head 5504476e0b36bfba8589baa256dcd7b462d8dcac, root instructions a5f308e46747341cedbd1ce42659dd0d22075e57, tracking commit 186310777bd87257067e87126e9536ec170131e6. Dedicated KB/atlas tool not exposed; exact GitHub lead and atlas searches returned source notes and unrelated atlas artifacts, not a KB novelty certification. Connector-isolated branches, no local checkout or goal_brief execution. GPT-6.2; exact build, effort, session, worker cap not exposed, peak one coordinator, zero delegates. No target dispatch, actual H, executable science, random experiment, independent reviewer or aggregate CI. The mathematical checks below are written controls only.

## Statement and proof
Use H: y^2+h(t)y+f(t)=0, K=F2(t), L=F2(H), a=f/h^2, z=y/h, z^2+z=a. Let S be the finite set of closed ramified base places together with ramified infinity. For a nonzero b in K and v in S define

    s_v(b) = Tr_{k(v)/F2} res_v(a db/b) in F2,
    s(b) = (s_v(b))_{v in S}.

This uses the length-one Artin-Schreier local reciprocity formula, not a cubic residue symbol. Source: Lara Thomas, Ramification groups in Artin-Schreier-Witt extensions, JTNB 17 (2005), 689–720, DOI 10.5802/jtnb.514, pp.690 and 696 (Proposition 2.2), https://www.numdam.org/item/10.5802/jtnb.514.pdf ; original page images visually checked. The symbol vanishes on local norms, is additive in products and kills squares. In particular changing a by an Artin-Schreier coboundary does not change it.

If the reduced witness exists, its norm is N=n^3 n_D. Dividing G by n gives a rational function with norm n n_D, because the norm of a base scalar n is n^2. Thus

    s(n)=s(n_D).

Factor n into finite closed base primes p. Write x_p=ord_p(n) mod 2. The condition becomes sum_p x_p s(p)=s(n_D). Inert support is already excluded by reducedness; ramified p have multiplicity at most one, so their x_p give their actual presence. All other columns refer to split places. For any such candidate n, s(n n_D) lies in the even-sum hyperplane by the global residue theorem: outside S, the symbol vanishes because split places have trivial local extension and inert places have zero valuation, with units norms in an unramified quadratic extension. Thus at most |S|-1 independent rows on these admissible columns. With exactly one ramified place (infinity) this filter is automatic; do not mistake it for a universal nontrivial obstruction.

Fix any proposed unramified part u of n, including its full multiplicities. Let T be the finite ramified places and M the matrix with columns s(p) for p in T. Then the possible ramified part is governed by

    M x = s(n_D)+s(u), x in F2^T.

If inconsistent, this u cannot occur at any witness degree. If consistent, the minimum weighted support w = min(sum_p deg(p) x_p : M x = s(n_D)+s(u)) is a lower bound for deg C_R. Combining with the preceding norm-content theorem, each completion of u must satisfy

    e=deg u+sum_p deg(p)x_p <=131,
    2(sum_p deg(p)x_p + deg C_O) <= 3e+d-263,

where C_O is the opposite-orientation overlap factor. In particular any completion with e<=e_max and w>floor((3e_max+d-263)/2) is excluded even with C_O=1 as a polynomial (degree zero). The exact test should check both inequalities per binary solution: increasing ramified degree also increases e, so w alone is not a monotone substitute. No independence assumption for M. A row or left-kernel combination with RHS 1 is an exact rejection certificate. Passing the binary norm-residue gate does not supply an integral norm witness or its chosen orientation. We make no assertion of sufficiency for the cubic divisor relation.

## Written controls
Take the separate genus-one toy AS curve z^2+z=t+1/t, branch at 0 and infinity. At t=1 it splits (a(1)=0). For p=t+1, residue at zero of (t+1/t)dt/(t+1) is 1, and at infinity is 1 (global residue theorem; no other nonzero symbol). For p=t, the corresponding differential is (1+t^-2)dt, residue zero at zero and infinity. Hence s(t+1)=(1,1), s(t)=(0,0). With n_D=t+1, the two degree-one candidates n=t (ramified) and n=t+1 (split) both obey the reduced support rule, but the first fails and the second passes the norm-residue test. This only distinguishes the support filter, not actual genus-131 witnesses or pole degrees. The square control s((t+1)^2)=0 and odd-power control s((t+1)^3)=s(t+1) follow by logarithmic differentiation. For the fixed unramified part u=1, the only finite ramified column s(t)=0 cannot solve RHS (1,1); hence this toy instance shows an inconsistent ramified completion even allowing all finite ramified places. For u=t+1 RHS=0 and the zero ramified completion passes. The one-branch case has zero row by reciprocity. All examples are hand-derived; no Rust or benchmark executed.

## Open threads
For a concrete admissible H, determine its closed ramified places and compute this exact binary support filter before attempting the much more expensive norm identity. In the absence of H there is no forced positive ramified support or rank assertion; the test cannot resolve either case uniformly. Next prioritize a concrete H or a curve-independent obstruction on the actual norm-residue columns rather than further counting without geometry. Cases I/III, general realization, independent review, global cycle and authorized containment/replay remain open; no standing change. Keep draft; no merge requested.
