# Fixed rectangle first-hit prefix-word controls

Lead LFD-ECC2K130-NONGALOIS-COVER only; successor to merged PR468. Preparation while awaiting admission of earlier replays. No changes to any frozen input, existing Rust source, cap, or CI workflow. The separate append-only fragment `parity_quotient_prefix_word_controls.rs` (blob 92e1d7b70ff58e388037ba3cbfe846a74f674767) is **uncompiled and unexecuted**.

## Deductive control

For the fixed rectangle support [(0,0),(0,1),(7,0)], h=(1,0), q=7, k=3, source blob 3c4d23fcf3e3d7892806e33fc9a605723615c216, the successful ordered tick word is

```
POWER POWER POWER ROW DOT DOT ROW DOT DOT ROW DOT DOT GCD WIDTH WIDTH
```

The period check computes 2^3=1 mod 7. All three ordered rows have residue zero, gcd(7,1) costs one remainder and gcd(7,0) costs none. Both widths are charged; the certificate returns Excluded(4). The full logical vector in ROW,DOT,GCD,WIDTH,POWER order is [3,6,1,2,3].

If all nonbudget predicates follow this successful path, a cap vector c causes the first refusal at the earliest word position j with prefix count for the next lane equal to c for that lane. Proof: induction over completed ticks; the cap is tested before increment, so all prior ticks are identical to the uncapped path and the refused tick leaves the entire prefix unchanged. If no such j exists the complete result is unchanged. This is a fixed-path lemma, not a global claim for other supports or early nonbudget refusals.

For each of the 15 word positions choose the full cap vector with only the next lane reduced to its literal prefix count. Each resulting cap vector is distinct; each exposes exactly one refusal position. A full-cap success and two mixed-cap controls supplement those 15 single-lane refusals. In particular [0,6,1,2,2] refuses POWER after [0,0,0,0,2], even though ROW has smaller lane number; [2,0,1,2,3] refuses DOT after [1,0,0,0,3], even though ROW will also exhaust later on the uncapped path. Both mixed cases distinguish temporal order from lane-number order.

The single-lane prefixes have 0+...+14=105 completed events. Summing separately by the word positions of each lane gives [24,39,2,1,39]. Add the complete call [3,6,1,2,3] and the two mixed prefixes above to obtain [28,45,3,3,47], sum 126. These are expected counts, not observations. The 18 calls have conservative componentwise bounds 18 times ENVELOPE = [144,288,4608,36,2286]; these do not bound process memory or time. The original 24-call replay is still a separate obligation; the new test does not replace it or establish a complete transcript for other fixtures. No seeds or random treatment.

## Reproduction gate

First qualify the three original source-bound replays in PR468 in the specified order under approved whole-process limits. Then independently review and separately admit this exact concatenation; verify original and fragment blob IDs and record the concatenation SHA256. Proposed command, not executed: concatenate the two files with a separating newline, then `rustc +1.90.0 --edition=2021 --test -C overflow-checks=yes -D warnings combined.rs -o prefix-test`; run `./prefix-test --exact fixed_rectangle_prefix_word --nocapture --test-threads=1` under separately approved hard wall/RSS/output caps. Record compiler identity, statuses, stdout/stderr and all censored outcomes. Existing 20M weighted cap is unchanged; do not substitute the scratch event envelope for it.

## Run report

Verified live main 8ebd00f4086cffb871f55377a95c0b81a39ef44b, AGENTS and docs/ACTIVE, PR468 merged and no open same-lead writer before tracking PR482. All three original blobs match the checkpoint; PR458/465/468 discussion timelines empty. Scoped AGENTS probes 404. Local rustc/cargo/gh unavailable; git ls-remote DNS failure exit 128. Direct research-KB/atlas MCP not exposed; workspace search surfaced prior record #351 but not independent review/admission. Static source review and hand arithmetic only, no executable tests, no independent review, no admission, no frozen or paid execution or standing change. GPT-6.2 family, exact effort/build/session/run hash and concurrency cap unknown; peak one coordinator, no delegation/effort controls exposed. Preserve PR84/159/176 and all lifting/Weil/target/transfer blockers. Next: obtain independent review and explicit admission for original, literal, quotient in order; archive their exact receipts, then separately qualify this fragment. Bounded preparation writer released after checkpoint publication.
