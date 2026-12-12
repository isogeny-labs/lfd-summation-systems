"""Finite tests for geometric.md with Python 3.10+ and assertions enabled."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product
from math import factorial
from verify_abundance import Field, gaussian, rank, span, subspaces
from verify_conditioned import labels
from verify_sharp import curve


def paired_steps():
    # One direct pair followed by 31 pairs whose two planes meet in
    # a line or coincide. Both sides separately form direct sums.
    hist = Counter()
    for increments in product([2, 3], repeat=3):
        pairs = [((1, 2), (4, 8))]
        for i in range(31):
            a, b, c = (1 << (4+3*i+j) for j in range(3))
            pair = ((a, b), (a, b if increments[i % 3] == 2 else c))
            pairs.append(pair)
        for side in (0, 1):
            assert rank(x for pair in pairs for x in pair[side]) == 2*len(pairs)
        basis = list(pairs[0][0]+pairs[0][1])
        assert all(rank(basis+list(P+Q)) < 8 for P, Q in pairs[1:])
        for step in range(3):
            dim = rank(basis)
            eligible = [(P, Q) for P, Q in pairs if rank(basis+list(P)) == dim+2
                        and rank(basis+list(Q)) == dim+2]
            assert len(eligible) >= len(pairs)-2*dim > 0
            P, Q = eligible[0]
            basis.extend(P+Q)
            gain = rank(basis)-dim
            assert gain == increments[step]
            hist[gain] += 1
    print("synthetic three-step paths", 8, "increments", sorted(hist.items()))


def repeats():
    # All words on two sides and two marks, including repeated elements.
    # Count ways to designate unordered disjoint matched slot pairs.
    tests = designations = 0
    for size in range(7):
        for word in product(range(4), repeat=size):
            counts = [word.count(j) for j in range(4)]
            match = sum(min(counts[i], counts[i+2]) for i in (0, 1))
            for j in range(size):
                rem = counts.copy()
                rem[word[j]] -= 1
                assert sum(min(rem[i], rem[i+2]) for i in (0, 1)) >= match-1
            tests += 1
        for t in range(size//2+1):
            slots = [perm for perm in permutations(range(size), 2*t)
                     if all(perm[i] < perm[i+2] for i in range(0, 2*t-2, 2))]
            assert len(slots)*factorial(t)*factorial(size-2*t) == factorial(size)
            counts = Counter()
            for word in product(range(4), repeat=size):
                scores = sum(all(word[p[i]] < 2 and word[p[i+1]] == word[p[i]]+2
                                 for i in range(0, 2*t, 2)) for p in slots)
                assert bool(scores) == (sum(min(word.count(i), word.count(i+2))
                                           for i in (0, 1)) >= t)
                counts[scores] += 1
            assert sum(i*n for i, n in counts.items()) == len(slots)*2**t*4**(size-2*t)
            designations += 1
    print("words", tests, "designation identities", designations)


def represented(pts, r, H):
    keep, drop = {}, []
    for x, y in sorted(pts):
        if x >= y:
            continue
        X, Y = x >> r, y >> r
        key = tuple(sorted((X, Y, X ^ Y)))
        label = tuple(sorted((H[x], H[y])))
        if 0 in key or key in keep:
            assert X or Y
            drop.append((X, Y))
        else:
            keep[key] = label
    return keep, drop


def census():
    F = Field(0x11b)
    H, T = labels(F, 16), labels(F, 2)
    targets = [3, 5]
    assert F.sq[3] == 5 and T[3] == T[5]
    assert all((c ^ F.inv(F.sq[c])) in F.solve for c in targets)
    data = [curve(F, c) for c in targets]
    for r in (0, 1):
        reps = [represented(pts, r, H) for pts in data]
        A, B = [pair[0] for pair in reps]
        shared = len(A.keys() & B.keys())
        assert shared > 0
        freq = defaultdict(list)
        for side, planes in enumerate((A, B)):
            for (x, y, _), mark in planes.items():
                freq[x].append((y, side, mark))
        expected = Counter()
        for P, Q in product(A, B):
            if A[P] == B[Q]:
                h = rank(P+Q)
                if h <= 4-r:
                    expected[h] += gaussian(8-r-h, 4-r-h)
        counts, good_hist = Counter(), Counter()
        starts = direct = joint = 0
        drops = [pair[1] for pair in reps]
        for rows in subspaces(8-r, 4-r):
            U = set(span(rows))
            starts += 1
            live = [[], []]
            for x in U:
                for y, side, mark in freq[x]:
                    if y in U:
                        live[side].append(((x, y), mark))
            for (P, m), (Q, n) in product(*live):
                if m == n:
                    counts[rank(P+Q)] += 1
            if not live[0] or sorted(m for _, m in live[0]) != sorted(m for _, m in live[1]):
                continue
            joint += 1
            h = rank(z for group in live for plane, _ in group for z in plane)
            direct += h == 2*sum(map(len, live))
            if all(rank(z for plane, _ in live[i] for z in plane) == 2*len(live[i])
                   and not any(x in U and y in U for x, y in drops[i]) for i in (0, 1)):
                good_hist[h] += 1
        assert starts == gaussian(8-r, 4-r) and counts == expected
        assert sum(good_hist.values()) <= joint
        assert good_hist[2] > 0
        print("seed rank", r, "shared planes", shared, "spaces", starts,
              "matched incidences", sorted(counts.items()))
        print("nonempty collisions", joint, "direct", direct, "good by rank",
              sorted(good_hist.items()))


def deficits():
    # Keep the original normalization after dropping an arbitrary submultiset.
    Q = [Fraction(i, 15) for i in range(1, 6)]
    tests = 0
    for sample in product(range(4), repeat=5):
        if not sum(sample):
            continue
        P = [Fraction(i, sum(sample)) for i in sample]
        sub = [Fraction(i//2, sum(sample)) for i in sample]
        tv = sum(abs(p-q) for p, q in zip(P, Q))/2
        for b in range(6):
            assert tv <= sum(Q[b:])+sum(abs(sub[i]-Q[i]) for i in range(b))
            tests += 1
    print("subprobability bounds", tests)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    paired_steps()
    repeats()
    census()
    deficits()
