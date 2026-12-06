# LFD-ECC2K130-JACOBIAN — bounded witness wire controls

2026-12-06 UTC. Executed deterministic wire controls only; no change in scientific standing.

## Scope, custody and preflight

Default main base observed 913cf9dc543554540f1cd008dffe4a9b6eb2e34d; root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615. Scoped docs, session-logs, crate, tests and .github/workflows AGENTS queries returned 404. #165/#168/#173/#436 merged; #457 was the sole open same-lead result in updated PR search, draft and writer released at 432acfd1bb55266a18179b2335b18ae946667539. Reused its branch after ownership-only commit 0304acb18ab33cc327d5b21f6317639ebea4b6db. Prior #457 hosted 4/4 receipt already published; do not repeat it. Workspace #432 was the released open index draft. Dedicated research-KB/atlas tools not exposed; default-branch GitHub search across workspace/research-kb/knowledge returned the older custody note only. Live canonical source read instead. Local rustc/cargo/gh absent; git ls-remote DNS failure. Connected GitHub used for branch-specific changes. No new scientific randomized experiment (seeds N/A).

## Candidate wire format and resource envelope

Source f3ffcc292ffa1e8ee4f9eac8e2262ab24964660b, blob ae3b0f0344ee13fce3c88b27a03cf900e0af153f, tests/frame_witness_wire.rs in 2026-12-05-jacobian-frame-ring. Independent DTOs, no duplicate arithmetic verification. Existing qualified checker source pin cb8950aa23c695e75da91802ad1bed3a9847e553 unchanged; frozen producer, scalar receipt and target workflow unchanged.

JFWIRE01: fixed 138-byte header (8 magic, 2 dimension, four 32-byte expected digests H/B/determinant receipt/treatment-contract); each one-based row is tag 1, big-endian u32 payload length, u16 ordinal, two signed integer fields, two ring scalars, three prefix-length ring vectors and two n-length ring vectors. Each integer is canonical sign byte + big-endian u32 byte length + minimal magnitude; zero is sign 0 with empty magnitude. A ring scalar uses two integers. For ordinal j, exactly 6j+4n+6 integers; n <= 130, each magnitude <= 16384 bytes (131072 bits). Thus worst legal row payload 21404036 bytes, less than candidate 24 MiB per-row cap. Full worst stream at n=130 is 1957994879 bytes including complete tag, far above 128 MiB candidate stream cap. Cap is a policy censor, NOT evidence a target frame fits or is impossible. Caller-selected lower cap supported. Encoder preflights sizes and allocates one record; parser verifies dimensions, row length, total budget and field count before allocating one row; no full-frame buffer is needed by decoder. BigInt heap/capacity overhead, computation cost and allocator RSS not proven by the wire bound. Final EOF probe consumes at most one extra byte to reject trailing data; external hard deadline required for potentially blocking I/O.

Terminal tag 2 requires n syntactically decoded rows, tag 3 carries typed reason 1..4 (coefficient cap, byte cap, time, memory); premature EOF is Interrupted, invalid encoding or I/O poisons parser. No partial row delivered. Header truncation is an error. Complete means syntax/count only, not arithmetic/target acceptance. Header digests are compared to caller-supplied expected bytes; actual hash computation, receipt authentication, treatment binding and adversarial integrity are not implemented here. A syntactically valid wrong-minor row intentionally decodes (the separately qualified checker rejects it). This layer encodes existing witnesses, not generation of them; no streaming arithmetic replay, file sync or actual external-kill experiment yet. The terminal reason is producer-reported, not independently verified. Preserve frozen contracts.

## Executed controls

Dedicated push qualification workflow source commit fbc457d777c2f6f3ffc37dcc4eed67b5295bbb56, .github/workflows/jacobian-frame-wire-controls.yml. [Run 47644835190](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47644835190), job 146067257227 success. Ubuntu 24.04, Rust 1.85.1 (4eb161250e340c8f48f66e2b929ef4a5bed7c181), cargo 1.85.1. Exact commands from workflow:
```sh
cd docs/session-logs/2026-12-05-jacobian-frame-ring
cargo +1.85.1 test --release --locked --test frame_witness_wire --no-run
(ulimit -v 524288; timeout 120s /usr/bin/time -v target/release/deps/frame_witness_wire-51426f6e5a5fb154 --test-threads=1 --nocapture)
```
Build 4.02 s; build.status=0, controls.status=0; test display 0.00 s and 3200 kB maximum RSS, small controls only. 600 s job limit (below 900 s). Four tests passed:
- wire_every_truncation_and_censor: all strict byte prefixes of two-row fixture, all four typed censor tags.
- wire_rejects_lengths_canonicality_order_and_trailing: oversize row and coefficient, stream cap, invalid signs/leading zero, wrong ordinal, premature complete, trailing data.
- wire_roundtrip_and_binding: exact DTO equality, all four binding mutations, wrong-minor syntax versus algebraic scope.
- wire_signed_nonrational_and_bit_limit: signed ring roundtrip, exact bit boundary and above-cap rejection.

Downloaded artifact 15985463271: ZIP SHA256 4d8504ba5848fa715a0cb9c82af1ab7755261e6130ab38c603877724eb078e8e matches GitHub digest; all eight CRCs verified; head and both statuses read from archive, stdout and toolchain inspected. Input hashes from archive:
```
40931d3259fde94fd75d792a05770378c954dc14356a3305574fbaee445624ae  Cargo.toml
f7c60e339acbbb05bd9a345cd25443dead0e45b725f08b4adbfb8946f3a08b26  Cargo.lock
40a31daec990e98868da8384e90bea7581c8c62524fbecb76ec05be101330596  src/lib.rs
34b22588bd47c0c721ae998f5724112757b505ed9a9462b0680b66bf3b552779  tests/frame_witness_wire.rs
```
Binary digest 1940390d6454567604ca278d93468764731d9108192336a04c4697207f0d173c; binary not downloaded, no independent rerun. The initial source commit cb4b9881a1dbbb73ff7838fa20a2258f59e776a5 used include! of the prior test; corrected before compilation to avoid inner-doc-comment/immutable pin issue. No failed hosted run claimed. Exact analytical bounds cross-checked by integer arithmetic, not target measurement.

## Next and disposition

Next: integrate incremental arithmetic replay using verified prior minor state, without retaining all decoded witnesses, and an actual bounded witness generator (extended gcd/Bezout and exact prefix columns). Add digest recomputation and source/arm/determinant binding, authenticated terminal/status and external-kill durability, maximal-dimension memory/byte/time controls and independent reviewer. Then only after existing review/admission, authorize unchanged sequential target direct/PLU arms. No actual target frame or theta computation, aggregate CI, independent scientific review, new realization or nonexistence result.

## Run report

GPT-6.2; exact version, effort control, provider session ID/run hash and concurrency cap not exposed; peak one coordinator, zero delegates. No independent agents available. Keep draft, no merge requested. All research confined to this lead.
