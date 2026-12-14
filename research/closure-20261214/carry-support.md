# Arithmetic support proof for the witness products

[CarrySupport.lean](../../formal/ICFallDegrees/CarrySupport.lean) proves the exponent and binary-weight calculation from section 3 of [the fourth descent](square.md) for **every** depth k = 5+n with n ≥ 0. This is the arithmetic part of the argument leading to the response table in [the direct Lean descent](witness-descent.md).

The starting exponents x, y, z, u, v are each below 31. The assumptions in `Survives` state that their total binary weight is at most 18 and that a weight-18 term has z ≥ 16. These are exactly the two cancellations checked by [the independent verifier](verify_witnesses.py). The proof is independent of the modulus of the coefficient field.

For a block, put q = 2ᵏ. All n high bits together have exponent q−32. Add that exponent to every block and add 16 in the final three blocks, reducing each result modulo q. The formal weight counts the low five bits directly and the n remaining binary digits by recursion.

| Theorem | Consequence |
|---|---|
| `carry` | For x ≥ 16 adding the higher bits and 16 leaves x−16 modulo q. The weight drops by one from its starting value. |
| `support` | Total weight is at most 5n+20. Equality occurs exactly at starting weight 17 with z,u,v all below 16. |
| `projection` | Reaching that layer with at least four holes in one block is equivalent to z=u=v=15 and one of x,y a single bit, the other a four-bit exponent. |
| `no_alias` | For a fixed increment between 0 and 16 the coordinate transformation is injective on the starting range. Distinct input tuples cannot cancel or combine through exponent reduction. |
| `sharp` | Starting weight at most 18 alone is insufficient. The tuple (7,7,15,15,15) reaches 5n+21 at every depth. |

The projection therefore has exactly the two sets of 25 positions used by [the witness calculation](witnesses.md). The Lean result does not evaluate their field coefficients. It also leaves open the polynomial-to-exponent representation, the construction of lifts and the remaining hypotheses of the closure theorem.

## Replay

With Lean 4.19.0 on PATH, from the repository root run

```sh
cd formal
lean -DwarningAsError=true ICFallDegrees/CarrySupport.lean
cd ../research/closure-20261214
python3 square_checks.py
git diff --exit-code -- square-bounds.csv
```

The Lean file is standalone. The reported dependencies are standard Lean axioms only. The existing finite enumeration checks the supported depths of the 36 input-depth pairs separately.
