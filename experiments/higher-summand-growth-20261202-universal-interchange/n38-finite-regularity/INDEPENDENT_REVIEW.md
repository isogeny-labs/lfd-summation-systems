# Independent review: N38 finite-point derivation regularity

## Verdict and exact source

**Pass for the actual localization-image preservation, valuation-integers identification, and resulting finite-place differential estimates.** I independently read the entire source and gate and verified the final source-bound evidence without running Lean. The source is `formal/ICFallDegrees/GrowthEllipticDerivationLocal.lean`, SHA256 `869acbefc1edb1305baa184221a6ef3a792a2fcc80c598a9b6920fd7ba8408a4`, Git blob `220706e930a980b117fa5a85895f93c751aceb92`. The final command exited zero in 16.476 seconds with exactly fourteen permitted axiom lists. Source, all four project imports and dependency hashes, log, manifest, final command, printed names, and axiom maps match.

## Generic localization computation

The generic statement starts with an actual derivation d:A→A, its exact N28 extension to the fraction field F, and a compatible localization A→B→F at M contained in the non-zero-divisors. For z represented by a/s in B, the proof supplies the concrete element

```text
(s*d(a)-a*d(s))/s²
```

in that same localization. The squared denominator is an element of M. Its image equals the derivative of the image of z by the existing quotient rule and N28's algebra-map computation. The numerator sign and denominator power are correct. There is no assumption that d preserves M, the localized prime ideal, or the maximal ideal; none is needed for the localization-ring image to be preserved. The proof does not construct a second derivation or choose an alternative fraction field.

The point specialization takes M to the actual point-evaluation kernel's prime complement. Its non-zero-divisor condition comes from the existing domain/localization interface. Thus image preservation is established for every actual point-local ring, even before a nonsingularity or DVR premise is supplied. This is a statement about the local ring's image in the field, not a claim that every point is smooth.

## Actual valuation ring identification

For a local Dedekind domain B and a supplied height-one prime p, the existing adic valuation has every image of B at value at most one. Conversely, each height-one prime is maximal; local uniqueness identifies all of them with p. The pinned `mem_integers_of_valuation_le_one` theorem then puts any field element of p-value at most one in the actual image of B. This proves `Valuation.Integers B` for the actual valuation, including the injection. It does not replace the valuation by an abstract equivalent value group. If B is a field there is no supplied height-one prime, so the generic statement introduces no false nontrivial-valuation case.

The small regularity adapter uses precisely this image identification: choose a local representative of an integral field element, apply the proved image-preservation witness, and use integrality of every local image. It therefore discharges the full N33 regularity premise `v(f)≤1 → v(δf)≤1` for the concrete derivation.

## Nonbranch and branch consumers

The existing target valuation retains its point equation, nonsingularity, and `Y≠negY(t,Y)` hypotheses. Its local ring is proved to be the integers of that same valuation, and the exact unscaled N28 δ preserves it. N33 is then applied with the existing x-t uniformizer, whose value is `ofAdd(-1)`.

At a branch point, N37's root and derivative guards are retained. The integers are the same `BranchLocalRing`, already an abbreviation for the actual point localization. Its uniformizer is y, with value `ofAdd(-1)`. The proof does not incorrectly use x-t as a branch uniformizer; N37 gives its order two. No extra characteristic-two exclusion is added to the guarded branch statements.

Both cases conclude the same one-step loss and normalized iterate bounds, using the actual field division and N33's established zero and n=0 cases. For a valuation unit the normalized iterates remain integral. This last estimate is the needed zero-pole contribution away from the later monomial support. The estimates concern the unscaled δ throughout; they do not establish regularity for δ/(2y).

## Scope

The module proves local-ring preservation, not maximal-ideal stability. Indeed the derivative of a local parameter can be a unit, which is fully consistent with the source. It supplies no complete closed-place classification, residue-degree sum, conjugation transport, finite support, global product formula, common pole divisor, height, circuit spread, or FEI theorem. Those are separate consumers of these local estimates. This review accepts the exact local statements and their recorded qualification, without a new whole-project or hosted replay.
