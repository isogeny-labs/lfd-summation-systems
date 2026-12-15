"""Compare the bounded evaluator with the original scan at and around its limits."""

from math import comb
from random import Random

from check_stages import polys
from check_transfer import require
from stage_depth import DepthLaw
from stage_scan import optimize_pivot


def samples():
    for prime, limit in [(3, 4), (5, 3)]:
        for d in range(1, limit + 1):
            for f in polys(d, prime):
                yield prime, {**f, d: 1}
    rng = Random(641)
    for prime in [7, 17, 193, 257, 7681]:
        for d in [1, 2, 5, 8, 9]:
            yield prime, {d: 1}
            yield (
                prime,
                {
                    j: v
                    for j in range(d + 1)
                    if (v := comb(d, j) * (-1) ** (d - j) % prime)
                },
            )
            yield prime, {d: 1, 0: prime - 1}
            for _ in range(2):
                f = {j: rng.randrange(prime) for j in range(d)}
                yield prime, {**{j: v for j, v in f.items() if v}, d: 1}


def main():
    checks = pivots = 0
    for prime, p in samples():
        law = DepthLaw(p, prime)
        pivots += 1
        for s in [law.min_start, law.bound + 1]:
            K = law.cutoff(s)
            value, divisor = law.solve(K, s)
            for k in sorted({s + 1, law.bound, law.bound + 1, K - 1, K, K + 1, K + 7}):
                if k <= s:
                    continue
                result = law.solve(k, s)
                require(
                    result == optimize_pivot(p, k, s, prime), (prime, p, s, k, result)
                )
                if k >= K:
                    require(result == (value + (k - K) * law.slope, divisor), "tail")
                checks += 1
    print("pivots", pivots, "full scan comparisons", checks)
    # With one nilpotent block the rank is 1 after the start.
    # With a repeated nonzero root of multiplicity 3 it stays 3.
    huge = 10**100
    for s in [2, huge - 5]:
        require(DepthLaw({3: 1}, 5).solve(huge, s) == (huge - s, {0: 1}), "zero root")
        require(
            DepthLaw({3: 1, 2: 2, 1: 3, 0: 4}, 5).solve(huge, s)
            == (3 * (huge - s) - 3, {0: 1}),
            "triple root",
        )
        p = {1: 1, 0: 4}
        require(DepthLaw(p, 5).solve(huge, s) == (huge - s - 1, p), "grid singleton")
    print("six closed-form checks at depth 10^100")


if __name__ == "__main__":
    main()
