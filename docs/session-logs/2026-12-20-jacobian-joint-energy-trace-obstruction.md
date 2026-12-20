# LFD-ECC2K130-JACOBIAN — joint integral coefficient-energy trace obstruction

2026-12-20 UTC. Written conditional necessary conditions on the original exact minimum root; no new branch exclusion, no solver certificate or general ppav verdict. This does not change the frozen manifest or the preceding Newton sweep.

## Custody and scope

Live #165/#168/#173 merged; #523 sole matching open draft from lead search, preflight head 2a49f49b50004a48a3c79e5d6b888f6f11b450db, main base c480975d7b83d30c0636dcdfb4b0f159aafed122. ACTIVE released writer claimed at a967835edc82a24c6330008489ea1e0dee4fc58c. Root AGENTS main and branch 16dce767a08cc83c1157f1f9f2465051ba118615 and goal brief 3a3e94b050f1960a7ea721aea729f582f8885dfd checked; scoped docs and session-logs AGENTS returned 404. Main canonical 969c27251551f75bcf1c494cf0d72c4b5fc42a01, prior draft canonical 225fb3d6bc06f6ebe06591b3f2cfb7d0ff0cdc53. Workspace #432 preflight fc0d7f36c8f7112fc1fe9cf6e36124c79cf159d6, ACTIVE claim 9b2cf5b46bbacb13910c4a3a9bc2e505bf01697f; workspace AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57, scoped docs/results AGENTS 404, recovery note 7a79fe33ca29674af5a3462223e3b2acd8cc269f. Workspace live lead-atlas substitute search recovered Dec-12 historical assessment docs/notes/ic-lead-stack-rank-20261212/inputs/hist_transfers.md.txt (row 19, stale relative to live draft, general realization open). Knowledge exact lead search empty; dedicated research-KB/atlas interfaces not exposed. Public Newton-Girard search checked https://mathworld.wolfram.com/Newton-GirardFormulas.html; elementary proof below, no novelty assertion. Local git ls-remote failed DNS; rustc/cargo absent, connected isolated branches used. No unpublished predecessor work identified.

Frozen sources: [moment certificate](2026-12-18-jacobian-three-pair-moments.md) a62e5ab0560709a7c7fe2a6c0136477101c1edc1; [minimum polygon/positive spectrum](2026-12-18-jacobian-minimum-global-feasibility.md) 7ac388de19f79ef7e3d73c36350c29b43c52b2e2; [norm lower bound](2026-12-18-jacobian-moment-norm-cutoff.md) 6df2f993730231d426c82dfe8c1af6012dd9cc47; [signed multiset](2026-12-20-jacobian-signed-multiset-moments.md) 560f38c476bcb8216f8686e81723a47bc3931acb; [Newton sweep source](2026-12-20-jacobian-newton-energy-coverage.rs) 5e6a66972ce972d1a6e7d9202920cc6b6b8b25d8 and [receipt](2026-12-20-jacobian-newton-energy-coverage-receipt.md) 3fe16b201d506f3b7a58be6b03d7fc84c1be52f3; [manifest](2026-12-18-jacobian-discriminant-coverage.txt) 8cc993ce2c351463618fc3d8b29c4f59a0851bdd. No repeat of closed strata.

## 1. Real-coefficient Newton floor, independent of imaginary energy

Set C_j=2A_j-B_j, E_A=sum C_j^2, E_B=sum B_j^2, L_A=sum |C_j|, L_B=sum |B_j|, 1<=j<=65. Inherited constraints: sum C_j=-d; C_j=B_j mod 2; all even moments sum C_j*j^(2s)=0 mod 131 for 1<=s<k/2; all earlier odd moments vanish and the kth odd moment is nonzero. k is odd in 1..129, d positive.

Split C into positive and negative signed multisets of the nonzero squares j^2 in F_131. Positive cardinality P, negative M=P+d. Append d zeros to the positive multiset. Both have M entries. Their power sums of degrees 1..t=(k-1)/2 agree. If M<=t, Newton identities (1..M invertible in F_131 since t<=64) force their monic root polynomials to coincide, including multiplicities. But the positive multiset includes zero and the negative does not. Thus M>=t+1. This proves L_A=2M-d>=k+1-d; trivially L_A>=d as well. Since integer squares dominate absolute values, E_A>=max(d,k+1-d). This does not require distinct multiset roots or an upper bound on M; only the contradiction hypothesis M<=t uses invertibility.

Additionally let r be the count of odd B_j. Then C_j odd exactly there, so E_A>=r. For every integer b, 1_{b odd} >= 2|b|-b^2 (equality at |b|=0,1,2; RHS negative above 2). Hence r>=2L_B-E_B>=2k-E_B by the prior odd Newton floor. Combining yields

    E_A >= max(d,k+1-d,2k-E_B),   E_A=E_B mod 4,   E_B=d mod 2.

The mod-four statement follows from C_j^2=B_j^2 mod 4 at every coordinate. The real Newton constraint is separate from the odd multiset proof and remains useful when E_B>k.

## 2. Stronger joint trace-norm condition

Let a_l=d+sum C_j cos(2*pi*j*l/131), b_l=sqrt(7)*sum B_j sin(2*pi*j*l/131), for 1<=l<=65. The paired positive eigenvalues are a_l+b_l and a_l-b_l, and a_0=0 by the row sum. Orthogonality on all 131 roots, evenness of a and oddness of b give exactly

    sum a_l^2 = 131*(2*d^2+E_A)/4,
    sum b_l^2 = 917*E_B/4.

Put w_l=a_l^2-b_l^2>0 and D=(2*d^2+E_A-7*E_B)/4. The parity relations prove the numerator is divisible by four: modulo four it is 2*d^2+2*E_B=0. Thus D is an integer, and sum w_l=131*D forces D>=1. Moreover the inherited positive norm N=prod w_l>=ell*131^k, ell=146505763881528721. AM-GM over the 65 positive pair products implies

    ell*131^k*65^65 <= (131*D)^65.                 (J)
    E_A = 7*E_B-2*d^2+4*D.

This is an exact integer trace filter, not a floating estimate and not an inference that arbitrary positive spectra attain the AM-GM bound. Define D_min(k) as the smallest positive integer satisfying (J); then E_A>=7*E_B-2*d^2+4*D_min(k). It is compatible with, but not a substitute for, the previous packed spectral bound. The earlier paired-energy checker optimized over real a_l without enforcing the discrete integer real-energy lattice. This formula supplies a joint arithmetic gate on energy pairs; no claim that it cuts additional (d,k) rows until the joint domain is evaluated.

A finite upper bound follows from the inherited polygon |C_j|<=d and |C_j|+7|B_j|<=4d. Thus E_A<=65*d^2, yielding D<=(67*d^2-7*E_B)/4; (J) also gives E_B<=(67*d^2-4*D_min(k))/7. For a tighter exact bound use each integer |B_j| and the largest integer c with c<=min(d,4*d-7|B_j|), c=|B_j| mod 2, and sum c^2 as an upper bound. This can be implemented as finite occupancy DP with parity and sum constraints; no DP or new computation was executed here.

## 3. Matched deductive controls and remaining branch

The frozen manifest retains (3,7), and the previous Newton sweep does not mark it cut. For k=7, ell>2^57 and 131>2^7 give N>2^106. If D=1, N<=(131/65)^65<(9/4)^65<2^98 (since (9/4)^2<8 and 65*3/2=97.5). Hence D>=2. With E_B=7, E_A>=39, whereas the prior separate Newton/parity floors alone allow E_A=7 (seven odd C and B values, row sum -3 possible by five negative and two positive unit C values). Even E_A=35 gives D=1 and is excluded by the norm condition. E_A=39 gives D=2 and is not excluded by this scalar inequality: (262/65)>4, so (262/65)^65>2^130; ell<2^58 and 131<2^8 give ell*131^7<2^114. These are comparisons in the energy projection only, not witnesses of the full root, nor evidence of a new branch cut. For a boundary control of the real Newton proof take d=3, k=7: M<=3 would force equality of root multisets despite the three zeros on the positive side; M=4 lies outside that contradiction. For sign/positivity control use arbitrary a_l<=|b_l|: AM-GM on w_l no longer applies. Dropping the collision removes ell from (J); the strengthened numeric lower bound at (3,7) then does not follow. All controls checked by hand, same coordinator.

## Open threads / Run report

426/585 previously conditional, 159 unresolved, zero solver-certified, unchanged. Next: separate deterministic Rust 1.85.1 overlay, compute D_min(k) with integer cross products (including equality retained), enumerate bounded real/imaginary energy pairs under (J), the real Newton floor, and the actual polygon occupancy/row-sum relaxation. Combine with independently checked variance and packing inequalities; compare against prior surviving energy cases, preserve all inconclusive cases. No RNG, no changed frozen input, unchanged 512 MiB/90s replay limits. Do not treat the rounded LP as exact, or infer nonexistence of a Jacobian from absence of this minimum. ICU/exact-reader/authenticated root/VIPR and independent scientific review remain open. Model GPT-6.2, exact served build/effort/session/cap not exposed, run hash rh1-ff81d94ea8f923bf (computed from frozen unknown fields), one coordinator, no delegation interface/override, zero hosted jobs or delegates. Hand proof and controls, live source checks only; no new Rust, target geometry, external solver, independent scientific review or aggregate CI. Both drafts remain open, no merge requested.
