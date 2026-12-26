# LFD-ECC2K130-JACOBIAN — joint energy occupancy and paired determinant overlay

2026-12-20 UTC. Conditional exact relaxation of the original-E minimum tuple, not a general Jacobian certificate. Prior 426/585 conditional cuts, 159 unresolved; no new branch exclusion claimed until terminal execution receipt is audited.

## Custody

Live default main c480975d7b83d30c0636dcdfb4b0f159aafed122, canonical main 969c27251551f75bcf1c494cf0d72c4b5fc42a01. #165/#168/#173 merged; #523 sole matching open draft, predecessor head 380502c4851f0858f1eb8f136817dd5ebf80a498, ACTIVE claim 780c97d9fbea3a59a857e0be515cead9bf015802. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, scoped docs/session-logs/.github/workflows AGENTS returned 404. Workspace #432 draft preflight 3c8e9d40bf615cbe49ba9aec8be998df7258e6aa, ACTIVE claim 6a987c2d9a466c6548da8ac60ced2158b86ec006, main results bc0a15e2a12ce578c3a35cab7d457803b6be2cb0, prior index f1cabe9de0eef01eec16aad7af81ab9b3d8c01ea. Workspace historical Dec-12 lead assessment recovered (stale vs active draft); dedicated KB/atlas access not exposed. Local git DNS failed, no rustc/cargo on PATH; connected branches instead of local worktree. No duplicate same-lead draft or unpublished predecessor identified. Public literature search on finite-field Jacobian criteria found LMFDB source page (https://www.lmfdb.org/Variety/Abelian/Fq/Source), no new target result or imported theorem.

## New paired product inequality

Use inherited C=2A-B, E_A=sum C^2, E_B=sum B^2, positive lambda_l=a_l+b_l and lambda_(131-l)=a_l-b_l. S=sum lambda=131d. Exact prior Parseval gives Q_a=131(2d^2+E_A)/4 and Q_b=917 E_B/4. Then

    sum lambda^2 = 131(7 E_B + 2D)
    sum (2a_l)^2 = 131(2d^2+E_A)
    sum 2a_l = S
    D=(2d^2+E_A-7E_B)/4 >= D_min(k).

For each l let x_l=b_l^2/a_l^2 in [0,1), well-defined since a_l>|b_l|. Product (1-x_l) <= min_l(1-x_l) <= 1-Q_b/Q_a (the maximum x_l is at least its a_l^2-weighted average). If U is any upper bound on E_A then

    N=prod(a_l^2-b_l^2)
      <= [1-7E_B/(2d^2+U)] * (prod(2a_l))^2 / 4^65.       (J2)

The bracket is positive for an admissible root and monotone in U. This combines a lower real energy floor (variance penalty on prod(2a_l)) with an upper floor from discrete occupancy (ratio penalty); it does not assume both extremes attained simultaneously. Compare with ell*131^k by exact integer cross-products; equality retained. Also apply the previous variance product theorem directly to all 130 lambda using the new Q floor. The variance upper at D_min is monotone decreasing in E_B, so a strict cut covers the entire larger-energy tail. The prior packed-pair checker is reused only on still unresolved energies; once E>=33 the cap is inactive and its strict cut also covers all larger E. No new unsupported tail monotonicity is used for the ratio bound.

## Finite occupancy relaxation and proof

For a coordinate choose b=|B_j| in 0..floor(4d/7), c=C_j in [-d,d], c=b mod 2 and |c|+7b<=4d. Keeping only residue c mod 8 is a deliberate relaxation of the exact row sum, not an equivalence. DP_i(e,r) = maximum sum c^2 over i coordinates with sum b^2=e and sum c=r mod 8; unreachable sentinel -1. Start DP_0(0,0)=0; each option updates DP_(i+1)(e+b^2,r+c mod8) by max of DP_i(e,r)+c^2. Compress options with equal (b^2,c mod8) by max c^2; induction proves exact maxima in this relaxed domain. Thus U=DP_65(E_B,-d mod8) bounds every true tuple. Ignore B signs and ramified congruences except inherited Newton/parity floors; no false exclusion from their omission. Fixed finite range E_B<=65 floor(4d/7)^2. If U is below max(d,k+1-d,2k-E_B,7E_B-2d^2+4D_min), rounded up to E_B mod4, cut that energy. Otherwise use Q floors and (J2). The actual row sum and moment coupling remain for later verification; an unresolved energy is not a construction.

The source copies only exact Nat and square-root helper prefix of prior variance checker and includes the immutable previous Newton energy checker. Binary search computes D_min by exact integers, including equality. Integer floor enclosure of t is an upper product bound since P(t) decreases; both norm comparisons use strict less-than. The earlier coverage decisions are skipped, not counted as new. No RNG. DP uses two (cap+1)*8 arrays; max cap 2340, well below existing 512 MiB limit. Actual runtime is not measured yet.

Controls specified in source: one coordinate d=3 E=1 has max real energy 1 at residue 1 versus 9 at residue 3, residue 0 unreachable; two coordinates E=0,r=4 yields 8, E=2,r=0 yields 18, E=1,r=0 unreachable. D_min(7)=2 from prior hand bound. Exact equality/strict norm controls at n=3,S=9,Q=33 and pair n=2,S=8,Q=32 with ratio 1/2 (upper 8), lower 8 retained, 9 rejected. These values checked by hand; Rust tests are not yet executed. Countercontrol: replacing residue condition with exact row sum without additional DP would be invalid; replacing U with a lower energy bound in J2 would be unsound. At E=0 J2 reduces to usual real-spectrum bound.

## Reproduction and next

Source blob 9f69ecc1559d4d167b7fd10017fe1504e23db2cf; manifest 8cc993ce2c351463618fc3d8b29c4f59a0851bdd, joint trace proof a3bd266190dafc9f11816d177dac91d885c9579c, variance checker 2253bdf1b7f8f2c990fb6d3f3508125404dbaf06, previous Newton source 5e6a66972ce972d1a6e7d9202920cc6b6b8b25d8. New source-bound hosted Rust 1.85.1 workflow uses same 512 MiB address-space and 90s build/execution caps. Commands:
    (ulimit -v 524288; timeout 90s rustc +1.85.1 --edition=2021 --test -O docs/session-logs/2026-12-20-jacobian-joint-energy-coverage.rs -o /tmp/joint-check)
    (ulimit -v 524288; timeout 90s /tmp/joint-check --test-threads=1 --nocapture joint_)
Preserve failures/censors. Do not count a branch as cut until source-bound terminal logs and manifest coverage reviewed. Next audit 159 rows, tail types, controls, archive digest and prior cuts; if censored, retain affected rows and checkpoint. Independent scientific review, aggregate CI, ICU/exact-reader/root/VIPR gates, actual geometry and general realization remain open.

## Run report

Model GPT-6.2; served build, effort, provider session ID and actual concurrency cap not exposed, no delegation or effort override available. Run hash rh1-ff81d94ea8f923bf (prior frozen unknown fields); peak one coordinator, zero delegates. Source inspection and written proof/controls only at this checkpoint; execution pending. Both drafts remain open, no merge requested.
