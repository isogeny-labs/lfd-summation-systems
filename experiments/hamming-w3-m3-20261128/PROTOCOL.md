# Weight-three, three-summand Koblitz relation screen

Frozen before the measurement. This follows the unrun weight-three cells of
the [archived Hamming-ideal protocol](https://github.com/aburan28/crypto/blob/main/research/hamming_ideal_pdp_20260930/PROTOCOL.md),
but tests signed group relations and direct pair-table cost first. It does
not run the Hamming-ideal Gröbner oracle or claim a solving-degree result.

## Workload

- Curve: `y^2+xy=x^3+1` over `F_(2^n)`, `n=17,19`.
- Polynomial modulus: the first irreducible in the archived Rust source's
  sequence `(1<<n)|(extra<<1)|1`, `extra=1,2,...`.
- Normal basis: conjugates of the least integer `alpha>=2` with rank `n`.
- Base: all *rational signed points* with normal-coordinate weight of their
  abscissa at most three. Include the unique rational point at `x=0` once.
  Its abscissa inventory is `sum_{j=0}^3 C(n,j)` before rational lifting.
- Targets: use `Random(20261128+n)` separately per field. Six planted targets
  are sums of three signed base points drawn with replacement. Six uniform
  order-`r` subgroup targets are `s*Q`, with `s` drawn uniformly from
  `1..r-1`, where `Q=[#E/r]P` for the lexicographically first base point whose
  projection is nonidentity and has order `r`. Use `(r,#E/r)=(239,548)` at
  `n=17` and `(130873,4)` at `n=19`. Save targets and
  scalar draws; retain duplicate or failed targets.
- Arms: count ordered signed decompositions of arity two and three for each
  same target and base. Build one full signed pair table and charge its
  construction to the cold query. A three-summand query scans every base
  point and looks up the complement in this table. Record failed attempts.

## Checks and decision boundary

Verify the modulus is irreducible, normal basis has full rank, all saved
base points lie on the curve, the stated group orders, and every saved positive
witness adds to its target. Recompute target counts from a freshly built
pair table during replay. Save base count, pair-table entries, setup,
per-target wall and CPU, and all zero-result targets. These are direct
algorithm measurements and exact relation counts. They can show whether
the weight-three base gives useful coverage at small prime degree, but a
candidate for the thread goal must additionally beat this direct baseline
in *complete* cost and show useful independent rank at controlled base size.

## Pre-measurement amendment

The initial freeze incorrectly assumed `#E=4r` with prime `r` at both
degrees. The first run stopped at the primality assertion before building
a pair table or saving any result. Trial division gives
`#E(F_(2^17))=130972=4*137*239`; the largest prime-order subgroup has
order 239 and cofactor 548. The target rule above was corrected before
the census. The initial protocol remains visible in the preceding commit.

The screen is negative for any proposed algebraic oracle whose setup plus
solver time already exceeds the complete direct query time on each matched
target. A favorable relation count alone is not a solver advantage.

After the first completed census, unordered signed-point pair/triple counts
were added as a derived diagnostic. They remove permutation duplicates by
counting repeated-point cases; the target stream and primary ordered counts
were not changed. This addition does not estimate independent row rank.
