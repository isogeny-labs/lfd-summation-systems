# Executed quintic Hasse-Witt control: nonsplit rational primary

Lead LFD-ECC2K130-NONGALOIS-COVER only. PR #255, successor to #254 externally frozen before evidence. Base 807a1571aed1331756d89dec063cb140ecc57834. #84/#159/#162/#176/#178/#243/#246 verified merged; #246 checkpoint releases writer despite stale ACTIVE. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 read; docs/, research/, lead/ and predecessor scoped AGENTS 404. Live #246 report, session and checkpoint, #236 report, workspace #260 and research-KB sources.toml read. Live KB/lead-atlas interface unavailable. No novelty claim.

## Executed receipt
Run 46834267191, Python self-tests job 143298823949 step 16 passed before later cancellation. Checkout d555433 merges #246 head 2b2e250c0fefad31531b8cf648956254535e0604 into ac53cb255e1a0165375e87bd698adb9029642331. Instrument Git blob df4bae4f5b0f2193b60568f23c9351e4f419eb71 identical at #246 head and initial pinned main b350ce3748ee6ea7b6ad4356414e7d93749ebc3c. Raw selected log lines in ci-receipt.txt. Rust 1.90.0 (1159e78c4), 2 passed, 0 failed. Whole Python and Lean jobs cancelled; aggregate check failed. No full CI pass claimed.

Frozen command: rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test controls.rs -o /tmp/quintic-hasse-witt && timeout 90s /tmp/quintic-hasse-witt --nocapture --test-threads=1. Deterministic; no seeds. Recovered actual columns, not inferred from counts.

| Curve | genus | stable rank | fixed dimension |
|---|---:|---:|---:|
| E | 1 | 1 | 1 |
| C' | 11 | 4 | 2 |
| D' | 11 | 6 | 2 |
| Y' | 51 | 22 | 3 |

## Written interpretation audit
Assuming geometric and integral-basis deductions #232/#246, Y'->D' is finite etale degree five. Trace composed with pullback is multiplication by five = 1 mod two. Thus on H^1(O) over F2 and on stable Frobenius subspaces, pullback splits equivariantly. Relative stable complement W has dimension 22-6=16 and fixed dimension 3-2=1. Every fixed vector lies in every iterated image. Artin-Schreier identifies the fixed dimension with geometric etale H^1 Frobenius invariants; duality conventions do not change eigenvalue-one block sizes.

Separate zeta check does not need the earlier involution exact sequence. For a double cover X'/X at each unramified degree-d point the inverse Euler factor is either (1-T^d)^2 or (1-T^(2d)), equal mod two. At a ramified point it is (1-T^d). Thus Z_X'=Z_X^2 b_S mod two, b_S=product(1+T^d) over branch locus. Apply to Y'/C' and D'/E, cancel equal denominators: L_Y'/L_D'=(L_C'/L_E)^2 b_R/b_B mod two. From #236 L_C'/L_E=1+T^3. Branch degrees R=(3,12), B=(1,4) give b_R/b_B=(1+T+T^2)^5. Hence relative numerator is (1+T)^2(1+T+T^2)^7, degree 16 in agreement with stable ranks. Rational primary has algebraic multiplicity two and geometric multiplicity one: a single size-two unipotent Jordan block, not two trivial blocks. Matched hand controls I2 fixes two dimensions; [[1,1],[0,1]] fixes one; both have characteristic polynomial (T+1)^2. This deduction uses trace splitting, zeta identity and executed fixed dimensions, not conjectured global module splitting. Conditional on prior geometry and basis proofs; coordinator audit, no independent review.

This supplies a geometric nonsplit branch-disjoint rational primary in endpoint S5, not an order-five primitive positive example. It excludes a universal semisimplicity assertion for all branch-disjoint primaries in this cover type, subject to stated proofs. It does not decide the primitive order-131 component, target curve, map, relation yield or transfer. Both negative Phi5 screens remain closed.

## Next / run report
Independently review prior normalizations and Cech bases, then qualify distinct primitive-positive geometry. Do not rerun negative fixtures. For a multiplicity-two primitive component, fixed dimension under the odd-order Frobenius power distinguishes two simple blocks from a squared irreducible block. No new scientific computation, paid compute or timings. Local rustc/cargo absent; git ls-remote exit 128 (Could not resolve host: github.com); connected GitHub reads/writes used. GPT-6.2 family; actual effort, serving build and concurrency cap not exposed; no delegation interface, peak one coordinator. Independent review pending; keep draft. Bounded writer released on publication. Full symmetric lift, Weil match, action, evaluation, yield and complete transfer cost open.
