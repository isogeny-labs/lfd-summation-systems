"""Direct ranks for weighted placements including repeated labels."""
from itertools import combinations, combinations_with_replacement, product
from verify_quantitative import Field


def check(h, ranks, caps, shifts):
    f = Field(5)
    q, t = len(caps), sum(caps)
    choices = []
    for r, m in zip(ranks, caps):
        choices.append([(s, a) for j in range(m+1)
                        for s in combinations(range(h), j)
                        for a in combinations_with_replacement(range(r), m-j)])
    terms = [{} for _ in range(t+1)]
    for state in product(*choices):
        sites = [x for s, _ in state for x in s]
        if len(sites) == len(set(sites)):
            group = terms[len(sites)]
            group[state] = len(group)
    maps = [0]
    for b in range(1, t+1):
        basis = {}
        for state in terms[b]:
            col = {}
            for i in range(q):
                s, a = state[i]
                for j, x in enumerate(s):
                    value = 1
                    for k in range(ranks[i]):
                        row = (s[:j] + s[j+1:], tuple(sorted(a+(k,))))
                        dst = state[:i] + (row,) + state[i+1:]
                        if value:
                            col[terms[b-1][dst]] = value
                        value = f.mult(value, f.frob(x, shifts[i]))
            f.insert(basis, col)
        maps.append(len(basis))
    maps.append(0)
    hom = [len(term)-maps[i]-maps[i+1] for i, term in enumerate(terms)]
    for i in range(t):
        if h >= sum(ranks)+i:
            assert hom[i] == 0
    if max(caps)==1 and h==sum(ranks)+t-2 and not any(shifts):
        assert hom[t-1] > 0
    print(h, ranks, caps, shifts, list(map(len, terms)), maps[1:-1], hom)


if __name__ == '__main__':
    for ranks, caps in [((2,), (3,)), ((3, 2), (1, 1)), ((1, 2), (2, 1)),
                        ((2, 2), (2, 2)), ((1, 1, 2), (1, 1, 1)),
                        ((2, 2, 2), (1, 1, 1)), ((1, 2, 1), (2, 1, 1))]:
        for h in range(sum(ranks)+sum(caps)-3, sum(ranks)+sum(caps)):
            for shifts in sorted({(0,)*len(caps), tuple(range(len(caps)))}):
                check(h, ranks, caps, shifts)
