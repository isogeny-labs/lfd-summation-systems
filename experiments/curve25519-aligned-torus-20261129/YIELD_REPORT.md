# Matched five-sum yield of the aligned trace

The [frozen comparison](YIELD_PROTOCOL.md) uses the same 16
`aP+bQ` queries and exactly six projected signed columns in each
arm on the `p=11549` Montgomery reduction. The two structured bases
come from the same selected torus coset, with either the original
trace or the two-torsion aligned affine trace. Each of the 16 random
controls uses the first six columns from a frozen eight-column base.
The [checker](yield.py) enumerates every unordered five-sum, keeps
zero-hit queries, constructs coefficient rows, and computes exact
rank modulo 2851.

| Base | Five-sum support / 2851 | Represented queries / 16 | Distinct relation rows | Rank / 7 |
|:--|--:|--:|--:|--:|
| Aligned trace | 1731 | 9 | 16 | 7 |
| Original trace, first six columns | 2075 | 12 | 15 | 7 |
| Random controls, min / median / max | 1180 / 1815.5 / 2134 | 4 / 9.5 / 14 | 7 / 13.5 / 21 | 6 / 7 / 7 |

The aligned construction has lower support and fewer represented
queries than the original trace in this selected fixture, despite
both achieving full coefficient rank. It is also below the random
control medians for support and query incidence. These results do
not establish a general disadvantage: there is one selected coset,
one small curve, and 16 frozen controls. They do show that the
genus-two cover and the larger lift count in the 1,024-exponent
Curve25519 sample cannot be promoted into a relation-yield benefit.
The [raw record](aligned-yield.json) preserves every arm and row.

This is an exact offline support calculation, not a decomposition
solver, solving-degree result, or `O(p^(2/5))` IC cost bound.

Replay: `PYTHONDONTWRITEBYTECODE=1 python3 experiments/curve25519-aligned-torus-20261129/yield.py`.

SHA-256: `YIELD_PROTOCOL.md` `8f3f57fb833370bb63f9273daa9c1f0f4b1c5bc28f63708e45e98c2fe2d04902`;
`yield.py` `91f5fcb0798e452479c35006369d832bda0a949539fe63ee6efe1a8255f1f74a`;
`aligned-yield.json` `2bb597fdbdf0d83e09338da2aabb622e79c76d9a4260651cdd435e578020db60`.
