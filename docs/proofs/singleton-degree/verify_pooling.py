"""Finite checks of pooling.md with Python 3.10+ and assertions enabled."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, exp, factorial, fsum, prod

from verify_abundance import Field
from verify_conditioned import labels
from verify_ordered import curves
from verify_two import complete
from verify_window import allocations


def capped(pool, L, targets):
    # targets[v] is L*q_v in observation units.
    gains = []
    for v, count in Counter(pool).items():
        goal = targets[v]
        gains.extend(min(j, goal)-min(j-1, goal) for j in range(1, count+1))
    return fsum(sorted(gains, reverse=True)[:L])


def finite():
    tests = choices = feasible = under = ties = 0
    for weights in ((1, 2, 3, 4), (1, 1, 1, 17), (1, 1, 9, 9), (1, 1, 1, 1)):
        scale = sum(weights)
        for B, L in product(range(1, 4), range(1, 5)):
            n = B*L
            goals = [L*x for x in weights]
            heavy = [i for i, x in enumerate(weights) if n*x >= scale]
            requests = [(g+scale-1)//scale if i in heavy else 0
                        for i, g in enumerate(goals)]
            for counts in allocations(n, len(weights)):
                pool = [i for i, m in enumerate(counts) for _ in range(m)]
                # Integer gains with scale units per available observation.
                gains = sorted((min(j*scale, goals[i])-min((j-1)*scale, goals[i])
                                for i, m in enumerate(counts) for j in range(1, m+1)),
                               reverse=True)
                best = sum(gains[:L])
                exact = max(sum(min(goals[i], scale*indices.count(i)) for i in range(4))
                            for indices in combinations(pool, L))
                assert best == exact
                choices += comb(n, L)
                tests += 1
                ties += L < n and gains[L-1] == gains[L] > 0
                loss = L*scale-best
                lower = L*sum(weights[i] for i in range(4) if i not in heavy and not counts[i])
                assert lower <= loss
                if sum(requests) > L:
                    continue
                feasible += 1
                under += any(m < r for m, r in zip(counts, requests))
                selected = [min(m, r) for m, r in zip(counts, requests)]
                for i in range(4):
                    selected[i] += min(L-sum(selected), counts[i]-selected[i])
                assert sum(selected) == L
                actual = sum(max(0, g-scale*j) for g, j in zip(goals, selected))
                upper = n*sum(weights[i] for i in range(4) if i not in heavy)
                upper += sum(max(0, n*weights[i]-scale*counts[i]) for i in heavy)
                assert B*loss <= B*actual <= upper
    assert under and ties and feasible < tests
    print("capacity vectors", tests, "indexed choices", choices, "positive ties", ties)
    print("ceiling budget feasible", feasible, "undersupplied", under)


def geometric():
    F = Field(0x43)
    data = curves(F, 1, 0)
    H, T = labels(F, 16), labels(F, 2)
    _, spaces = complete(F, [1, 32])
    accepted = [U for U in spaces if {(x, y) for x, y in data[41] if x in U and y in U}
                == {(1, 32), (32, 1)}]
    assert len(accepted) == 11
    cells = defaultdict(list)
    for c in data:
        cells[T[c], T[F.sq[c]]].append(c)

    def vector(U, c):
        return tuple(tuple(sorted(tuple(sorted((H[x], H[y]))) for x, y in data[t]
                                  if x < y and x in U and y in U)) for t in (c, F.sq[c]))

    def prob(v):
        # Product of two marked Poisson probabilities with total rate one.
        return exp(-1)*prod(((1+(x != y))/16)**m/factorial(m)
                            for shift in v for (x, y), m in Counter(shift).items())

    trials = choices = improved = moments = 0
    for starts in cells.values():
        L = len(starts)
        lists = [[vector(U, c) for c in starts] for U in accepted]
        counts = [Counter(row) for row in lists]
        targets = {v: L*prob(v) for row in lists for v in row}
        for v in targets:
            masses = [Q(hist[v], L) for hist in counts]
            mean = sum(masses)/len(masses)
            var = sum((x-mean)**2 for x in masses)/len(masses)
            pooled = sum(((x+y)/2-mean)**2 for x, y in product(masses, repeat=2))
            assert pooled/len(masses)**2 == var/2
            moments += 1
        for first, second in product(lists, repeat=2):
            pool = first+second
            value = capped(pool, L, targets)
            direct = max(fsum(min(n, targets[v]) for v, n in Counter(row).items())
                         for row in combinations(pool, L))
            assert abs(value-direct) <= 1e-12
            improved += value > max(capped(row, L, targets) for row in (first, second))+1e-12
            trials += 1
            choices += comb(2*L, L)
    assert improved
    print("accepted", len(accepted), "of", len(spaces), "cells", len(cells),
          "variance identities", moments)
    print("pair and cell tests", trials, "indexed choices", choices, "strict gains", improved)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    finite()
    geometric()
