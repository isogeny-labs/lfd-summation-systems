# Exact four-summand complete-output gate

## Relation count and independent replay

Let `D` be the frozen set of `B` signed factor-base points in the binary curve
group `G`, and let `H` be the frozen prime-order subgroup of order `q`.
For a target `R` in `H`, `c4(R)` counts unordered four-point multisets from
`D` whose group sum is `R`, including repeated points. Every multiset has
one sum, so the exact mean for a uniform subgroup target is

    E_(R uniform in H) c4(R) = M4_H/q,

where `M4_H` is the number of those multisets whose sum lies in `H`. This
does not assume that relation counts are uniform across targets.

The [replay script](exact_four_summand_yield.py) regenerates each factor base
and checks its frozen hash. Since `|G|=q*h` and `gcd(q,h)=1`, the map
`P -> [q]P` identifies the coset of `P` in `G/H`. The script counts
four-point multisets whose cosets sum to zero in two ways:

1. Burnside's lemma on the `S4` action on ordered quadruples, using cycle
   classes of sizes `1, 6, 3, 8, 6`.
2. The coefficient of degree four and identity coset in the group-ring
   product `product_(c in G/H) (1-z[c])^(-B_c)`, where `B_c` is the number
   of factor-base points in coset `c`.

Both integer counts agree in all three cells. Direct enumeration of all
unordered quadruples from the first 12 projected points separately agrees
with both formulas. The [frozen result](exact_four_summand_yield.json)
records the manifest, source and imported helper hashes, the two counts,
and the control count. Run this from the repository root to verify it:

```sh
python3 experiments/subspace-remainder-cost-20261125/exact_four_summand_yield.py --check
```

| Field, base dimension | Signed points B | Exact M4_H | Mean complete relations per uniform subgroup target |
| --- | ---: | ---: | ---: |
| `2^23`, 11 | 2,087 | 33,031,014,684 | 94,485.280 |
| `2^29`, 13 | 8,193 | 2,935,618,888,983 | 349,945.408 |
| `2^29`, 14 | 16,337 | 46,393,573,031,495 | 5,530,424.233 |

## Cost interpretation and next falsifier

A solver required to emit **every** signed four-point relation for an
independent uniform subgroup target has exactly the table's expected output
count. It must perform at least one record-emission step per relation, before
rank reduction, verification and target-log recovery. This is an output-work
gate for complete enumerators on these factor bases. It is not a timing
measurement, a solver-degree statement, or a lower bound for a solver that
stops after enough independent rows. Planted or deliberately selected targets
need their own distribution and accounting.

The unresolved candidate is a rank-capped four-summand generator: produce
only enough canonical, group-verified rows to meet a declared rank target,
without first constructing or traversing the full relation set. Its cost
test must charge factor-base and index construction, every failed query,
row extraction, rank computation, and final target resolution on the same
target and base as native LRF, direct pair methods and a generic square-root
solver. A smaller algebraic input degree or a larger raw relation count alone
does not pass that test. Reject the candidate on a frozen cell if its cold
cost through the declared rank and verified target is no lower than the
matched generic solve, including censored attempts.
