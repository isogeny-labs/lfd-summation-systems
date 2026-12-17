"""Top cycles, omission subspaces and the weighted attaching map."""
from itertools import permutations, combinations
from verify_quantitative import Field

F = Field(5)


def cycles(sites, matrices):
    # Kernel of the transpose differential with all old labels placed.
    basis = {}
    for state in permutations(sites, len(matrices)):
        col = {(i, state[:i] + state[i+1:], j): a
               for i, x in enumerate(state)
               for j, a in enumerate(matrices[i][x]) if a}
        combo = {state: 1}
        while col:
            key = min(col)
            if key not in basis:
                scale = F.inv(col[key])
                basis[key] = [{i: F.mult(a, scale) for i, a in v.items()}
                              for v in (col, combo)]
                break
            scale = col[key]
            for v, w in zip((col, combo), basis[key]):
                F.accumulate(v, w, scale)
        else:
            yield combo


def audit(h, r, t, twists):
    sites = tuple(range(h))
    matrices = []
    for twist in twists:
        mat = []
        for x in sites:
            a, z = F.frob(x, twist), 1
            col = []
            for _ in range(r):
                col.append(z)
                z = F.mult(z, a)
            mat.append(col)
        matrices.append(mat)
    assert len(matrices) == t
    old = matrices[:-1]
    dim = sum(1 for _ in cycles(sites, old))
    support, attach = {}, {}
    for subset in combinations(sites, h-r):
        for v in cycles(subset, old):
            F.insert(support, v)
    for x in sites:
        for v in cycles(sites[:x] + sites[x+1:], old):
            F.insert(attach, {(j, s): F.mult(a, b)
                              for j, a in enumerate(matrices[-1][x]) if a
                              for s, b in v.items()})
    assert r*len(support) <= len(attach) <= r*dim
    return dim, dim - len(support), r*dim - len(attach)


if __name__ == '__main__':
    print("h r labels twists : dim, support gap, attaching gap")
    for t, rmax in [(3,5), (4,2)]:
        for r in range(1, rmax+1):
            for h in range(r+t-1, min(2*r+2*t,12)):
                for twists in [(0,)*t, tuple(range(t))]:
                    print(h, r, t, twists, audit(h, r, t, twists), flush=True)
