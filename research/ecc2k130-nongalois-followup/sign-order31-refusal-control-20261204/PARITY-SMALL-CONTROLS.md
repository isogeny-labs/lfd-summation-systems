# Matched parity small-control implementation

Lead LFD-ECC2K130-NONGALOIS-COVER only. Successor to #451 merged eb3a8bb56e9f6b857bfc2e06d109274655f4c1c8. Tracking-first #452 3663b8b66bd5bb019ffb4c278a7d3024b42aefe0, association 828a21bdc3e249d0192aaf4611d37e4db96da7f9. #84/#159/#162/#176/#178 verified merged. Exact open lead search empty at startup; previous bounded writer released. Pinned manifest 66d20d9940ac188d9d6c9d83ea9a94eadf39e636, parity gate 54cc2d37441fd542e0c53bf627b22cc7c3fc7ec9, latest session fdce68c3cd8e5fa267badd410b43d4270094a2e2, root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615. Three scoped research paths 404. Exact GitHub KB/atlas search empty, live MCP catalog unavailable; no novelty claim.

## Prepared controls (not executed)

Source parity_small_controls.rs, Git blob 9aeb4518cf9f64d3d3f87b0fa4be9e858775c78c, code commit e00bf558369823a6fd84620949cb9cca5dd2861b.
- Six frozen small supports at scales 1,2,4: 18 matched rows, hull at most 13 states. Dense subset-permutation determinant over F2[T], transitive-closure SCC partition, product of block determinants and equality against unscaled support. Zero, constant, nonzero lower endpoint and multi-term cases.
- Four toy affine sets, exhaustive point counts at extension degrees 1..4 with moduli 0x3,0x7,0xb,0x13. Signed counts (1,-1,4,-1), Euler exponents (1,-1,1,0) and expected prefix 0x1b, compared against signed products of one-variable row determinants and formal inverses. This uses an independent finite-field enumeration rather than parity traces.
- Free-coordinate pair and dependent-coordinate negative with explicit bivariate carry matrix. The free-coordinate positive uses the one-dimensional determinant (the unused coordinate hull is the singleton 0); it is not a full multivariate manifest enumerator.
- No randomness: seed_manifest=[].

Hand audit: det(I+T I_2)=1+T^2; zero polynomial gives 1, constant one gives 1+T. For the signed toy counts the Euler factors are (1+T)^(-1)(1+T^2)(1+T^3)^(-1), giving 1+T+T^3+T^4 through degree four. For the one-coordinate row signs, the empty subsets cancel; the full equation on the nonzero stratum has exponent -1, on zero stratum +1. The SCC comparison deliberately shares the determinant backend; it tests factorization, not independent determinant implementation.

## Bounded scope

Subset DP at most 13*2^13 column slots per determinant (one 8192-entry u32 DP payload), reachability at most 13^3 inner updates per graph, and sum d_i*2^d_i <=13*2^13 for block determinants. These are loop/payload envelopes for the scratch code, not an instrumented full diagnostic meter. No frozen row execution or target factor result. Preserve 20M frozen weighted cap, all seven negative regressions, earlier PR84/159/176 conclusions.

## Run report

GPT-6.2 family; exact build/effort/run hash/session/agent cap not exposed; peak one coordinator, no delegation controls. Local rustc and gh absent; git ls-remote failed DNS. Connected GitHub branch used. Source review and hand identities only; zero new executable tests, no independent review, no paid/frozen computation, standing promotion or timing. Command: rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test parity_small_controls.rs -o /tmp/parity-small; timeout 90s /tmp/parity-small --nocapture --test-threads=1. Next: wire and recover exact source-hash-pinned hosted small execution; then qualify separate manifest traversal/parity graph meter before any frozen admission. Full nonabelian lift, Weil match, target action, evaluatable transfer, yield and total cost remain open. Official workspace validator pending. Retain draft; bounded writer released after evidence.
