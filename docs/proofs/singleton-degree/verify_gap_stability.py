"""Exact finite checks for exterior dilation and the slack comparison."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, groupby
from operator import itemgetter


def dilate(n):
    # Circle with n unit edges, anchor [0,a]. A closed competitor arc starts at j.
    def dist(y, j, length):
        if (y-j) % n <= length:
            return 0
        return min((j-y) % n, (y-j-length) % n)

    cases = points = 0
    for a in range(1, n):
        outside = set(range(a, n))
        arcs = []
        for start in range(n):
            for length in range(1, n):
                edges = {(start+i) % n for i in range(length)}
                covered = set()
                for y in range(a+1, n):
                    r = dist(y, 0, a)
                    d = dist(y, start, length)
                    if 2*d <= r and d <= 3*length:
                        covered.add(y)
                arcs.append((edges & outside, covered))
        for (first, p), (second, q) in combinations_with_replacement(arcs, 2):
            edges = first | second
            enlarged = set()
            # Components in the exterior arc, enlarged by 3 times either side.
            for _, group in groupby(enumerate(sorted(edges)), lambda pair: pair[1]-pair[0]):
                run = list(map(itemgetter(1), group))
                pad = 3*len(run)
                enlarged.update(range(run[0]-pad, run[-1]+2+pad))
            assert p | q <= enlarged
            assert len(enlarged) <= 8*len(edges)  # endpoints cost one vertex per run
            cases += 1
            points += len(p | q)
    assert points > 0
    print("pairs of arcs", cases, "covered exterior vertices", points)


def slack():
    count = 0
    for i in range(1, 31):
        for j in range(1, 31):
            # Two phase slacks, three possible maximizers per phase.
            phases = []
            for k in (i, j):
                widths = [F(1), F(9, 10), F(k, 25)]
                slopes = [F(1, 5), F(3), F(k, 10)]
                phases.append((widths, slopes, max(widths)+F(k, 10)))
            lower = min(total-max(w) for w, _, total in phases)
            shift = lower/6
            for w, m, total in phases:
                assert total - max(x+shift*y for x, y in zip(w, m)) >= lower/2
                count += 1
    print("shifted phase comparisons", count)


if __name__ == "__main__":
    dilate(13)
    slack()
