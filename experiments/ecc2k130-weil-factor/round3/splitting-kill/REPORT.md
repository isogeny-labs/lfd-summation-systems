# Attacking the existence question with A's specific arithmetic: a failed kill

PR #740, 2026-12-30. `split_field.py` (exact, no CAS, exit 0).

**Task.** Attack the one open question -- does an `A_n/S_n`-monodromy cover
`C -> E_0` of degree `n` with Prym `~ A` exist -- using the *specific* arithmetic
of `A`, aiming to CLOSE it.

**Outcome: the attack FAILS. The window is NOT closed. Recorded honestly,
because an intermediate version of the argument looked like a proof and was
wrong.** Sabotage is assumed here; this is the correction.

## The correct, reusable arithmetic (verified)

- `A x F_{2^k}` is **simple** (Frobenius `pi = alpha*zeta` generates the full
  degree-260 CM field `K`) for every `k` with `131 nmid k`; it becomes isogenous
  to a power of an elliptic curve **only over `F_{2^131}`**. Proof: the
  stabiliser of `pi^k = alpha^k zeta^k` in `Gal(K/Q) = (Z/131)* x {+-1}` is
  trivial for `131 nmid k`, because the `eps=-1` branch needs `(beta/alpha)^k in
  mu_131` and `beta/alpha` (a root of `2y^2+3y+2`) is not an algebraic integer,
  hence not a root of unity (Kronecker). Verified.
- **Dimension filter:** the std-isotypic Prym of an `n`-point `A_n/S_n` cover has
  dim divisible by `n-1`; `dim A = 130`, so only `n` with `(n-1) | 130` qualify.
  Among admissible odd `n | 131*263*p2`, only `n = 131` does. (Other degrees are
  excluded from an `A_n/S_n`-with-Prym-`A` realisation by dimension alone --
  a small genuine gain.)

## The attempted kill and its refutation

*Attempt.* For `n = 131`, the Galois closure's constant field is `F_{2^e}`,
`e <= 2`. Hope: over `F_{2^e}`, the std-isotypic structure forces `A x F_{2^e}`
to be a power of an elliptic curve, contradicting `A x F_{2^e}` simple.

*Why it fails.* The multiplicity of `std` in `Jac(C) = Jac(D)^H` is
`<std, triv (+) std> = 1`, so the Prym **is** the primitive multiplicity space:
`A = B_std`, `dim B_std = 130` -- *not* an elliptic curve. Over `F_{2^e}` one has
`A x F_{2^e} = A` (no splitting). The elliptic curve `E'` with `A ~ E'^130`
appears over `F_{2^131}` from `A`'s own CM (the `zeta_131` collapse of `pi`),
which is **unrelated** to the cover's constant field `e <= 2`. No contradiction.

The companion intuition -- "`A`'s order-131 structure needs a large monodromy
twist" -- fails the same way: `zeta_131 in End(A) (x) Q` is `alpha^{-1} pi`,
i.e. it comes from Frobenius and is automatic for any simple ordinary `A`
(Tate); it is arithmetic, not a geometric automorphism, so it constrains the
monodromy not at all.

## Net

The `A_n/S_n`-cover-with-Prym-`A` question (at `n = 131`) remains **open**. The
attack contributes two correct facts (the splitting field `F_{2^131}`; the
dimension filter leaving only `n = 131`) but no closure. Combined with the
construction-side negative (`bds-attempt/`) and the meta-result that no
Schottky/CM-rarity obstruction exists in char 2 (`schottky/`), the window stays
a genuine stand-off: one open existence question, resisting both construction and
every closure attempt tried, including this one.

## Caveat / integrity note

An earlier draft of this file asserted a THEOREM closing the window. It was
wrong (the `dim B_std = 1` step). It is retracted here in full; nothing in the
repository should cite a "splitting-field closure." The arithmetic lemmas above
stand; the closure does not.
