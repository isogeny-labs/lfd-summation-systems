"""Compare min-cut against exhaustive divisor choices and a strict interior case."""

from itertools import product

from check_stages import divide, monic_gcd, polys
from check_transfer import add, remainder, require
from stage_cut import optimize, product_poly
from stages import ranks, residues


def exhaustive(fixed, optional, k, start, prime):
    prices = {}
    for bits in product((0, 1), repeat=len(optional)):
        g = product_poly([q for q, b in zip(optional, bits) if b], prime)
        other = product_poly(
            [fixed] + [q for q, b in zip(optional, bits) if not b], prime
        )
        price = sum(ranks(g, other, k, start, prime).values())
        prices[frozenset(j for j, b in enumerate(bits) if b)] = price
    low = min(prices.values())
    least = frozenset.intersection(*(s for s, v in prices.items() if v == low))
    require(
        optimize(fixed, optional, k, start, prime) == (low, least),
        "wrong least minimizer",
    )
    return low, least, prices


def factors(prime, limit):
    """Tiny test oracle only. Trial division is not used by the optimizer."""
    irreducible = []
    for d in range(1, limit + 1):
        for f in polys(d, prime):
            q = {**f, d: 1}
            if all(remainder(q, g, prime) for g in irreducible if 2 * max(g) <= d):
                irreducible.append(q)
    return irreducible


def main():
    cases = divisors = 0
    for prime, limit in [(3, 4), (5, 3)]:
        irr = factors(prime, limit)
        for d in range(1, limit + 1):
            for f in polys(d, prime):
                p = {**f, d: 1}
                optional = []
                fixed = p
                for v in irr:
                    if remainder(p, v, prime) or residues(v, 5, prime)[-1] != {0: 1}:
                        continue
                    quotient = divide(fixed, v, prime)
                    if remainder(quotient, v, prime):
                        optional.append(v)
                        fixed = quotient
                low, _, prices = exhaustive(fixed, optional, 5, 2, prime)
                grid = add(residues(fixed, 5, prime)[-1], -1, {0: 1}, prime)
                if max(monic_gcd(fixed, grid, prime)) == 0:
                    require(
                        low
                        == min(
                            prices[frozenset()], prices[frozenset(range(len(optional)))]
                        ),
                        "extremes",
                    )
                cases += 1
                divisors += len(prices)
    print("small pivots", cases, "divisor comparisons", divisors)

    prime = 7681
    z = 4055
    require(pow(z, 256, prime) == prime - 1, "order 512")
    fixed = {2: 1, 1: prime - 2, 0: 1}
    optional = [{1: 1, 0: -pow(z, i, prime) % prime} for i in [1, 2, 3, 4, 5, 6, 7, 16]]
    low, least, prices = exhaustive(fixed, optional, 9, 4, prime)
    require(
        low == 23 and least == set(range(7)) and list(prices.values()).count(low) == 1,
        "interior choice",
    )
    require(prices[frozenset()] == prices[frozenset(range(8))] == 24, "extreme prices")
    print("strict example", len(prices), "choices, minimum", low, "both extremes 24")
    many = [{1: 1, 0: -pow(z, i, prime) % prime} for i in range(1, 127)]
    value, indices = optimize(fixed, many, 9, 7, prime)
    print("126 optional factors", value, "shifts,", len(indices), "omitted")


if __name__ == "__main__":
    main()
