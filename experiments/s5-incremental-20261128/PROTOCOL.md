# Frozen incremental S5 gate screen

Frozen before implementation and measurement. The comparison reuses the
exact O-aware one-witness S5 circuit of PR #118; it changes only solver
session lifetime and enumeration mechanism. It is an engineering cost test,
not a new summation polynomial or a measurement of algebraic solver degree.

## Identity

- Curve: `y²+xy=x³+1` over `F_(2^19)`, modulus `524327`.
- Factor-base abscissas: `[1,3,5,6,7,8,11,13]`, same lifts as prior screen.
- Positive prime-subgroup point: `(238313,23725)`, 24 ordered abscissa rows.
- Negative prime-subgroup point: `(165165,232688)`, zero rows.
- Frozen circuit source SHA-256: `b85441ab0ad9dbc19ec9edd4cd6bbef4e5025154f483ec5a20a63200e455cdd7`.
- Frozen predecessor runner SHA-256: `443223a9cc375c37ef21e22637bc8446eab2115b9df932ff150205dba18c5248`.
- Initial solver: Homebrew CryptoMiniSat 5.14.7, one thread, CNF clauses only.

## Procedure and acceptance

Compile one small native incremental runner with the installed
CryptoMiniSat C++ API. It reads the same DIMACS CNF and the 16 leaf-bit
variable IDs from the frozen circuit. Construct one solver, add all initial
clauses, call `solve()` repeatedly, block each returned **leaf tuple** with
one clause, and continue to UNSAT. The cap is 256 distinct tuples or 30
seconds total wall per cold query; an incomplete result is censored. Preserve
solver statuses, model leaf bits, cumulative conflicts, and stderr/stdout.
Every SAT tuple must be independently verified by point addition and must
match the frozen direct row set. A completed enumeration must return exactly
the same row set. Reuse all semantic checks already recorded by PR #118.

Three cold repetitions per target. Each repetition rebuilds the gate input,
starts a fresh native solver process, then verifies its rows. Also run the
frozen direct implementation in a fresh process three times per target on
the same host, charging Python startup, construction, output, and point
checks. Report median wall and CPU for both arms, with full setup, input
serialization, solver work, extraction and verification charged to the
incremental arm. Retain each run, raw solver output, source and input hashes.

The target strata remain separate. Keep the previous Kissat fresh-process
measurements as context only, since solver engines differ. A circuit
implementation speedup does not establish a lower total index-calculus
cost or any exact LFD/F4 degree.
