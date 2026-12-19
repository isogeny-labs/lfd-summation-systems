# LFD-ECC2K130-JACOBIAN — certified two-pair positivity and local parity closure

2026-12-17 local / 2026-12-18 UTC execution. Scope: exactly two nonzero conjugate pairs, d=3..11, full original-E geometric Hom lattice T=P^(-1), conditional on inherited source-bound polarization/Deligne and local certificates. Not a full minimum or Jacobian nonexistence result.

## Sources and ownership

Live main 848a4f55784e2dbe9d17d2a204ad74d25f170535; AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; scoped docs and session-logs AGENTS 404. #165/#168/#173 merged, sole matching open draft #523 head 92338ecbbc9b20282b40a8d12f521d65adf77339 at preflight, reviews empty, bounded ACTIVE claim 56bce973d80e759eefb2b40c4af8b9c11755b323. Prior canonical c58fbc3e342845e79c319b89eb0c96a314731956, prior two-pair receipt 035d16d691baa7a48bfd17567bdb4bf48b52236b, full Hom proof 5b8ad2ad254407ace737a6a734fc74794e21a9f5 and short orbit proof 6d87ab791846b320f05b1ab99f65230dd1ff28c5 read. Workspace main 354a056b4c5221a75ef4ebe56b7838d23e2f80c3, #432 open draft 8f6fa5626468593521c4a595115f6e77598969e3, claim 7f0294f9bd4ee0e60ac5087dc74b621cc0079aba; root AGENTS f424667ae419767404f759858daeb9c525eabc59, scoped docs and results AGENTS 404. KB and knowledge READMEs fetched, exact lead search in KB/knowledge/crypto-autoresearcher empty, lead-atlas README 404; dedicated services not exposed. Public circulant Fourier prior-art search found standard diagonalization (e.g. https://doi.org/10.1515/spma-2023-0107), no new external theorem assumed. Local git ls-remote DNS failure, rustc/cargo/gh not on PATH; connected isolated lead branches and a single bounded hosted Rust job used.

## Frozen computation and rigorous interval enclosure

Source ff77b05701790adb74d1c5ebe23038d1d3539f33 blob ad1843286eab2f1a6c8e31e2218a94c4ccccacc3 includes unchanged predecessor source blob 3e66b47f72d8d2d480a822b5a49765dbfef76a27. Workflow 4b309681d3636fc66c5376d8f62722750bb02947 blob 558257f5b3ebf81342cb65f246a22c5e01a502e2 pins both and full Hom proof. Deterministic, no RNG or seeds; predecessor row/hit caps, one job five minutes, 120s compile and 120s run, 512 MiB execution virtual-address limit. Reproduction:
    rustc +1.85.1 --edition=2021 -O --test docs/session-logs/2026-12-17-jacobian-two-pair-spectrum.rs -o /tmp/jacobian-two-pair-check
    (ulimit -v 524288; timeout 120s /tmp/jacobian-two-pair-check --test-threads=1 --nocapture)

For alpha=(-1+i sqrt(7))/2, z=exp(2 pi i/131), a pair g=A+B alpha contributes (2A-B) cos(theta)+B sqrt(7) sin(theta) at theta=2 pi j k/131 to xi=d+sum(g_j z^(-j)+bar(g_j)z^j). Evaluate all nontrivial roots k=1..130, or stop at first strictly negative upper bound. All-real g is not assumed. Conjugating the embedding just permutes the roots. Each interval [lo,hi]/10^15 is enclosed by integer outward rounding on every operation, including multiplication by signed integers and division by positive integers. Machin's pi=16 atan(1/5)-4 atan(1/239), with 24 alternating terms and first omitted-term enclosure, supplies an interval for pi. Taylor terms through degrees 46 (cos) and 47 (sin) on 0<=theta<=pi<4, with a bound on the first omitted term, enclose the two trigonometric functions; omitted terms strictly decrease there. Reflections handle the remaining phases. The sqrt(7) endpoints are verified by squaring integers. Intermediate fixed-point products are far below signed i128 range (all angle and Taylor terms bounded by small constants times 10^15; even bounds of 1000 times that scale on both operands give products <=10^36 <2^127); residue products retain the predecessor u128 bound. No floating point, sign tolerance or rounding assumption. Negative if upper<0 at a root, positive only if all lower>0, otherwise retain/censor. The trivial root is exactly zero by row sum. Controls: unit-circle enclosure for all 131 roots, known d=3 negative, exact positive d=6 real tuple, deliberately widened intervals retained as uncertain; unchanged three predecessor tests also run.

## Executed receipt

Run https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50193986337 job 154798177346 completed success. Rust 1.85.1 (4eb161250), 5/5 tests passed, 0.05s test time (not isolated benchmark). Source hashes verified by workflow. Logs contain 806 unique spectrum rows and 806 unique predecessor survivor rows with exactly equal tuple sets; recorded upper/lower signs consistent with all status labels. Artifact 17180963037 size 31769 bytes, SHA256 32d643a16f9e6beba8354ee5612d2e8b1d61276d3e55cf3a5e5bc36a48c0b876 agrees between service metadata and upload logs; ZIP not independently inspected.

| d | negative | strictly positive | uncertain |
|---:|---:|---:|---:|
|3|11|0|0|
|4|14|0|0|
|5|34|1|0|
|6|52|0|0|
|7|68|0|0|
|8|84|0|0|
|9|157|0|0|
|10|165|1|0|
|11|219|0|0|
|total|804|2|0|

All 19 previous derivative-zero cases accounted for (17 negative, 2 positive). The only positive tuples are d=5, j=2, g=-2-2alpha, k=4, h=-1+alpha; and its exact doubling d=10. Their logged minimum lower bounds at root 25 are 2974459101372/10^15 and 5948918202744/10^15.

## Exact final local obstruction (written, not new executable valuation test)

Let t=z-1, a uniformizer at the unique P_131 by the inherited local certificate. For any integer j, (1+t)^j=1+j t+j(j-1)t^2/2 modulo t^3 (including negative j). For xi=d+sum(g_j z^-j+bar(g_j) z^j) the constant term is the row sum zero, the linear coefficient is sum j(bar(g_j)-g_j), and the quadratic coefficient is
    sum [j^2 Tr(g_j)+j(g_j-bar(g_j))]/2.
For the d=5 tuple, Tr(g)=-2, Tr(h)=-3, and 2*(-2)+4*1=0 exactly for the alpha-coefficients. Thus the linear coefficient vanishes exactly, not merely mod 131. The second part of the quadratic coefficient vanishes for the same reason. The first part is (4*(-2)+16*(-3))/2=-28, a P_131-unit. Hence xi=-28 t^2 mod t^3, v_P131(xi)=2. For d=10 it is -56 t^2 and again valuation 2. Both violate the required odd valuation of b*v*bar(v) since P_131 is fixed by conjugation and v_P131(b)=1. This test applies to fractional v as well. Matched scope: merely zero derivative modulo 131 does NOT alone determine the valuation; here the exact quadratic coefficient is a unit. A toy xi=t has odd valuation 1 (not necessarily realizable), xi=t^2 even valuation 2, and xi=t^3 odd valuation 3, illustrating why a derivative-zero blanket rejection is invalid.

Consequently, conditional on inherited premises and the enumerated necessary filter, NO norm d in 3..11 with exactly two nonzero conjugate Fourier pairs can occur in the full original-E Hom lattice. This closes only the two-pair stratum; combined with earlier zero/one-pair and all-real exclusions, any such norm witness must have at least three pairs and a nonreal coefficient. This is not the absence of all norm-3..11 homomorphisms, not an obstruction for every elliptic source or every ppav, and not a Jacobian verdict. No actual vector, target H computation, independent referee or aggregate CI.

## Next / run report

Do not repeat the closed support strata. Before a larger experiment, derive a bounded three-pair complementary-key contract with exact row sum/inert collision, memory and time caps and positivity/local valuation follow-up; check feasibility, not extrapolate a full absence from sparse support. Alternatively seek a uniform target-specific restriction or resume actual calibrated kernel/section under unchanged containment/replay gates if sparse enumeration is nondiscriminating. Model GPT-6.2; exact served build, effort/session/concurrency cap unknown, no override/delegation control, peak one coordinator and one hosted Rust job, zero delegates. Run hash not recomputed. No merge requested. Standing and all execution/review gates unchanged. General realization open.
