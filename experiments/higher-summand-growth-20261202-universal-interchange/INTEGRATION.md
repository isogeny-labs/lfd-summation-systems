# Integration and qualification scope

Parent PR #365 continues LFD-HIGHER-SUMMAND-GROWTH. The universal padded
interchange theorem is locally kernel-qualified and independently reviewed.
It is a component of the continuing growth/source-binding task, not a proof
of the full higher-summand growth theorem.

## Completed local checks

- N11 has thirteen declarations, all checked with Lean 4.19.0 and the pinned
  Mathlib revision. The final theorem has only the arbitrary commutative-ring
  instance and its degree/coefficient parameters.
- The registered `PaddedResultantProof` target now includes N10 and N11.
  `lake build PaddedResultantProof` passed with 2,939 targets reported. The
  unchanged dependency manifest is recorded in the proof receipt.
- The independently implemented Rust controls passed 4,300 canonical cases,
  2,700 repeated-root product checks, 100 unused-tail checks, and 108
  independent determinant comparisons. All five mutations were detected.
  The frozen inputs, actual compiler/run commands, and resource bounds are
  recorded separately. CI now replays these controls and compares the exact
  saved CSV and summary.
- Independent semantic and receipt review passed for the exact N11 source
  digest. It explicitly separates the universal proof from finite tests and
  from the remaining recursion and native-source obligations.

## Canonical receipt refresh

Registering the new dependency chain changes `formal/lakefile.toml`. The
unchanged publication guard consequently reports exactly one stale saved
source hash, that file, among 457 checks. See
`publication-before-refresh.json`. This is an expected receipt dependency,
not a successful publication qualification.

The next publication step is to obtain the actual hosted canonical full
audit, verify its exact source inventory and allowed axioms, adopt its
unmodified generated receipt, then run the unchanged paper builder and
publication guard. Neither a manually edited digest nor a weakened checker
can establish that chain. The required offline TeX configuration has been
restored from the previously qualified configuration and installed resources;
that preflight has not yet rebuilt the manuscript.

Local N11 qualification and focused library integration are complete. Hosted
whole-project qualification and the resulting receipt refresh are pending at
this checkpoint. New recursion work proceeds locally while hosted CI runs.

## Run report

- Model: GPT-6 Astra Pro.
- Exact model version and thinking setting: unknown, not exposed.
- Canonical model argument: `gpt-6-astra-pro`.
- Run hash: `rh1-78b4f8e102b0e050`.
- Session: workspace `0fa0dde44471`, Higher Summand Growth Proof.
- Workers: root plus three proof, independent review/control, and
  runtime/source-adapter workers; a single Lean/Lake execution owner.
- Paid compute: none.

The full growth result, all-n grouping/source equivalence, normalized-source
binding, and prime-field target existence retain their prior open standing.
