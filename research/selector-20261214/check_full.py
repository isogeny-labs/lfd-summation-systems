"""Verify stabilization of every minimizing divisor, including terminal ties."""

from check_cut import factors
from check_exact_depth import extrema
from check_stages import polys
from check_transfer import require
from stage_cut import product_poly
from stage_depth import DepthLaw
from stage_worst import full_class_onsets, worst_onset


def main():
    profiles = later = sets = 0
    for q, limit in [(3, 4), (5, 3), (7, 3), (17, 2)]:
        irr = factors(q, limit)
        for d in range(1, limit + 1):
            w = (d - 1).bit_length()
            for s in [w, w + 1, w + 4]:
                maxima = [0, 0]
                for f in polys(d, q):
                    p = {**f, d: 1}
                    law = DepthLaw(p, q)
                    first = law.onset(s)
                    full = law.full_onset(s)
                    end = max(law.bound + 2, law.cutoff(s) + 1)
                    actual = first
                    last = extrema(q, p, end, s, irr)
                    for k in range(first, end):
                        opts = extrema(q, p, k, s, irr)
                        if opts != last:
                            actual = k + 1
                        sets += 1
                    require(actual == full, (q, p, s, actual, full))
                    index = int(law.grid_depth is None)
                    maxima[index] = max(maxima[index], actual)
                    profiles += 1
                    later += full > first
                require(tuple(maxima) == full_class_onsets(q, d, s), (q, d, s, maxima))
                require(max(maxima) == worst_onset(q, d, s), "uniform")
    print("profiles", profiles, "later", later, "minimizer sets compared", sets)
    for q, z, v in [(17, 3, 4), (257, 3, 8), (65537, 3, 16)]:
        p = {2: 1, 1: q - z}
        law = DepthLaw(p, q)
        require(law.onset(1) == 2 and law.full_onset(1) == v, "late tie")
        require(law.tail_extremes(v - 1, 1) == ({0: 1}, {0: 1}), "early")
        require(law.tail_extremes(v, 1) == ({0: 1}, {1: 1, 0: q - z}), "late")
    # A quadratic irreducible versus two linear factors at the first depth.
    for binary, expected in [({2: 1, 0: 1}, 3), ({2: 1, 0: 2}, 4)]:
        p = product_poly([{1: 1}, binary], 3)
        law = DepthLaw(p, 3)
        require(law.full_onset(2) == expected, "terminal divisors")
    print("three delayed ties and two terminal cases")


if __name__ == "__main__":
    main()
