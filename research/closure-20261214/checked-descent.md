# From a successful check to the budget theorem

[CheckedDescent.lean](../../formal/ICFallDegrees/CheckedDescent.lean) links [the executable checker](witness-check.md) to [the direct descent](witness-descent.md). It applies to arbitrary input coefficient functions and pairs of shift lists. It makes no assumption about the rank of a matrix.

* `in_box` proves a nonzero coefficient of the zero-extended convolution lies in the 31×31×31×17×17 box. All five coordinates are checked before a lookup. This also rules out aliasing in the flat input representation when an unshifted index is out of range.
* `supported` and `degree` combine this with checker acceptance. The weight after adding the bits is at most 5n+20 at every depth 5+n.
* `route_eq` translates both checked projections to the exceptional coefficient profile indexed by the multiplier and the block being read. The forward response is the selected unit or zero. Reversed and higher-bit responses are zero.
* `witnessData` produces the expansion required by the direct theorem. For a selected unit, subtract the corresponding lift. In either case the remainder has zero exceptional coefficients. The ordinary span hypothesis makes this a legal correction.
* `descend` applies the direct theorem. Its result is equality at the lower budget for rows of the requisite degree that are reachable at the next budget.

## Exact proof boundary

The finite checks enter as an explicit premise for each of the two lists. The compiled replay tests that premise on the supplied data. In the theorem, `Instance` separates the following additional facts.

1. Coordinate and lift indexing, exceptional unit lifts, and linear subtraction within the reachable space.
2. Every reachable row whose exceptional profile is zero lies in the span of ordinary lifts and lower reachable rows.
3. A supported convolution can be realized by a reachable row below the budget. Its products read out the two projections via `route`. This requires the coefficient interpretation in the chain quotient, block permutations, and the last multiplication rule. The arithmetic support result of #631 supplies only part of this proof.

The final theorem also needs ordinary links, full lift spanning up to residuals, and the enlarged space's intersection property. These hypotheses remain open for the concrete chain specialization.

Run `python3 -B replay_lean.py` here with Lean 4.19.0 and the prerequisites of [the replay](witness-check.md). It builds the bridge with warnings as errors, prints the axiom dependencies and reruns the sixteen combinations and four negative controls.
