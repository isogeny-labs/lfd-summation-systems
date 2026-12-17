"""Independent census of the two finite rankings through odd parts 16383."""

from collections import Counter
from fractions import Fraction
from math import gcd

from check_eleventh_alias import key, masses, require


M = 1 << 16
LIMIT = 16383
ODDS = range(1, LIMIT+1, 2)
CENTERS = (13, 31, 33, 85, 127, 129, 255, 257, 511, 513, 1023, 1025)
NEW = (10923, 16383, 16385, 32765)
PREDICTIONS = {"entry": (32753, 17, 32751), "column": (8189, 21, 32747)}


def census():
    # Enumerate p<q. The map (p,q) -> (q,p) supplies the upper triangle
    # by inversion in the odd units. Only (1,1) is on the diagonal.
    triangle = [0]*M
    for q in ODDS:
        inv = pow(q, -1, M)
        for p in range(1, q, 2):
            if gcd(p, q) == 1:
                triangle[p*inv % M] += 1
    counts = [0]*M
    for r in range(1, M, 2):
        counts[r] = triangle[r] + triangle[pow(r, -1, M)]
    counts[1] += 1
    require(sum(counts) == 2*sum(triangle)+1 == 54396641)

    # For representative 32767 choose the sign of p so p/q = 32767
    # modulo M. Then p+q vanishes modulo M/2, forcing p=-q. This
    # contradicts the original congruence modulo M.
    groups = {r: (counts[r], counts[-r]) for r in range(1, M//2, 2)
              if counts[r] or counts[-r]}
    require(2*LIMIT < M//2 and len(groups) == 16383)
    require(set(range(1, M//2, 2))-groups.keys() == {M//2-1})
    sizes = {r: a+b for r, (a, b) in groups.items()}
    require(max(sizes.values()) == 5461)
    require({r for r, n in sizes.items() if n == 5461} == {10923, 32765})
    same = sum(n*(n-1)//2 for n in counts)
    opposite = sum(a*b for a, b in groups.values())
    require((same, opposite) == (45156690288, 45151501376))
    require(same+opposite == sum(n*(n-1)//2 for n in sizes.values()))
    print(sum(counts), "pairs,", len(groups), "classes,", same, "same and",
          opposite, "opposite ties")
    # Add just the boundary of the next odd box. These ordered pairs
    # can be checked without running the full triangular census again.
    n = LIMIT+2
    for u in ODDS:
        if gcd(u, n) == 1:
            counts[u*pow(n, -1, M) % M] += 1
            counts[n*pow(u, -1, M) % M] += 1
    require(sum(counts) == 54409185)
    require((counts[32767], counts[-32767]) == (2, 0))
    require(n*pow(LIMIT, -1, M) % M == LIMIT*pow(n, -1, M) % M == 32767)
    require(sum(k*(k-1)//2 for k in counts) == 45177488013)
    require(sum(counts[r]*counts[-r] for r in range(1, M//2, 2)) == 45172330688)
    sizes = {r: counts[r]+counts[-r] for r in range(1, M//2, 2)}
    require(min(sizes.values()) > 0 and max(sizes.values()) == 5462)
    require({r for r, k in sizes.items() if k == 5462} == {10923, 32765})
    print(sum(counts), "pairs, all", len(sizes), "classes at", n)
    return groups


def rankings(groups):
    for model, ranks, added in (
        ("entry", (56, 48, 53, 38, 60, 59, 26, 29, 158, 151, 39, 43), (63, 4, 5, 3)),
        ("column", (55, 52, 58, 46, 76, 77, 44, 42, 370, 367, 50, 48), (60, 5, 4, 3)),
    ):
        lo, _ = masses(12, model)
        hi, _ = masses(16, model)
        # The omitted normalization is constant across all r in a model.
        score = {r: Fraction(v, lo[key(r, 1, 4096)]) for r, v in hi.items()}
        require(len(score) == len(set(score.values())) == M//4)
        order = sorted(groups, key=score.get, reverse=True)
        rank = {r: j for j, r in enumerate(order, 1)}
        require(tuple(rank[r] for r in CENTERS) == ranks)
        require(tuple(rank[r] for r in NEW) == added)
        predicted = PREDICTIONS[model]
        require(tuple(order[18:21]) == predicted)
        full = sorted(score, key=score.get, reverse=True)
        require(full == order[:1]+[32767]+order[1:])
        first = 16381 if model == "entry" else 24579
        require(tuple(full[18:22]) == (first,)+predicted)
        require(abs(first - (16384 if model == "entry" else 24576)) == 3)
        # Deleting the four additional classes recovers the old positions.
        earlier = [r for r in order if r not in NEW]
        require(tuple(earlier[15:18]) == predicted)
        print(model, "ranks 19 to 21", [(r, groups[r]) for r in predicted])
        print(model, "center ranks", dict(zip(CENTERS, ranks)))
        print(model, "added classes", dict(zip(NEW, added)))


def delays(groups):
    # r, signed counts, oriented center, exact count, finite delays
    candidates = (
        (129, (1700, 1667), 129, 1,
         {16: 1672, 17: 806, 18: 422, 19: 212, 20: 127, 21: 127}),
        (1023, (1648, 1685), 1023, 1,
         {16: 1662, 17: 836, 18: 416, 19: 213, 20: 111, 21: 52, 22: 26, 23: 16}),
        (1025, (1685, 1648), 1025, 1,
         {16: 1662, 17: 836, 18: 416, 19: 213, 20: 95, 21: 52, 22: 26, 23: 16, 24: 16}),
    )
    predictions = (
        (32753, (1815, 1815), -15, 0, {15: 3630}),
        (17, (1767, 1767), 17, 1, {16: 1605, 17: 964, 18: 964}),
        (32751, (1601, 1603), -17, 0, {15: 3204}),
        (8189, (1636, 1752), -3, 0, {13: 3388}),
        (21, (1743, 1743), 21, 1, {16: 1924, 17: 780, 18: 781}),
        (32747, (1557, 1556), -21, 0, {15: 3113}),
    )
    require(tuple(row[0] for row in predictions) ==
            PREDICTIONS["entry"]+PREDICTIONS["column"])
    require(len({row[0] for row in predictions}) == 6)
    require(sum(row[3] for row in predictions) == 2)
    require(sum(sum(row[4].values()) for row in predictions) == 20353)
    for r, expected, center, exact, finite in candidates+predictions:
        signs, histogram = Counter(), Counter()
        for q in ODDS:
            # At most one signed numerator lies in [-LIMIT,LIMIT].
            p = (r*q + M//2) % M - M//2
            if abs(p) > LIMIT or gcd(p, q) != 1:
                continue
            signs[p < 0] += 1
            difference = p-center*q
            if difference:
                histogram[(difference & -difference).bit_length()-1] += 1
            else:
                require((p, q) == (center, 1))
                histogram[0] += 1
        require((signs[False], signs[True]) == groups[r] == expected)
        require(histogram.pop(0, 0) == exact and histogram == finite)
        print(r, expected, "center", center, "exact", exact, "delays", finite)


if __name__ == "__main__":
    groups = census()
    rankings(groups)
    delays(groups)
