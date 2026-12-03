# N24 prime progression: independent review

**Verdict: pass for the exact arbitrary-lower-bound prime-supply
statement.** The instantiated residue is a unit for every natural depth,
both required congruences have the correct orientation, and the natural
subtraction in p−1 is justified by primality.

Reviewer: `/root/interchange_review`. Source author: `/root`. Sole Lean
compiler owner: `/root/interchange_proof`. Parent PR: #365. The reviewer
read the full source and the pinned Mathlib endpoint and congruence
signatures, then verified the final source-bound qualification. No Lean
process or numerical prime search was run by the reviewer.

## Exact source and qualification

- Source: `formal/N24PrimeProgression.lean`.
- Source SHA256:
  `c8ed8d5bc4d826d36326232a66ec652b7176b105aaac22238712cb1b7ce70a9e`.
- Git blob: `2b527a8abc1a04c13b27ca3656f2fb767ef2cbaa`.
- Focused command, from `formal/`:
  `lake env lean -o .lake/build/lib/lean/N24PrimeProgression.olean N24PrimeProgression.lean`.
- Receipt: exit 0 in 5.488 seconds, Lean 4.19.0 and Mathlib
  `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
- Compile log SHA256:
  `e59d46e1a05fed97d64bcca1832ccd1a1628e9444563eb2ae61d47c4822dab44`.

The source hash, Git blob, final log hash, and manifest hash match the
receipt. This source imports Mathlib directly and has no direct project
dependency. All three source audit names occur exactly once in the log
and match the summary. The first lemma uses only `propext`; the other
two use only `propext`, `Classical.choice`, and `Quot.sound`. The final
log has no error or warning. The source has no placeholder, new axiom,
native evaluation, or resource-limit override.

## Residue and unit obligation

Write N=2^k, q=3N, and A=1+N². The first theorem proves
`A % 3 = 2` from `N²=4^k` and `4 ≡ 1 (mod 3)`. This includes k=0.

The second theorem proves A coprime to 3 using the gcd recurrence and
the residue 2. It proves A coprime to N because A is one plus a multiple
of N, combines these by `Nat.Coprime.mul_right`, and applies
`ZMod.isUnit_iff_coprime`. No CRT representative range or parity case is
needed. A may exceed q; its natural cast into `ZMod q` is the intended
object. Positivity of q is valid for every k.

The gcd route differs from the archived hand proof that A is its own
inverse modulo q, but discharges exactly the same unit premise for the
same residue and does not weaken the endpoint.

## Exact Dirichlet instance and divisibility orientation

At the pinned revision, `Nat.forall_exists_prime_gt_and_eq_mod` assumes
a unit a in `ZMod q` with q nonzero, takes any natural bound L, and
returns a prime p>L whose cast equals a. N24 supplies these exact
arguments and obtains

    p ≡ A (mod 3N).

Restricting to the divisor N and reducing A gives `p ≡ 1 (mod N)`.
Restricting to 3 gives `p % 3 = 2`.

The pinned `Nat.modEq_iff_dvd'` has the orientation

    a ≤ b  ->  (a ≡ b (mod n) iff n divides b-a).

Accordingly the final proof uses the symmetry `1 ≡ p (mod N)` and
`hp.one_lt.le : 1 ≤ p`. It therefore proves N divides the actual natural
number p−1, without reversing the subtraction or exploiting truncated
subtraction.

## Quantifiers and boundary checks

The endpoint is exactly

    forall k L : Nat,
      exists p > L, p.Prime and 2^k divides p-1 and p % 3 = 2.

The prime may depend on both k and L. A later application may choose L
as a function of the summand count, depth, degree threshold, and other
already determined bounds. The theorem does not supply a single prime
for unboundedly many depths, an upper bound on the selected prime, an
effective search complexity, or a uniform target point.

At k=0, N=1, q=3, and A=2. Divisibility by one is automatic; at small L,
p=2 is permitted. A curve application needing p>3 must pass a bound at
least 3. At positive k, N≥2 and p=2 is incompatible with N dividing
p−1. The theorem intentionally does not insert an unstated lower bound
on L.

As hand checks of the exact residue, k=2 gives A=17 modulo 12, the class
5; k=3 gives A=65 modulo 24, the class 17. Each class is 1 modulo N and
2 modulo 3. No execution claim is attached to these arithmetic checks.

## Scope and composition

N24 supplies prime existence independently of N22's finite-field target
construction. To combine them, choose a natural lower bound at least
the N22 strict size threshold and any field-size guard required by the
later FEI theorem. The N22 target then depends on the selected prime and
the specified prefix family.

This file proves no root-grid cardinality, raw multivariate binding,
normalization identity, source-unit theorem, curve model, circuit spread,
or last-fall-degree growth. Those remain separate source obligations.
The verified declaration is a direct specialization of the existing
Dirichlet theorem, not a new proof of that theorem.
