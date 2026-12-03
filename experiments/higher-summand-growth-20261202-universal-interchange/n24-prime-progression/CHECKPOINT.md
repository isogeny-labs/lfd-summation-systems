# N24: arbitrarily large primes in the required class

Status: locally kernel-qualified and independently reviewed. Parent task PR #365.
This is the exact prime-supply component; the full higher-summand growth theorem
remains open.

## Endpoint

`HigherSummandPrimeSupply.exists_prime_gt_two_pow_dvd_sub_one_mod_three`
proves, for every natural k and L,

    exists p > L, p.Prime and 2^k divides p-1 and p % 3 = 2.

The source instantiates pinned Mathlib's
`Nat.forall_exists_prime_gt_and_eq_mod` at modulus 3*2^k and residue
1+(2^k)^2. The residue is two modulo three and one modulo 2^k. Existing gcd
laws establish its coprimality with both factors, and hence its unit status
in ZMod of the full modulus. Restricting the returned congruence yields the
exact two required conditions. Primality gives 1 <= p before the natural
subtraction p-1 is used.

The endpoint includes k=0 and arbitrary L. A later curve application must
choose L at least 3; this component intentionally does not impose that
application-specific guard. L may be any expression in later parameters,
so the supplied primes can exceed all fixed grid and characteristic bounds.
It does not promise an efficient prime search or one prime for all depths.

## Exact qualification

- Source: `formal/N24PrimeProgression.lean`.
- SHA256: `c8ed8d5bc4d826d36326232a66ec652b7176b105aaac22238712cb1b7ce70a9e`.
- Git blob: `2b527a8abc1a04c13b27ca3656f2fb767ef2cbaa`.
- First focused compile: passed unchanged.
- Final importable compile: exit 0, 5.488 seconds.
- Audited declarations: 3, with only the permitted
  foundational axioms propext, Classical.choice, and Quot.sound.
- Compiler: Lean (version 4.19.0, x86_64-unknown-linux-gnu, commit 6caaee842e94, Release).
- Mathlib: `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
- Compile-log SHA256: `e59d46e1a05fed97d64bcca1832ccd1a1628e9444563eb2ae61d47c4822dab44`.

`PROOF_MAP.md` records the six-field gate and dependency assembly before the
source edit. The proof worker performed all Lean execution; the source author
did not launch a competing compiler. `INDEPENDENT_REVIEW.md` and its receipt
bind a separate review of the exact source, k=0, congruence orientations,
quantifiers, unit premise, and subtraction guard. No new axiom, placeholder,
native evaluation, resource override, pin change, or paid computation was used.

## Composition boundary

N22 supplies finite-field rational targets under its explicit prime and size
hypotheses. N24 supplies primes satisfying those hypotheses once its lower
bound L is instantiated. The actual root grid, raw polynomial evaluation and
normalized source unit are separate N25/N23/N15 composition obligations.
Neither this prime theorem nor target existence establishes the analytic FEI
or circuit-spread premise for the selected non-two-torsion target. The slope
1/4, a complete full-growth theorem and cryptanalytic performance are not
claimed by this checkpoint.
