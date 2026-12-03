# Independent publication-receipt review

Date: 2026-12-02 (America/Los_Angeles). Parent repair: PR #336.
Reviewer: `/root/research_state`, separate from the receipt/runtime and paper
build workers. No Lean execution or receipt/source mutation by this reviewer.

## Initial diagnosis

Read-only source and digest comparison at repair tracking commit
`f81da38fbb2f04edbcb437146f458a6ed3249bba` agrees with the unchanged publication
guard: among the entries already recorded in
`experiments/ic-lean/verification.json`, exactly one digest is stale:

| File | Recorded SHA256 | Current SHA256 |
| --- | --- | --- |
| `formal/lakefile.toml` | `fb31f690e72083a4c426f1074e733a57bbba3cba77e57c3d3b26769fe0b8703a` | `6be5476955ad7be494a606f93b9f52a1ab5c2640e0c5937d3939f3ae2ced727a` |

The existing paper receipt is internally consistent before refresh; it hashes
the previous Lean receipt. Updating the latter therefore requires refreshing
the dependent paper receipt through its canonical builder.

The canonical source inventory also includes five files absent from the old
receipt: `GrowthSlice.lean`, `SummandGrowthTransfer.lean`,
`N8PaddedResultantProbe.lean`, `N8S4SymmetryProbe.lean`, and
`N9PaddedRootProduct.lean` (the first two under `formal/ICFallDegrees/`).
Canonical regeneration should expand the recorded source inventory from 289
to 294 entries: 290 Lean sources plus the toolchain, Lake configuration,
manifest, and verifier script. This inventory count is not a count of
kernel-audited declarations or independently built modules.

At this checkpoint all formal sources, Lake configuration, and the canonical
verification, paper-build, and publication-check scripts match the published
proof head `d42db2a1c0ae06e07f807b6262071356ceef54f1`. The refresh should not
change those sources or acceptance criteria.

## Canonical dependency chain

1. `scripts/verify_lean_fall_degrees.py` scans the complete specified source
   inventory; builds the default `ICFallDegrees` target; runs `Audit.lean` and
   `SparseDemo.lean`; checks the expected audit declaration set, allowed
   axioms, executable-demo output, Lean 4.19.0 and the actual pinned Mathlib
   revision; then writes the four canonical verification/build/audit/demo
   outputs. A changed digest alone does not justify marking this run passed.
2. `scripts/build_ic_curve_paper.py` reads the regenerated Lean receipt,
   regenerates the data macro and figures, builds the PDF using its existing
   warning/reference/overflow gates, and writes
   `experiments/ic-curve-paper/verification.json` with the new dependency and
   output hashes. Its deterministic source date and explicitly selected
   TeX engine are preserved and recorded.
3. `paper/eprint-curve-lfd-bounds/EPRINT.md` is refreshed only for generated
   artifact digests, observed page count if needed, and a truthful dated
   provenance note. Manuscript and abstract text, mathematical claims,
   author/license decisions, historical archived receipts, and proof-status
   classifications are not changed by this repair.
4. The unchanged `scripts/check_publication_artifacts.py` must pass after
   refresh. It checks saved-file consistency, not a fresh theorem proof.
   Passing it does not replace the preceding canonical execution evidence.

The default `Audit.lean` declaration set remains 679. The N9 nine-declaration
receipt is separate. Full-module CI is also separate, so neither source
inventory coverage nor the default audit should be described as proving every
new standalone module.

## Local attempts and hosted fallback

The retained `heavy-build.log` and `heavy-serial.log` both report that
`ICFallDegrees.GeneratedPrimeLower` exited with code 137; they contain no Lean
proof diagnostic for that failure. The recorded interpretation is consistent
with an external memory limit, with no exposed cgroup limit and no trigger of
the available-memory safeguard. These are failed local preparation attempts,
not completed canonical verification or mathematical refutations.

The `local-attempts.json` record accurately says the canonical verifier did
not run and its saved verification JSON was not changed. A hosted result from
run 46997638627 is an acceptable alternative when it is source-bound:

- Verify the exact run/head/job and successful canonical verification step.
  The audit artifact is uploaded with `if: always()`, so artifact existence
  alone is insufficient.
- Verify the archive digest and identify the fresh canonical receipt and
  logs, avoiding unrelated archived copies inside the same artifact.
- Require `build: passed`, the expected 679 declaration names and permitted
  axiom sets, no placeholders or project axioms, the demo success record,
  Lean 4.19.0, and the pinned Mathlib revision.
- Compare every regenerated source digest with the repair checkout and
  independently verify the expected inventory has no missing or extra entry.
- Keep hosted execution distinct from local replay, and report the all-module
  job and aggregate CI conclusion separately.

## Final-review acceptance criteria

The final review will check the actual refreshed files and execution logs,
including these invariants:

- Every new saved digest matches its file, and the generated Lean receipt's
  audited declaration map agrees with its fresh `axioms.log` and `Audit.lean`.
- Canonical output provenance is tied to a successful local run or the exact
  validated hosted artifact; failed local attempts remain recorded.
- All original declaration sets, substantive theorem/source files, manuscript
  text, abstract, source data and limitations remain unchanged. The five newly
  inventoried files are recorded without converting inventory into an audit
  claim.
- Generated paper outputs come from a successful canonical build with zero
  warnings and overfull boxes. If the PDF or figures change, compare their
  content and presentation with the saved original artifacts before adoption;
  no byte-reproducibility claim is inferred from a different build environment.
- The submission sheet matches the actual output digests and page count and
  describes the current replay without rewriting historical provenance.
- The unchanged publication guard passes; source-repository CI and workspace
  index status remain explicit and are not inferred from this check.

Final refreshed-artifact review is pending at this checkpoint.
