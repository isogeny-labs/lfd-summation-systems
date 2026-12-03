# Independent review: N39 exact conjugation of finite valuations

## Verdict and exact source

**Pass for exact normalized valuation transport, including branch points.** I independently read the entire final source and its gate and matched the final qualification evidence without a Lean rerun. The source is `formal/ICFallDegrees/GrowthEllipticConjugationValuation.lean`, SHA256 `1ddcd430d9163f9798937998df9b4bd64e147a8e9e542244356929b0bccf0290`, Git blob `c006a9774f5f9a5467d9ab2729a67e6ead7907a5`. The final command exited zero in 19.861 seconds with fourteen permitted axiom lists. All source, log, direct dependency/import, manifest, command, name, and axiom-map bindings agree.

## Exact normalization, not merely equivalence

The generic uniqueness law starts with equivalent integer-valued valuations and an actual element π whose value is `ofAdd(-1)` for both. Every nonzero f is written as a valuation unit times π to an integer power using N33's factorization. Equivalence preserves value one, and the shared normalized value fixes the value of the power. Thus the valuations agree exactly, including f=0 by a separate branch. No unrestricted rescaling of the value group is silently identified with equality.

The actual local-image transport has the correct direction. A fraction a/s integral at P=(t,Y) is sent by the existing field conjugation to σ(a)/σ(s). The existing point-evaluation identity and involutivity show that σ(s) has nonzero evaluation at the opposite point, so it is a valid denominator in that actual point localization. This constructs a witness in the opposite local ring; it does not assume a local-ring isomorphism or a valuation transport theorem. A small equality adapter only identifies equal ordinate arguments and their equation proofs.

## Unified actual finite valuation

The unified valuation uses the maximal height-one prime of the existing `PointLocalRing`, whose DVR structure is supplied by N37's all-point theorem. It agrees with the previously constructed nonbranch and branch valuations on their precise carriers. The integer-ring theorem is the proved N38 local-adic identification. Its coordinate-unit theorem uses actual point evaluation and localization units.

For the short curve, y maps to -y, x is fixed, and constants are fixed. Nonsingularity passes to the opposite point by the existing affine theorem. The valuation-ring image implication is proved in each direction using conjugation involutivity, and the pinned equivalence criterion gives equivalent valuations.

The proof then supplies the missing normalization separately in both cases. If Y≠0, the hypotheses 2≠0 and nonsingularity give the existing nonbranch point and x-t has value `ofAdd(-1)` at both opposite points; conjugation fixes it. If Y=0, the nonsingular branch guards give y as the uniformizer, and conjugation sends it to -y with the same value. No use of x-t as a branch uniformizer occurs.

Finally, exact valuation equality is evaluated on σ(f), and σ²(f)=f gives the stated orientation:

```text
V_(t,Y)(σ(f)) = V_(t,-Y)(f).
```

There is no nonzero-f restriction, and the equation remains valid at a branch point where the opposite point is the same point. The proof does not assert that each fiber consists of two distinct points.

## Guards and scope

The generic localization-image theorem applies to any affine Weierstrass point equation. The unified short-curve valuation and exact transport retain nonsingularity and 2≠0 explicitly. A global discriminant or algebraic closure is not presumed. The source supplies no global fiber enumeration, norm-fiber formula, finite support, degree sum, global product formula, height, circuit spread, or FEI result. Differential regularity is a separate N38 result and is not used as a substitute for conjugation transport.

The final repairs expose the existing involution and ordinate equality at the needed dependent types. They introduce no alternate local ring or normalization. This review accepts the exact local statement and recorded kernel qualification, without a new whole-project or hosted replay.
