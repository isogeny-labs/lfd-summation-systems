"""Finite checks of entropy.md with Python 3.10+ and assertions enabled."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import log, log2

from verify_abundance import Field, gaussian, rank
from verify_two import complete
from verify_ordered import curves


def check_overlaps():
    cases = opposites = tight = 0
    for n in range(2, 13):
        for b in range(1, n):
            for mask in range(1, 1 << n):
                sources = {i for i in range(n) if mask >> i & 1}
                targets = {(i + b) % n for i in sources}
                if sources.isdisjoint(targets):
                    continue
                cases += 1
                opposites += 2 * b == n
                remaining = [(i, (i + b) % n) for i in sorted(sources)]
                vertices = set()
                while remaining:
                    i, j = remaining[0]
                    assert i != j and vertices.isdisjoint((i, j))
                    vertices.update((i, j))
                    old = len(remaining)
                    remaining = [e for e in remaining if vertices.isdisjoint(e)]
                    assert 1 <= old - len(remaining) <= 3
                assert 3 * len(vertices) >= 2 * len(sources)
                tight += 3 * len(vertices) == 2 * len(sources)
    print("overlapping graphs", cases, "opposite edges", opposites, "tight", tight)


def check_grid():
    # Allow arbitrary deletions of individual observations, including all of them.
    trials = ties = rare = heavy = 0
    gamma = 1 / log(2)
    tol = 1e-12
    for size in range(1, 17):
        ell = log2(size)
        for j in range(1, 65):
            q = j / 64
            J = -log2(q)
            clip = min(J, ell)
            for live in range(size + 1):
                P = live / size
                I = -log2(P) if P else 0
                for kept in range(live + 1):
                    p = kept / size
                    i = -log2(p) if p else 0
                    if size * q < 1:
                        rare += 1
                        bound = gamma * p * (kept - 1)
                    else:
                        heavy += 1
                        ties += size * q == 1
                        bound = gamma * (abs(p-q) + (p-q)**2 / q)
                    assert p * abs(i-clip) <= bound + tol
                    restored = p * abs(i-clip) + (P-p) * (ell+gamma)
                    assert P * abs(I-clip) <= restored + tol
                    assert abs(P * (J-I) - P * max(J-ell, 0)) <= restored + tol
                    trials += 1
    assert ties and rare and heavy
    print("atom tests", trials, "rare", rare, "heavy", heavy, "ties", ties)


def check_samples():
    # Exact moments for all ordered samples from a finite reference law.
    Q = [Fraction(i, 10) for i in range(1, 5)]
    count = 0
    for size in range(1, 7):
        collisions, errors = [Fraction(0)] * 4, [Fraction(0)] * 4
        for sample in product(range(4), repeat=size):
            prob = Fraction(1)
            for i in sample:
                prob *= Q[i]
            for v, q in enumerate(Q):
                num = sample.count(v)
                p = Fraction(num, size)
                collisions[v] += prob * p * (num - 1)
                errors[v] += prob * size * (p-q)**2
            count += 1
        assert collisions == [(size-1) * q**2 for q in Q]
        assert errors == [q * (1-q) for q in Q]
    print("ordered independent samples", count)


def check_moments():
    F = Field(0x43)
    data = curves(F, 1, 0)
    seed_hits = repeats = 0
    for seed in ([], [1], [1, 2]):
        r = len(seed)
        R = 1 << r
        idx, spaces = complete(F, seed)
        total = 0
        for c, points in data.items():
            reps = [(x, y) for x, y in points if x < y]
            # All ordered pairs of orbit representatives, including repetitions.
            ranks = Counter(rank(idx[z] for z in u+v)
                            for u, v in product(reps, repeat=2))
            seed_hits += ranks[0]
            expected = sum(num * gaussian(6-r-h, 3-r-h)
                           for h, num in ranks.items() if h <= 3-r)
            actual = sum(sum(x in U and y in U for x, y in reps)**2 for U in spaces)
            assert actual == expected
            assert Fraction(actual, len(spaces)) <= (16*R**2 + 48*R//8 + 2)**2
            assert all(int(x ^ y not in F.solve) == int(c not in F.solve) for x, y in reps)
            # Check the square bound on a full orbit list, allowing repeated targets.
            orbit = [c]
            for _ in range(5):
                orbit.append(F.sq[orbit[-1]])
            if len(set(orbit)) < 6:
                repeats += 1
                for U in spaces:
                    values = [sum(x < y and x in U and y in U for x, y in data[t])
                              for t in orbit]
                    assert sum(values)**2 <= 6 * sum(y*y for y in values)
            total += actual
        print("seed rank", r, "spaces", len(spaces), "sum of squares", total)
    assert seed_hits and repeats
    print("rank zero pairs", seed_hits, "short orbit cases", repeats)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check_overlaps()
    check_grid()
    check_samples()
    check_moments()
