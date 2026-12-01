# Higher-summand growth — recovery checkpoint (2026-12-01)

Lead: LFD-HIGHER-SUMMAND-GROWTH only. Active, written candidates; no new certified theorem. PR #171 succeeds #163, which merged tracking only while the files were being recovered. The repository's AGENTS.md (blob 16dce767a08cc83c1157f1f9f2465051ba118615) and tools/goal_brief.py (3a3e94b050f1960a7ea721aea729f582f8885dfd) specify open draft PR and ACTIVE.md ownership, not Conductor. Current main was checked at a2750d750f6be06feca674c57ce4020963ba3192; open PR search for higher summand found no successor before creating #171. Scope-specific AGENTS.md lookups under docs, docs/proofs, formal, formal/ICFallDegrees and experiments returned 404. Nov 23 lead session log and GrowthSlice.lean read; Nov 30/Dec 1 shared dated logs returned 404. Workspace results index blob 418a8fe17f13640d3d12c931894d37ce306b51b5 had no matching lead; atlas README unreadable and research-KB tools not exposed. No claim of exhaustive literature review.

## Recovered files

Four original directories, unchanged bytes:
- projective-bridge: projective resultant zero-property and selected prime-field existence candidate.
- grid-unit: normalization/grid unit-ideal candidate; GrowthSliceGridUnit.lean is archived outside formal/ and is UNCOMPILED.
- affine-resultant: alternative algebraic nonvanishing and source specialization.
- quadratic-norm: unified padded determinant identity and seven written controls, preferred next obligation.

Each original SHA256SUMS was executed using sha256sum -c SHA256SUMS in its mounted directory; all 13 listed payload checks passed. Local git hash-object for all 17 files was matched against GitHub-created blob SHA; exact original bytes retained. Historical run logs and handoffs are frozen, so references to missing tracking/ownership there describe their original runs, not the present PR. The historical notes mention an earlier source-bridge directory not available in this run; no claim that it was recovered. No new randomized inputs, execution or timing. Local git ls-remote failed DNS (Could not resolve host: github.com); command -v lean lake rustc cargo returned no paths. Connected GitHub permitted archival publication; no compiler gate bypass or scientific promotion.

## Review and next step

The latest determinant argument uses the prescribed degree d even when P drops degree. For Q=lambda(z²+bz+c), lambda a unit, the multiplication matrix of the remainder r0+r1 z on the quadratic quotient has determinant r0²-b r0 r1+c r1². Block triangularity contributes lambda^d. This is an algebraic candidate; the exact row ordering and degree hypotheses must be bound to the actual recursive definition. No new theorem or independent review is represented by the custody checks. Prior #45 target-side C_m=4(m-2), prior #49/#50 zero-cost conditional slice and written 1/14 lower slope remain unchanged; 1/4 is conjectural.

Next: in formal/ with leanprover/lean4:v4.19.0 and pinned Mathlib, implement the coefficient-column replacement identity using degreeLT and monic division; derive the repeated-root and coprimality corollaries; bind actual recursion, compile the grid-unit module, connect source specialization and target existence to GrowthSlice.slice_lfd_gt, and independently review. Keep FEI/CurveModel premise explicit. Run lake build for touched modules and print axioms; no proof completion claimed until these checks pass. Workspace result index is not promoted: the original handoffs are retained here and this archival record is a pointer for the next workspace index update after review.
