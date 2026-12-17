"""Check the factor-free schedule against exhaustive prices and least cuts."""

from random import Random

from check_cut import exhaustive, factors
from check_stages import polys
from check_transfer import remainder, require
from stage_cut import optimize, product_poly
from stage_depth import DepthLaw
from stage_scan import optimize_pivot
from stages import divide, residues


def verify(fixed, optional, k, start, prime, enumerate_all=True):
    p = product_poly([fixed, *optional], prime)
    price, g = optimize_pivot(p, k, start, prime)
    require(DepthLaw(p, prime).solve(k, start) == (price, g), "polynomial scan")
    if enumerate_all:
        low, chosen, prices = exhaustive(fixed, optional, k, start, prime)
        tie = list(prices.values()).count(low) > 1
    else:
        low, chosen = optimize(fixed, optional, k, start, prime)
        tie = False
    expect = product_poly([optional[i] for i in chosen], prime)
    require((price, g) == (low, expect), ("least divisor", p, g, expect, price, low))
    return price, tie


def main():
    small = ties = 0
    for prime, limit in [(3, 4), (5, 3)]:
        irr = factors(prime, limit)
        for d in range(1, limit + 1):
            for f in polys(d, prime):
                p = {**f, d: 1}
                for k in (3, 5, 8):
                    fixed = p
                    optional = []
                    for v in irr:
                        if remainder(p, v, prime) or residues(v, k, prime)[k] != {0: 1}:
                            continue
                        off = divide(fixed, v, prime)
                        if remainder(off, v, prime):
                            optional.append(v)
                            fixed = off
                    _, tie = verify(fixed, optional, k, 2, prime)
                    small += 1
                    ties += tie
    print("small cases", small, "ties", ties)
    rng = Random(641)
    prime = 7681

    def root(i):
        return {1: 1, 0: -pow(4055, i, prime) % prime}

    repeated = product_poly([root(0)] * 2, prime)
    strict = [root(i) for i in [1, 2, 3, 4, 5, 6, 7, 16]]
    require(verify(repeated, strict, 9, 4, prime) == (23, False), "strict case")
    mixed = ties = 0
    for _ in range(120):
        ix = rng.sample(range(512), 10)
        fixed = product_poly(
            [root(ix[0])] * rng.randint(2, 4) + [root(ix[1])] * 2, prime
        )
        opt = [root(j) for j in ix[2 : rng.randint(4, 10)]]
        _, tie = verify(fixed, opt, 9, 4, prime)
        mixed += 1
        ties += tie
    print("random mixed cases", mixed, "ties", ties)
    many = [root(i) for i in range(1, 127)]
    print("126 optional factors", verify(repeated, many, 9, 7, prime, False)[0])
    print(
        "depth 256",
        verify(repeated, [root(i) for i in (1, 2, 3)], 256, 3, prime, False)[0],
    )


if __name__ == "__main__":
    main()
