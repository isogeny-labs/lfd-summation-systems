# LFD-ECC2K130-SHORT-TRANSFER — original input custody and replay contract

Date: 2026-12-01 local / 2026-12-02 UTC. PR #223. Scope: archive-input audit only, not a lattice search, independent arithmetic certificate replay, or benchmark.

## Startup and ownership

Default branch main pinned at 9767560edf52e4a4a068b98f722fccae63864359. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; ACTIVE 300c5c082ce39407f23f7d7fe843aa70c789f834; lead REPORT 8f00d42adeb394b0234e8682bfcae2bb9974dc7a; session log 2026-11-28 be9ac2050694067e1efa57bf9b6704c9ca39bb8f; CI qualification receipt 9b52ce2539acee34fa28a5225885c92b8b904739. Scoped AGENTS for docs, experiments, parent lead and verifier-candidate returned 404. PRs #133/#134/#136/#164/#170/#174/#189/#193/#200/#210 merged; search for short-transfer successors found no newer compatible open PR at startup. Workspace AGENTS read; workspace results index a8b9ddad2e5abc39e3c6ae04df3097d7540188ae had no exact lead-ID match. Live research-KB and lead-atlas tools not exposed; fallback organization search for exact lead found existing receipts, not an exhaustive novelty assessment.

Tracking-first commit 7775fad25963edf2ed593be90a4e0f811f210e0e; dedicated remote branch research/ecc2k130-short-transfer-replay-inputs-20261202 and draft #223; no local checkout available. Connected GitHub API read/write. No shared ownership requirement added for a documentation-only operation. No concurrent same-lead draft found at startup.

## New finding: the original polarization inputs are already archived, but unsafe numeric transport extends beyond result records

The original model file explicit_ppav.json contains both the positive polarization unit and the trial polarization numerator as two rows of 130 coefficients each, and the lattice generator as a 260-entry array. These are distinct from the preconditioning unit in UNIT_RESULT.json. The original model's polarization denominator is 131; its geometric status is literally "not determined". Source search.py imports ppav_unit.build_unit(), and construct_ppav.py records the unit and numerator used to construct the polarization. Thus a future independent arithmetic replay can be specified against the original archived model without requiring a fresh heuristic unit search. The existing qualified unit tests do not load that model. No equality of reconstructed polarization or Gram to archived digests has been demonstrated in this iteration.

Raw integer token audit at pinned main:

| File / array | Git blob SHA | Tokens | Outside binary64 safe integer range | Changed on forced binary64 conversion |
|---|---|---:|---:|---:|
| explicit_ppav.json / generator_numerator | 8b81c7415eafe7dc98d05ba4b84bd616a13b5333 | 260 | 259 | 259 |
| explicit_ppav.json / positive_unit.unit_coefficients_1_alpha_over_zeta | same | 260 | 260 | 260 |
| explicit_ppav.json / polarization.m_numerator_coefficients_1_alpha_over_zeta | same | 260 | 0 | 0 |
| P_A.json / P_A_coeffs_low_to_high | afafdc4326ed342ccddb9c76442e4ea760ee83dc | 261 | 153 | 45 |

The three model arrays are bare JSON numbers, not decimal strings. The 519/780 corrupted model entries and 45/261 corrupted Frobenius-polynomial entries are new transport observations, not independent mathematical checks. The largest positive-unit coefficient has 117 decimal digits. The 153 polynomial coefficients beyond the safe range are not all rounded: 108 survive this specific conversion exactly. The safe-range test and measured roundtrip mismatch test must not be conflated.

Reproduction of the metadata diagnostic (not scientific computation): fetch raw UTF-8 from the GitHub Contents API at the pinned commit. Locate each exact key with a regex consisting of a quoted key followed by whitespace, colon, whitespace, and an opening bracket. Consume to the balanced closing bracket; reject any character in the array body other than whitespace, comma, bracket, quote, decimal digit or minus sign. Match decimal tokens with /-?\\d+/g. For each token t compare BigInt(t) to BigInt(Number(t)), and separately compare its absolute value to 9007199254740991n. Only use Number in this intentional *negative transport control*. Never use Number to supply a scientific input. Array shape inspected separately: generator 260, positive unit 2 x 130, trial numerator 2 x 130, characteristic polynomial 261. No changes to frozen input blobs.

The four result blobs remain the pins in REPLAY_CUSTODY_20261201.md: 1e7b72156a9ca303241f769dbec7db439073da56, 3c507fecb13b2c107be308208a76ce2749dd5366, f4aad02cd218fd8eeef3df907d2446cc1f084162, 37d26e9eef61192fc6ce497bc8efd436d1e625e3. Their candidate coordinates are strings; the intentionally forced Number conversion is not their ordinary JSON string parsing behavior. Do not confuse them with the bare numeric arrays in the model. Preconditioner unit and positive polarization unit are different fields in different records. The former has 25-digit maximum coefficients in the observed result arrays; it must not be substituted for the latter.

Source pins inspected: search.py 7954fb5e83bbe3c6609616068b6cb4354133de2e; full_lattice.py 481aa4712e9df3398af4d4a6414be28e902bfa16; parent ppav_unit.py 9eecd45721f1e6acfeadff6c671c497d269700e3; construct_ppav.py fa31f60ac18861703c82733c260043c218a03c09; verifier lib.rs bc04074ccf27498211f49b4bd084559153e0cbde; degree_pairing.rs 6e37bc3e4e26a9cbf7ace7635f3ba4c1be3be8fd; qualify.sh f3c8442617a3579eb7ade8fea7d5e4419c9d8507. Producer uses separated coefficient blocks, not alternating pairs on disk. Source inspection verifies the input relationship only, not an arithmetic identity.

## Run report

Executed: connected GitHub live metadata/PR/source reads and deterministic raw-decimal transport diagnostic for six archived JSON blobs; four original input arrays summarized above. Locally command -v rustc and command -v cargo returned no paths; git ls-remote https://github.com/isogeny-labs/lfd-summation-systems.git HEAD failed with "Could not resolve host: github.com". Prior #210 CI qualification (8/8 tests) remains the latest executed verifier control evidence retrieved; no new Rust test, scientific computation, benchmark, search, admission, random seed, paid compute, or independent review. Preserve prior censored reductions. No new vector. No scientific claim promoted to workspace results index (index standing rule: add a record when a result lands); this checkpoint is the workspace handoff for the transport finding only.

Next gate: exact raw-input loading and original-model provenance qualification under the pinned Rust runner, followed by independent arithmetic replay, with matched positive and corrupted-input controls. Keep all scientific and review gates open. Degree 1163 remains the archived result; degree 58 remains a full-lattice existence bound without an explicit target-preserving witness. Genus-130 Jacobian realization, evaluatable map, and whole-method costs remain unresolved.

Runtime GPT-6.2; actual reasoning-effort setting and concurrency ceiling not exposed; peak one coordinator, no child-agent interface available. Bounded audit only. Keep draft/unchecked and release writer after publication.
