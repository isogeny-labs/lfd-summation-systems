# Batched five-summand group join

## Algorithmic result and cost boundary

For a factor base of `B` independent columns up to sign, let `R_j=a_j P+b_j Q`
be several random queries for the **same** target logarithm. Precompute all
signed two-sums `A` of factor-base points. Hash every `R_j-A`, with its query
and pair labels. Enumerate the signed three-sums once and join by point
equality. Every hit is a checked five-summand relation on the target curve.

With `M` queries, this direct batch join uses `O(B^2+M B^2+B^3)` group
operations and `O(M B^2)` table entries, ignoring logarithmic hashing
overhead. The separate-query two-plus-three scan needs `O(M B^3)` candidate
lookups even when the pair and triple lists are reused. This batching is a
group-only implementation choice; it adds no Curve25519-specific symmetry.

Under **optimistic** uniform five-sum coverage and independent relation rows,
one needs `M=Theta(max(B,p/B^4))` queries. At the factor-base scale
`B=p^(1/5)`, the batched join costs `p^(3/5+o(1))` group operations and
memory. Across smaller bases, the complement table costs at least
`p/B^2`; across larger bases, `M B^2` costs at least `B^3`.
The minimum exponent for this direct batch join is therefore `3/5` at
`B=p^(1/5)`. Failed queries, rank loss, scalar generation, and final
linear algebra can only increase the complete cost. The batched method
improves the previous separate-query `p^(4/5)` accounting but remains
above the requested `p^(2/5)` gate and above the generic rho exponent.
It is consistent with [Shoup's generic-group lower bound](https://www.shoup.net/papers/dlbounds1.pdf).

## Exact correctness control

The frozen [protocol](PROTOCOL.md) uses a prime-order curve over `F_127`
and one fixed target point `Q=[37]P`. The [checker](check.py) independently
counted 131 curve points, verified `[131]P=O`, generated four query points
from the same `P,Q`, and joined four signed factor-base columns. It checked
every emitted point identity, deduplicated coefficient rows, and solved
the modular relation matrix without feeding either the planted target
scalar or the factor-base scalar indices to the solver.

| Observable | Count |
|:--|--:|
| Signed pair entries | 64 |
| Target-minus-pair table entries | 256 |
| Signed triple entries and batched lookups | 512 |
| Separate-query triple lookups | 2,048 |
| Raw join hits | 980 |
| Distinct coefficient rows | 12 |
| Matrix rank | 5 of 5 |
| Recovered and checked target scalar | 37 |

The join itself used 64 pair additions, 256 complement additions and
512 triple additions. Setup used 110 additions; independent verification
of the 12 distinct rows used 60 more. These are exact operation counts
for this fixture, not a scaling measurement. The full
[raw record](batched-five-sum.json) retains all 12 rows, query
coefficients, hashes, and phase counts.

## Remaining gap

This result narrows the **group-only** five-summand baseline to exponent
`3/5` under its favorable coverage assumptions. Reaching `2/5` needs a
non-generic way to avoid enumerating the `B^3` triple list or building
the `M B^2` complement table. A low-cost coordinate constraint or
auxiliary-curve solver would have to provide that saving while retaining
independent useful relations and charging setup and failed attempts.
Simple hashing of elliptic-curve x-coordinate bits does not supply an
additive quotient of the prime-order target group; any proposed filter
must prove that its retained pairs can still complete to the target sum.

Replay: `PYTHONDONTWRITEBYTECODE=1 python3 experiments/batched-five-sum-20261128/check.py`.

SHA-256: `PROTOCOL.md` `6e53a096b91af66239bc6a083ec00f8b8a07e920d2fae5ceafc7d18da51da910`;
`check.py` `026d6bfe63e75ffaca314a95313595a850208521843e2a65f1de6900e46b2b62`;
`batched-five-sum.json` `30770bbebe20aaafcee00536e2fc34eadffae22318f2a35d052e8830f89d19a0`.
