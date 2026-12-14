"""Check the exact onset against uncapped costs and every minimizing divisor."""

from check_cut import factors
from check_depth import samples
from check_stages import polys
from check_transfer import remainder, require
from stage_cut import product_poly
from stage_depth import DepthLaw
from stage_scan import optimize_pivot
from stages import divide, ranks, residues


def extrema(prime, p, k, s, irr):
    eligible = []
    for f in irr:
        if remainder(p, f, prime) or residues(f, k, prime)[k] != {0: 1}:
            continue
        if remainder(divide(p, f, prime), f, prime):
            eligible.append(f)
    choices = [{0: 1}]
    for f in eligible:
        choices += [product_poly([g, f], prime) for g in choices]
    price = [sum(ranks(g, divide(p, g, prime), k, s, prime).values()) for g in choices]
    return [g for g, c in zip(choices, price) if c == min(price)]


def main():
    profiles = previous = 0
    for prime, p in samples():
        law = DepthLaw(p, prime)
        for s in (law.min_start, law.bound + 1):
            K = law.onset(s)
            stop = law.cutoff(s) + 2
            price, g = optimize_pivot(p, stop, s, prime)
            expected = s + 1
            for k in range(s + 1, stop):
                value, least = optimize_pivot(p, k, s, prime)
                if value != price - (stop - k) * law.slope:
                    expected = k + 1
                if k >= K:
                    require(g == least, "divisor changed")
            require(K == expected, (prime, p, s, K, expected))
            previous += K < law.cutoff(s)
            profiles += 1
    print("exact onsets", profiles, "earlier than sufficient cutoff", previous)
    checks = ties = 0
    for prime, limit in [(3, 4), (5, 3)]:
        irr = factors(prime, limit)
        for d in range(1, limit + 1):
            for f in polys(d, prime):
                p = {**f, d: 1}
                law = DepthLaw(p, prime)
                for s in (law.min_start, law.bound + 1):
                    for k in range(law.onset(s), law.bound + 5):
                        low, high = law.tail_extremes(k, s)
                        actual = extrema(prime, p, k, s, irr)
                        require(low in actual and high in actual, "missing minimizer")
                        require(
                            all(
                                not remainder(g, low, prime)
                                and not remainder(high, g, prime)
                                for g in actual
                            ),
                            "bad extremes",
                        )
                        if k > s + 1:
                            require(
                                all(g in (low, high) for g in actual),
                                "unexpected third minimizer",
                            )
                        else:
                            require(
                                len(actual)
                                == 1
                                << sum(
                                    not remainder(high, v, prime)
                                    and bool(remainder(low, v, prime))
                                    for v in irr
                                ),
                                "missing tie",
                            )
                        checks += 1
                        ties += len(actual) > 1
    print("exhaustive minimizer sets", checks, "ties", ties)


if __name__ == "__main__":
    main()
