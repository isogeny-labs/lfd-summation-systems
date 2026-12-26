# LFD-ECC2K130-JACOBIAN — executed two-pair Fourier necessary filter

2026-12-17 UTC. Deterministic new bounded support stratum of the full original-E Hom lattice; no full minimum or Jacobian verdict. Do not retry the old frozen LLL arms.

## Source and ownership

Live main 848a4f55784e2dbe9d17d2a204ad74d25f170535; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; docs/AGENTS.md and docs/session-logs/AGENTS.md 404. #165/#168/#173 merged, sole matching open draft #523 head 2215c24e42fccc1a9ec39f25c64eb0193a433092 at preflight, reviews empty, bounded claim 63c6604a90149d1a170a38b017ab514e12415d44. Canonical prior fd005f20e9387b20704fd2c83dd0296702985988, full Hom certificate 5b8ad2ad254407ace737a6a734fc74794e21a9f5, short orbit certificate 6d87ab791846b320f05b1ab99f65230dd1ff28c5 read. Workspace main 354a056b4c5221a75ef4ebe56b7838d23e2f80c3, #432 open draft fc2ff37a5dde33e1522baebda4c014df7a8ed4af before claim 8d0b6d512d514a74c5b941a7ad4ec9e23ccee067. Workspace AGENTS/index read. KB README accessible, exact searches in research-kb and crypto-autoresearcher empty, lead-atlas README 404, dedicated services not exposed. Public search for sparse cyclotomic positivity and Hermitian lattices performed; no new external theorem used.

## Frozen contract and completeness of the necessary filter

Let d=3..11, 1<=j<k<=65, and g_j=A+B alpha, g_k=C+D alpha with alpha^2+alpha+2=0. Only these two pairs are nonzero. Coefficient search [-12,12] x [-8,8] is inclusive and complete for nonzero Norm(g)<d^2: completing the square gives |B|<2d/sqrt(7) and |A|<sqrt(8/7)d. Require exact row sum d+2A-B+2C-D=0 and zero of xi at the inherited inert collision prime ell=146505763881528721. In F_ell[alpha] let beta=-1-alpha and z=(beta/alpha)^66. The checker verifies alpha^ell=beta, z!=1, z^131=1, and z^ell=z^-1. For each pair define scalar t=Tr(g_j z^-j) and integer r=2A-B. The complementary key for the other pair is (-d-r,-d-t mod ell). Enumerating all rows and exact BTreeMap matches with j<k tests the conjunction, with no support normalization (which would not preserve the collision) and no invalid split-263 zero filter. Products fit u128 since ell<2^58. The prime and collision identification remain inherited. The derivative jB+kD mod131 is reported, not used as an unsound rejection test. Total positivity, valuation parity at ell and at 131 in the zero-derivative case, ideal allocation, principal class and direct H norm are NOT tested.

Deterministic no RNG, no seed streams. Cap 65*25*17 rows per d, 100000 hits per d (failure/censor if exceeded), one hosted job, 120s compile and 120s execution, 512 MiB address space cap on execution, five-minute job. No paid cluster or target theta dispatch. Pins: source commit 190d751b51779732b3df3a31468fde7deb0e93ee blob 3e66b47f72d8d2d480a822b5a49765dbfef76a27; workflow commit 26ee80fa70923765703afc985c013294f410f4ed blob 1541d377b615e38c0cc5850dd241cd52ad2fa79a. Rust 1.85.1, checkout and artifact actions pinned. Replay: rustc +1.85.1 --edition=2021 -O --test docs/session-logs/2026-12-17-jacobian-two-pair-filter.rs -o /tmp/jacobian-two-pair-check; timeout 120s /tmp/jacobian-two-pair-check --test-threads=1 --nocapture (apply ulimit -v 524288 as in workflow).

## Executed receipt (not independent scientific review)

Run https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50184612137 job 154765987899 completed success, pinned source and predecessor blob checks passed, three Rust tests passed (matched synthetic join including wrong trace, wrong residue, same-shift negatives; direct cross-product on first four shifts for d=3 and direct Laurent evaluation of d=3 rows; full deterministic filter). Logs report:

| d | coefficient/shift rows | necessary pairs |
|---:|---:|---:|
|3|1430|11|
|4|2080|14|
|5|3770|35|
|6|5330|52|
|7|7540|68|
|8|9360|84|
|9|12350|157|
|10|15340|166|
|11|18460|219|
|total|75660|806|

All 806 survivor log lines counted, matching all nine reported totals; 19 have zero derivative mod131, not rejected. No row/hit censor reported. The arithmetic test time was 0.03s in the log (not isolated benchmark or speedup). Artifact 17176711618 size 12555 bytes, SHA256 7ea38ab88ba09e246e0927e72cf470f62067f48cb192f3f5d07009e587b220b7 matches service and upload log; ZIP not independently downloaded in this run. All nine degrees have surviving necessary tuples, so the collision and row sum alone do not close even the two-pair stratum.

## Independently hand-derived matched negative on a real logged survivor (same coordinator)

The first d=3 survivor j=2, g=-3-alpha; k=4, h=2+2alpha is not a short vector. In fact, for w=z^2=beta/alpha, w=(alpha-1)/2 and w^-1=(-alpha-2)/2, so Tr(g/w)=2 and Tr(h/w^2)=-5 as exact rational identities in Q(alpha), not just congruences. This explains one survivor without relying on a modular coincidence. Row traces -5 and 2 also give zero sum. Both norms equal 8. The same tuple nevertheless fails total positivity on the actual cyclotomic circle. Take alpha=(-1+i sqrt(7))/2 and w=i; the Laurent expression 3+2Re(g/w)+2Re(h/w^2) is 1-sqrt(7). Its angular derivative has magnitude at most 2|g|+4|h|=6 sqrt(8)<18. Some actual w=zeta_131^(2s) lies within pi/131<4/131 of i; hence that eigenvalue is <1-sqrt(7)+72/131<0 (sqrt(7)>2). Thus this logged tuple is an exact false positive of the necessary filter. This is a written same-coordinator proof, not an executed spectral sweep. The formal collision relation for even shifts can create correlated hits; do not model the 806 as independent random residues.

## Open threads / run report

Next: freeze a rigorous discrete spectral positivity filter over the 806 exact tuples, using certified rational interval bounds with direct algebraic sign fallback or a written negative certificate at a single root. Report each residual/censor and retain the 19 zero-derivative candidates until exact odd valuation check. If none remain, close ONLY the two-pair stratum. Otherwise check inert valuation and ideal allocation, then original matrix digest and full fractional membership for any actual witness. No new target matrix computation, short vector, ppav rejection, independent reviewer, aggregate CI or general realization. Model GPT-6.2; exact served build, effort/session/cap unknown; no controls exposed; peak one coordinator and one hosted job, zero delegated agents. Run hash not recomputed. Local Git DNS failed, rustc/cargo/gh absent on PATH; connected isolated branches and hosted Rust used. Keep draft, no merge requested. Standing unchanged.
