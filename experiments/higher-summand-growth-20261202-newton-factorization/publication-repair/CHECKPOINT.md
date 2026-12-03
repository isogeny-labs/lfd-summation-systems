# Publication-receipt repair checkpoint

## Status

The nine-declaration Newton/root-product proof is qualified and merged in
PR #331, source head `d42db2a1c0ae06e07f807b6262071356ceef54f1` and merge
`91c595e31ed6f070476c677edc9d1015c6f46e88`. The new hosted Rust control step
also passed. The remaining publication-receipt repair is not complete.

Tracking-only PR #336 was merged externally before replay evidence was
available. That merge does not mean the stale receipt was repaired.

## Exact failure

Hosted run `46997638627`, Python job `143881475146`, failed only the saved
publication consistency check for
`ic-lean:source_sha256:formal/lakefile.toml`. Adding the registered N8/N9
proof library changed that file, while the older saved build receipt kept
its previous hash. The unchanged local publication checker reproduces
exactly this one failure among 452 checks. No theorem or axiom failure was
reported by that check.

## Actual recovery attempts

The initial prebuild and a materially safer `LEAN_NUM_THREADS=1` retry both
were killed in the existing `ICFallDegrees.GeneratedPrimeLower` module:

| Attempt | Outcome | Wall time | Peak child RSS |
| --- | --- | --- | --- |
| Canonical heavy prebuild | Lean exit 137 | 60.1 seconds | 3,652,872 KiB |
| Serial-thread retry | Lean exit 137 | 52.1 seconds | 3,666,024 KiB |

Neither emitted a Lean proof diagnostic. The observations are consistent
with an external memory limit, but no cgroup limit was exposed. Further
unchanged local retries were stopped. No saved successful receipt was
hand-edited, no toolchain/configuration/axiom allowance was changed, and
no paid compute was launched. All 295 frozen source/configuration/validator
files match `source-before.json`. The two failed-run logs, resource records,
and exact publication failure are retained here.

## Remaining dependency and exact continuation

The hosted Lean job `143881475671` in run `46997638627` has passed its
heavy prebuild and was still executing the full build at this checkpoint.
Its `lean-audit` artifact was not yet available. The repair branch and the
hosted proof head have identical Lean source, pins, and validator scripts.

1. Obtain the completed hosted run's fresh `lean-audit` archive. Verify its
   advertised digest, exact tested source, completed canonical audit step,
   pinned toolchain and Mathlib, all source hashes, all 679 default audit
   declarations, allowed axioms, and sparse-demo success. An always-uploaded
   artifact's existence alone is insufficient. The separate all-module
   qualification status must also be reported accurately.
2. Only after those checks, adopt the canonical generated Lean receipt and
   logs. The refreshed source inventory must include five files omitted
   from the old report; inventory coverage alone is not their qualification.
3. Run the unchanged canonical paper builder against that verified receipt,
   using the original Tectonic engine. The paper worker prepared a complete
   snapshot and rendered all 66 original pages. Compare every regenerated
   page and extracted text; change no mathematical manuscript claims.
4. Refresh only the resulting submission digest/provenance metadata, retain
   historical evidence, then require the unchanged publication checker to
   pass. Publish the actual generated receipts, build evidence, and review.

The prepared paper state is described by `paper-build-environment.json`,
`paper-original-manifest.json`, and `paper-original-pages.json`.
`PROVENANCE_REVIEW.md` gives the independent adoption/review conditions.
The original PDF and rendered comparisons can be reproduced from Git;
their temporary copies are not relied on as the sole durable evidence.

This checkpoint preserves a real resource/dependency blocker. It neither
promotes the full growth theorem nor labels repository CI as passing.
