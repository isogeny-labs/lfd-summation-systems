# Padded even-power evaluation: local qualification

The five declarations in `formal/N13PaddedPowerEvaluation.lean` are locally
kernel-qualified and independently reviewed. The exact source SHA-256 is
`fb2a4687c4ecac00b846584f3a79437bea4a5489d9c0920f9fd3a1c043b49dfb`,
Git blob `1044cd41787d494ef303158a5b0b37a29c8d3f0d`.

For every commutative ring, prescribed degrees d and 2k, coefficient function
F, and scalars A,t, the central theorem proves

    Res_(d,2k)(F, coeff(C(A) * (X-C(t))^(2k)))
      = A^d * paddedPolynomial(d,F).eval(t)^(2k).

It includes zero divisors, vanishing amplitude, repeated roots, and empty
blocks. The even prescribed second degree is explicit. It is the adapter
needed to evaluate the quartic factor obtained from S4 after an order-two
pair specialization; it does not assume or prove the recursive grouping step.

The sole Lean owner ran the actual importable-module command on pinned Lean
4.19.0 / Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. It exited 0 in
3.799 seconds. All five expected axiom lists contain only `propext`,
`Classical.choice`, and `Quot.sound`. The source compiled without repair.
`summary.json` binds its compiler output, source, N11 dependency, and manifest.

`INDEPENDENT_REVIEW.md` verifies the final statement and exact source binding,
including d=0, k=0, the zero ring, amplitude exponent d, and the even-swap
orientation. No additional finite check is presented as a universal proof.

This module is not in the first N11 hosted snapshot. Clean registration and
hosted audit will accompany the subsequent canonical-recursion component.
The all-n symmetry/native-source proof, normalized source membership, target
existence, and full higher-summand growth theorem remain separate work.
