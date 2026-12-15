"""Compare the delay spectrum and joint multiplicities to actual pivots."""

from collections import Counter
from itertools import combinations

from check_stages import polys
from check_transfer import require
from stage_depth import DepthLaw
from stage_gap import delayed_pairs, max_gap


def orbit_check():
    # Over F257 every odd component is trivial on rational points.
    # At T=9 all dyadic orbits are conjugate pairs {x,x+256} of
    # odd exponents modulo 512. The rest of the pivot is a zero power.
    # Score actual ranks for every set of one to three such orbits.
    counts = Counter()
    for size in (1, 2, 3):
        for roots in combinations(range(1, 256, 2), size):
            k = 4
            for i in range(4, 8):
                rank = 1 + len({(x << i) % 512 for x in roots})
                if rank > 2:
                    k = max(k, i + (rank - 1).bit_length())
            if k <= 7:
                counts[k, 9] += 1
    actual = {key: c for key, c in delayed_pairs(257, 8, 3).items() if key[1] == 9}
    require(counts == actual, counts)
    print("F257 at T=9", actual)
    require(
        delayed_pairs(65537, 2, 1) == {(2, v): 1 << (v - 1) for v in range(4, 17)},
        "linear roots",
    )


def main():
    cases = profiles = 0
    for q, limit in [
        (3, 6),
        (5, 4),
        (7, 4),
        (13, 3),
        (17, 4),
        (41, 2),
        (97, 2),
        (257, 2),
    ]:
        for d in range(1, limit + 1):
            w = (d - 1).bit_length()
            actual = [Counter() for _ in range(3)]
            for f in polys(d, q):
                law = DepthLaw({**f, d: 1}, q)
                for i, counts in enumerate(actual):
                    counts[law.onset(w + i), law.full_onset(w + i)] += 1
                    profiles += 1
            for i, counts in enumerate(actual):
                s = w + i
                gaps = {t - k for k, t in counts}
                require(gaps == set(range(max_gap(q, d, s) + 1)), (q, d, s, gaps))
                pairs = {(k, t): c for (k, t), c in counts.items() if t - k >= 2}
                require(pairs == delayed_pairs(q, d, s), (q, d, s, pairs))
                cases += 1
    print("profiles", profiles, "spectra and histograms", cases)
    print("Q=17,d=4,s=2", delayed_pairs(17, 4, 2))
    orbit_check()


if __name__ == "__main__":
    main()
