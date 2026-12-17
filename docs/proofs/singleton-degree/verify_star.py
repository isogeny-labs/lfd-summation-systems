"""Check the private-site counterexample over GF(2)."""
from itertools import product, combinations


def rank(columns):
    pivots = {}
    for value in columns:
        while value:
            i = value.bit_length() - 1
            if i not in pivots:
                pivots[i] = value
                break
            value ^= pivots[i]
    return len(pivots)


def star(d):
    rows = [tuple(range(d))] + [(i, i + d) for i in range(d)]
    for k in range(1, d + 2):
        for part in combinations(rows, k):
            assert any(sum(i in row for row in part) == 1 for i in range(2*d))
    terms = [{} for _ in range(d + 2)]
    for state in product(*[(-1, *row) for row in rows]):
        support = [s for s in state if s != -1]
        if len(set(support)) == len(support):
            group = terms[state.count(-1)]
            group[state] = len(group)
    maps = [[]]
    for v, term in enumerate(terms[1:], 1):
        matrix = []
        for state in term:
            column = 0
            for i, row in enumerate(rows):
                if state[i] == -1:
                    for s in row:
                        if s not in state:
                            dst = state[:i] + (s,) + state[i+1:]
                            column ^= 1 << terms[v-1][dst]
            matrix.append(column)
        maps.append(matrix)
    cycle = terms[1][(-1, *range(d))]
    assert maps[1][cycle] == 0
    assert rank(maps[2] + [1 << cycle]) == rank(maps[2]) + 1
    ranks = list(map(rank, maps)) + [0]
    homology = [len(term)-ranks[i]-ranks[i+1] for i, term in enumerate(terms)]
    print(d, list(map(len, terms)), ranks[1:-1], homology)
    assert homology == [0, 1] + [0] * d


if __name__ == "__main__":
    for d in range(1, 8):
        star(d)
