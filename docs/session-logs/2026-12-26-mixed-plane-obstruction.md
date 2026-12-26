# Mixed-plane cross-Gram obstruction

2026-12-26. Task branch `research/mixed-plane-obstruction-20261226`; draft PR #724.

## Scope

Formalize the off-diagonal quadratic-form obstruction to replacing the secret plane in the genus-two theta plane-sum collapse with a fixed public auxiliary plane. Preserve the same-plane RM construction and the existing LFD development, root import, and pinned audit set.

## Artifacts

- `formal/ICFallDegrees/MixedPlaneObstruction.lean`, deliberately outside the root import and pinned audit set.
- `experiments/mixed-plane-obstruction/README.md` with mathematical scope and reproduction commands.
- `experiments/mixed-plane-obstruction/verify.py` with the failing non-diagonal witness and diagonal/common-plane positive controls.

## Completed checks

- `lake build ICFallDegrees.MixedPlaneObstruction`: passed under Lean 4.19.0.
- `lake env lean -DwarningAsError=true ICFallDegrees/MixedPlaneObstruction.lean`: passed.
- All four new theorem axiom audits: only `propext`, `Classical.choice`, and `Quot.sound`.
- `python3 experiments/mixed-plane-obstruction/verify.py`: all controls passed (`6.724e-06` distinct-plane failure, `8.784e-16` diagonal control, `7.020e-16` common-plane control).
- `python3 -m pytest -q tests`: 69 passed, 1 skipped.
- `python3 scripts/check_publication_artifacts.py`: 497 checks passed.
- `git diff --check`: passed.
- Pushed sources compared byte-for-byte with the validated local files.

## Remaining validation

The exhaustive `scripts/lean_check_all.py` build did not complete in this environment: its heavy modules exceed the available command windows, and temporary build directories were cleaned before completion. Fork-internal CI has not registered a run. The PR therefore remains a draft pending the repository's full CI/audit or a maintainer-run replay. Existing `docs/ACTIVE.md` is left untouched to avoid clobbering concurrent authors' queue updates.
