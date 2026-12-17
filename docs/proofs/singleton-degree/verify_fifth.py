"""Exact arithmetic, finite geometry and projected quotient tests for fifth-root.md."""
from itertools import combinations, product
from collections import Counter
from verify_quantitative import Field, addbit


def budgets():
    count = 0
    for D in range(2,257):
        m = 20+D.bit_length()
        q = 1 << (2048*D-1).bit_length()
        assert 2048*D <= q < 4096*D
        M = q**3
        h = 128*M
        p = h+4*D
        assert p-2*M <= h-M and 128*M < p
        assert p.bit_length() <= 12*m
        for t in {1,D,D//2}:
            w = t*((4096*m*D*D+t-1)//t)
            assert w%t==0 and 4096*m*D*D <= w <= 8192*m*D*D
            R = 4*m*D
            assert w >= 8*R*D and w*p > 4*D*(6*R+3)
            assert D*(w.bit_length()+4*D*p.bit_length()+2*D*(2*w).bit_length()
                      +D*(2*D*p).bit_length()) < w
        assert 512*D+257*D+1 <= 1024*D
        if D not in (8,16,32,64,128,256):
            continue
        for d in range(2,D+1):
            for s in range(2,d+1):
                l = d-s
                assert 512*D-s+1 > 256*l
                for i in range(2,l+2):
                    c = l-i+2
                    assert 1 <= c < d and l == c+i-2
                    assert D-d+1 <= D-c
                    assert 1024*(D+d)-256*(s-1+i) >= 1024*(D+c)
                    count += 1
    print("caps",255,"higher target budgets",count)


def geometry(bits, number):
    # Enumerate all allowed lines by translations of the intercept pair.
    k = Field(bits)
    q = 1<<bits
    slopes = [(a,k.mult(a,a)^t) for a in range(q) for t in range(number)]
    points = list(product(range(q),repeat=3))
    lines = []
    through = {v:set() for v in points}
    for a,c in slopes:
        for b,d in product(range(q),repeat=2):
            edge = {(x,k.mult(a,x)^b,k.mult(c,x)^d) for x in range(q)}
            for v in edge:
                through[v].add(len(lines))
            lines.append(edge)
    assert len(lines)==number*q**3
    # Translations of y,z preserve the system so test all slopes at b=d=0.
    hist = Counter()
    for idx in range(0,len(lines),q*q):
        e = lines[idx]
        counts = Counter(j for v in e for j in through[v])
        assert counts.pop(idx) == q and max(counts.values()) == 1
        others = set(counts)
        hist.update(len(through[v]&others) for v in through.keys()-e)
    print("order",q,"parabolas",number,"lines",len(lines),
          "off-edge tests",sum(hist.values()),"maximum",max(hist))
    assert max(hist)<=2*number


def pivot_test():
    # One central edge, twelve active neighbours, two older killed edges.
    e = set(range(12))
    active = [{i,12+i,12+(i+1)%12} for i in range(12)]
    active[8].add(24)
    active[9].add(25)
    killed = {11:e,24:{24,12,16},25:{25,13,17}}
    edges = active+list(killed.values())
    assert all(len(a&b)<=1 for a,b in combinations(edges,2))
    pool = set(range(8))
    def deleted(T):
        return set().union(*(active[i] for i in T))
    slots = [2*i+c for i in range(26) if i not in killed for c in (0,1)]
    basis = {pair:j for j,pair in enumerate(combinations(slots,2))}
    def reduce_vector(v,gone):
        assert not gone & killed.keys()
        v = v-gone
        for pivot,edge in killed.items():
            if pivot in v:
                v ^= edge-gone
        return v
    def dual(T):
        gone = deleted(T)
        rows = {}
        for edge in active:
            reduced = reduce_vector(edge,gone)
            assert reduced == (reduce_vector(edge,set())-gone)
            row = 0
            for a,b in product(reduced,repeat=2):
                row ^= 1 << basis[tuple(sorted((2*a,2*b+1)))]
            addbit(rows,row)
        free = {}
        for key,j in basis.items():
            if any(i//2 in gone for i in key):
                continue
            if j+1 not in rows:
                free[j]=1<<j
                continue
            value = rows[j+1]^(1<<j)
            while value:
                p = value.bit_length()-1
                if p+1 in rows:
                    value ^= rows[p+1]
                else:
                    free[p] |= 1<<j
                    value ^= 1<<p
        return rows, tuple(free.values())
    systems = {T:dual(T) for r in range(4)
               for T in map(frozenset,combinations(pool,r))}
    transitions = 0
    for r in range(3):
        for T in map(frozenset,combinations(pool,r)):
            rels,source = systems[T]
            image = {}
            for a in pool-T:
                more = T|{a}
                for v in range(26):
                    before = reduce_vector({v},deleted(T))
                    assert before-deleted(more) == reduce_vector({v},deleted(more))
                for f in systems[more][1]:
                    addbit(image,f)
                transitions += 1
            assert all((f&rel).bit_count()%2==0 for f in image.values()
                       for rel in rels.values())
            assert len(image)==len(source)
    print("quotients", len(systems),"one-step families",1+8+28,
          "transitions",transitions,"source dimension",len(systems[frozenset()][1]))
    original = systems[frozenset()][1]
    for size in [4,8]:
        image = {}
        for T in map(frozenset,combinations(range(size),2)):
            for v in systems[T][1]:
                addbit(image,v)
        print("pair test",size,"joint rank",len(image),"kernel",len(original)-len(image))
        assert (len(image)==len(original))==(size==8)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    budgets()
    for bits,t in ((2,1),(3,2),(4,3)):
        geometry(bits,t)
    pivot_test()
