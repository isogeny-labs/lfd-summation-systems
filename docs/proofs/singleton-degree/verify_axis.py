"""Exact tests for one-axis.md. Python 3.10+ standard library."""
from itertools import combinations
from verify_quantitative import Field, addbit
from verify_growth import cartan


def budgets():
    count = 0
    for D in range(2, 257):
        m = 20 + D.bit_length()
        K = 256*m*(D+1)
        M = 2**24 * K**4
        h, p = 128*M, 128*M+4*D
        assert 256**2 * K**4 < M
        assert (256*M)**2 * 4 < 2**(240*m)
        assert M.bit_length() <= 11*m and p.bit_length() <= 12*m
        assert p-2*M <= h-M and 128*M < p
        R = 4*m*D
        G, L = 4*R+1, 8*R
        for d in range(2, D+1):
            active = 64*m*(D+d)
            assert active >= (16*m+1)*(D-d)+32*m*D+1
            for s in range(2, d+1):
                count += 1
                assert active-16*m >= 64*m*(D+d-s)
                assert 32*m*D - (16*m+1)*(d-s) >= s
        for t in {1,D//2,D}:
            w = t*((4096*m*D*D+t-1)//t)
            assert w%t == 0 and D*L <= w <= 8192*m*D*D
            assert w*p > 4*D*(G+2*R+2)
            logsum = (w.bit_length()+4*D*p.bit_length()
                      +2*D*(2*w).bit_length()+D*(2*D*p).bit_length())
            assert D*logsum < w
    print("inductive sizes", count)


def deletion(pool, degree):
    # A central nine-vertex edge and nine incident triples sharing vertices.
    size = 9
    e = set(range(size))
    leaves = [{a,size+a,size+(a+1)%size} for a in range(size)]
    pivot = size-1
    vertices = sorted(set(range(2*size)) - {pivot})
    slots = [2*v+c for v in vertices for c in (0,1)]
    index = {w:i for i,w in enumerate(combinations(slots,degree))}
    # Columns of the projection are indexed by a common monomial basis
    # before quotienting by the pair relations. The center is already killed.
    def projected(gone):
        available = [i for i in slots if i//2 not in gone]
        rows = {}
        for leaf in leaves:
            support = leaf-{pivot}
            if pivot in leaf:
                support ^= e-{pivot}
            support -= gone
            for rest in combinations(available, degree-2):
                row = 0
                for a in support:
                    for b in support:
                        dst = (2*a,2*b+1)+rest
                        if len(set(dst)) == degree:
                            row ^= 1 << index[tuple(sorted(dst))]
                addbit(rows,row)
        # Dual basis of this quotient, pulled back by coordinate projection.
        funcs = {}
        for term in combinations(available,degree):
            i = index[term]
            if i+1 not in rows:
                funcs[i] = 1 << i
            else:
                row = rows[i+1] ^ (1 << i)
                while row:
                    j = row.bit_length()-1
                    if j+1 in rows:
                        row ^= rows[j+1] ^ (1 << j)
                    else:
                        funcs[j] |= 1 << i
                    row ^= 1 << j
        return rows, funcs

    old, source = projected(set())
    image = {}
    for i,j in combinations(range(pool),2):
        _, dual = projected(leaves[i] | leaves[j])
        for col in dual.values():
            addbit(image, col)
    for f in image.values():
        assert all((f & rel).bit_count()%2 == 0 for rel in old.values())
    print("deletion pool", pool, "degree", degree, "source", len(source),
          "joint rank", len(image))
    assert (len(image) == len(source)) == (pool == 8)
    return [sum(1 << a for a in edge) for edge in [e]+leaves]


def coverage():
    # R=1, G=5, L=8 on 31 sites. Force one old insertion neighbour.
    n,R,G,L = 31,1,5,8
    def arc(a):
        return sum(1<<((a+j)%n) for j in range(L))
    count = 0
    maxgain = 0
    for t in range(1,6):
        for sites in combinations(range(n),t):
            if not any(x in sites for x in (0,1,n-1)):
                continue
            covered = 0
            for x in sites:
                covered |= arc(x)
            placed = sorted(set(sites) | {0})
            ends = [i for i,x in enumerate(placed)
                    if (placed[(i+1)%len(placed)]-x)%n>G]
            if not ends:
                assert len(placed)==1
                before = after = 0
            else:
                before = placed[ends[0]]
                after = placed[(ends[-1]+1)%len(placed)]
            width = (before-after)%n
            enlarged = covered
            for x in range(width+R+1):
                enlarged |= arc(after+x)
            gain = enlarged.bit_count()-covered.bit_count()
            maxgain = max(gain,maxgain)
            assert gain <= 2*R < L
            count += 1
    print("cyclic insertion checks", count, "maximum gain", maxgain)


def trace(w,p):
    # Independent weight choices, including a composite block count.
    n = w*p
    F = Field(n)
    beta = [1,3,13]
    conj = [[F.frob(b,i) for i in range(n)] for b in beta]
    rank = {}
    for b in beta:
        assert b
    for row in conj:
        for a in range(w):
            F.insert(rank,{j:row[j] for j in range(a,n,w)})
    actual = {}
    for i in range(n):
        vector = sum(F.trace(F.mult(1<<i,b),w) << (j*n)
                     for j,b in enumerate(beta))
        addbit(actual,vector)
    assert len(actual)==len(rank)==w*len(beta)
    checks = 0
    for d in range(1,min(w,4)+1):
        for offsets in combinations(range(w),d):
            a = max(offsets,key=lambda b:min((b-u)%w or w for u in offsets))
            active = sorted((b-a)%w for b in offsets)
            assert (w-active[-1])*d >= w
            for row in conj:
                for j in range(p):
                    unsquared = F.frob(row[a],w*j)
                    for b in active:
                        assert row[(a+b+w*j)%n]==F.frob(unsquared,b)
                        checks += 1
    print("blocks", p, "width", w, "both trace ranks", len(rank),
          "rotated entries", checks)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    budgets()
    deletion(4, 2)
    deletion(8, 2)
    cols = deletion(8, 3)
    assert not any(cartan(cols, 2, 4)[1:])
    coverage()
    trace(5,7)
    trace(6,6)
