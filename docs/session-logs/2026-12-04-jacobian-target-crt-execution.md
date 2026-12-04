# LFD-ECC2K130-JACOBIAN — actual target CRT execution and unimodular lift

2026-12-04 UTC. Exact arithmetic receipt for the archived fixed-form polarization, and conditional written refinement of the odd-frame construction. No target theta section, Torelli obstruction, Jacobian realization or acceleration claim.

## Custody and execution

Live main source (blob 5b27e8c94a6c7d469b8749ba055ec3503c13f382), root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and ACTIVE 132a05e8cd8698548ba99d2c777860b42cb17f48, goal_brief 3a3e94b050cfcddcac6388395f297f49c2b6640, scoped docs/session-logs AGENTS (404), merged recovery PRs #165/#168/#173 and current #399 checked. Matching open draft #399 at d48c2019bda3bd335d0816ad45828176316e5268 had released writer; claimed ACTIVE-only 98aa9278227e0d49fcace092d41f2694fe5d91f1. No duplicate matching open PR found. Workspace #356 open draft at f0fe4f2a99589ad52966de3f4fe57e52f0de1d88; workspace root instructions read. Direct KB and crypto-autoresearcher searches empty for exact lead; live service/catalog unavailable. Local git ls-remote exit 128 (DNS), rustc and cargo absent. Authorized connected GitHub publication and existing bounded hosted qualification used instead.

Appended the unmodified checker to the existing bounded Jacobian replay script (commit e46d40027e136b59001f0b895acf052f16e813d6, script blob c2800b88556cdfacfe7fe8e9c2b4ff39c5a4fd26). No preceding frozen tests or CI gate weakened. Existing 6-minute Jacobian job, Rust 1.85.1 (4eb161250), edition 2021, opt-level=2, overflow checks enabled, warnings denied, 120s checker timeout. Commands:

    test "$(git hash-object docs/session-logs/2026-12-04-jacobian-target-mod2.rs)" = 99265f765b38e4d11ffae451941b37acc3f13ef0
    test "$(git hash-object experiments/ecc2k130-weil-factor/explicit_ppav.json)" = 8b81c7415eafe7dc98d05ba4b84bd616a13b5333
    rustc +1.85.1 --edition=2021 -C opt-level=2 -C overflow-checks=yes -D warnings docs/session-logs/2026-12-04-jacobian-target-mod2.rs -o /tmp/target-crt
    timeout 120s /tmp/target-crt experiments/ecc2k130-weil-factor/explicit_ppav.json

CI run 47388156500, job 145234232922, step 5 success (entire bounded Jacobian job success); synthetic merge 39cc2025544c51ad1238089b045aac34a69b7a6e of source head e46d40027e136b59001f0b895acf052f16e813d6 into 7702125b435df2dfbe67700a894fd2d6e256644c. Compile and run status 0, no compiler stderr or run stderr. Both cyclotomic m identities, multiplication-by-shift versus cyclic-convolution identity for each CRT component, H_1=H_0^t, invertibility and all three inverse/congruence checks passed. Identity, even path, odd path, singular and matched cleared-column controls passed. All three 130x130 binary matrices (50,700 entries) are preserved in [exact stdout](2026-12-04-jacobian-target-crt-matrices.txt), archive commit f7ed4b3a72174bd13adb335cd82bd2ad0eecd33a, blob 5eb2fbcdaf21a30c020d266fce1f66ea2889de5d. 394 lines, 51,176 bytes, including final newline; reconstructed from authenticated job log, remote readback byte-for-byte identical. SHA256 values independently recomputed from the two fetched pinned source files and reconstructed stdout (ASCII hash routine checked against the standard abc vector), matching runner:

- checker: 52dd45841b8dadb562736cc2169282535b5575d6abccd1056191af123723a319
- input: 6b91b86d53c2d197027cbd35a88a2c9911b2d44917707680298e83dcbc47b483
- stdout: 87eff42c9aa6bc29a4f36cc7a2286c96e1cdd805c7654eff33c4a874f2537d15
- compile/run status files each 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa (0 newline)
- empty logs e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

Artifact 15868404366, metadata/runner digest both 58738c593785d055c9560fc7377dffa4b39aa2aa875ca67a93869c73c9913ec4; ZIP not independently downloaded. Aggregate CI not established; report only exact bounded job result. This qualifies arithmetic only, not the geometric identification of H or independent mathematical review. No randomized sampling, no seed manifest required, no performance measurement.

## Unimodular CRT lift removes an artificial frame-degree factor

The previous entrywise lift T0=beta I+alpha C is valid, but its determinant need not be a unit. There is a stronger constructive choice with determinant exactly one. In R=Z[alpha], alpha^2+alpha+2=0, reduce by alpha=0 and alpha=1 modulo 2. For the computed C=H_1^-1 in GL_n(F2), n=130, binary row elimination writes C as a product of transvections I+E_ij, i!=j. Swaps are three such transvections, and no rescaling is needed over F2. Replace each factor by I+alpha E_ij in the same product order. Each lifted factor is integral unimodular with inverse I-alpha E_ij. Thus the product U has CRT components (I,C), det U=1 in R, and U^* H U≡I mod 2. No isogeny degree is introduced by this basis change. In particular the last principal minor Delta_130 of K=U^* H U equals det H=a=263*146505763881528721 on the archived arithmetic premises, rather than Norm(det T0)*a. The previous adjugate frame still gives d_j=Delta_(j-1)Delta_j, total pullback degree a*product_(j<130) Delta_j^2. This removes a determinant factor, not a guarantee of smaller intermediate minors or smaller total degree: U's entries can grow, so compare actual bit sizes before selecting a lift. It is an exact alternative, not a modification of the frozen CRT replay.

Matched written control H=[[2,1],[1,2]], C=swap, det H=3. The entrywise lift beta I+alpha C has determinant beta^2-alpha^2=alpha-beta of norm 7, so det(T0^* H T0)=21. The product (I+alpha E12)(I+alpha E21)(I+alpha E12) has determinant 1, reduces to (I,swap), and its congruent form has determinant 3. Identity requires zero factors. A singular CRT input cannot have a lift of this type yielding I; the frozen checker rejects singular input. These are written controls only; no 130-dimensional integer lift or minor computation executed.

## Open threads and run report

Next: using the archived binary C, produce the deterministic elementary factor list and verify its product modulo two in Rust; compare integer coefficient-size growth of the direct and unimodular lifts under a frozen explicit memory/bit-size cap, then compute fraction-free principal minors only on a fitting representation. Retain censored outcomes. Quotient linearization, actual theta evaluations, and independent geometric review remain open. No target-class verdict. GPT-6.2, exact build/effort/session/agent cap unavailable; peak one coordinator, zero delegates, no effort or delegation controls exposed. Prior run hash rh1-ff81d94ea8f923bf not recomputed. Keep draft and release bounded writer on final checkpoint.
