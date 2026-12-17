"""Exact cyclic examples and budget checks. Python standard library."""
from itertools import combinations, combinations_with_replacement, product
from collections import Counter
from verify_quantitative import Field, addbit, rem
from verify_growth import kernel


def parameters():
    assert 64*(1+2*4**128 + 4*15**128//2**128 + 4) < 8**128
    for D in range(2,257):
        q = 1 << (128 + (D-1).bit_length())
        p = (q**4-1)//(q-1)
        assert 2**128*D <= q < 2**129*D and q+1 >= 512*D
        R = 4*(20+D.bit_length())*D
        for t in (1,D):
            w = t*((8*R+t-1)//t)
            assert 8*R <= w < 8*R+t and w%t == 0
            assert w*p > 4*D*(6*R+3)
        for d in range(2,D+1):
            live = 256*(D+d)
            protected = 3*D + 6*(D-d)+6
            assert protected <= 9*D and live-8*protected >= 32*D+6
            assert 32*D > 14*(d-2)
            for i in range(2,d):
                c = d-i
                assert c+i-2 == d-2
                assert protected <= 3*D+6*(D-c)
                assert live-14*i >= 256*(D+c)
    print("caps checked",255)


def geometry(u):
    q = 2**u
    p = q**3+q**2+q+1
    F = Field(4*u)
    for alpha in range(2,q**4):
        seen = {}
        x = 1
        while x not in seen:
            seen[x] = len(seen)
            x = F.mult(x,alpha)
        if len(seen)==q**4-1:
            break
    else:
        raise AssertionError()
    sub = [0]+[x for x in seen if seen[x]%p==0]
    assert len(sub)==q and all(F.frob(x,u)==x for x in sub)
    e = {0} | {seen[alpha^x]%p for x in sub}
    assert len(e)==q+1
    # All sites are translates of site zero. The set of nonzero
    # differences indexes all the lines other than zero meeting it.
    diffs = {(a-b)%p for a in e for b in e if a!=b}
    assert len(diffs)==q*(q+1)
    external = Counter((i+b)%p for i in diffs for b in e if (i+b)%p not in e)
    assert max(external.values())<=2
    poly = sum(1<<a for a in e)
    a,b = (1<<p)|1,poly
    while b:
        a,b = b,rem(a,b)
    rank = p-(a.bit_length()-1)
    # Rank of all translates by direct binary elimination.
    cols = []
    basis = {}
    for i in range(p):
        mask = sum(1<<((b+i)%p) for b in e)
        addbit(basis,mask)
        cols.append(mask)
    assert len(basis) == rank
    print("q",q,"sites",p,"rank",rank,"kernel",p-rank,
          "max lines through outside point",max(external.values()))
    return e,p,cols


def paired(e,p):
    def line(i):
        return {(x+i)%p for x in e}
    def star(i,a):
        drops = {(a-y+t)%p for y in e if (a-y)%p!=i for t in (-1,0,1)}
        pts = {a}.union(*(line(k) for k in drops))
        return drops,pts
    hits = Counter()
    losses = []
    for a in e:
        drops,pts = star(0,a)
        hits.update(pts)
        losses.extend(len(line(k)&pts) for k in range(p) if k not in drops)
    assert max(hits.values())<=7 and max(losses)<=7
    accepted = rejected = blocked = 0
    for j in (p-1,0,1):
        protected = {p-1,0,1,(j-1)%p,j,(j+1)%p}
        pivots = {min(line(k)-set().union(*(line(z) for z in protected-{k}))) for k in protected}
        for a,b in product(e,line(j)):
            if any(a in line(k) for k in protected-{0}):
                continue
            if any(b in line(k) for k in protected-{j}):
                continue
            gset = {(a-y)%p for y in e}
            hset = {(b-y)%p for y in e}
            both = {(g,(g+t)%p) for g in gset for t in (-1,0,1)
                    if (g+t)%p in hset}
            if both != {(0,j)}:
                rejected += 1
                continue
            ga,pa = star(0,a)
            gb,pb = star(j,b)
            if (pa|pb)&pivots:
                blocked += 1
                continue
            accepted += 1
            assert not (ga|gb)&protected
            assert all((g+t)%p in ga for g in gset-{0} for t in (-1,0,1))
            assert all((g+t)%p in gb for g in hset-{j} for t in (-1,0,1))
            assert all(line(k)-(pa|pb) for k in protected)
    assert accepted and rejected
    print("pair contractions accepted",accepted,"rejected",rejected,"pivot exclusions",blocked,
          "max hits",max(hits.values()),"max loss",max(losses))


def graph_test(cols,degree,erase,shifts):
    # Two labels. Every forbidden pair links label zero to label one.
    p = len(cols)
    cuts = [row << (c*p) for c in range(2) for row in kernel(cols)]
    conflicts = [(1<<i)|(1<<(p+(i+t)%p)) for i in range(p) for t in shifts]
    slots = [i for i in range(2*p) if i not in erase]
    dims,ranks = [],[0]
    for v in range(degree+1):
        terms = {}
        for placement in combinations(slots,degree-v):
            face = sum(1<<i for i in placement)
            if any((face&rel)==rel for rel in conflicts):
                continue
            for idx in combinations_with_replacement(range(len(cuts)),v):
                terms[face,idx] = len(terms)
        dims.append(len(terms))
        if v:
            image = {}
            for face,idx in terms:
                col = 0
                for j in set(idx):
                    tail = list(idx)
                    tail.remove(j)
                    available = cuts[j]&~face
                    while available:
                        bit = available&-available
                        available ^= bit
                        dst = prev.get((face|bit,tuple(tail)))
                        if dst is not None:
                            col ^= 1<<dst
                addbit(image,col)
            ranks.append(len(image))
        prev = terms
    ranks.append(0)
    hom = [d-ranks[i]-ranks[i+1] for i,d in enumerate(dims)]
    print("degree",degree,"erased",sorted(erase),"shifts",shifts,
          "terms",dims,"ranks",ranks[1:-1],"homology",hom)
    return hom


def descent(cols,w):
    p = len(cols)
    n = p*w
    F = Field(n)
    rows = kernel(cols)
    # A binary bit mask is valid exactly when each line of conjugates
    # is orthogonal to all incidence dependencies.
    images = {}
    for j in range(n):
        conj = [1<<j]
        for _ in range(n-1):
            conj.append(F.mult(conj[-1],conj[-1]))
        vector = 0
        for a in range(w):
            for row in rows:
                value = 0
                for i in range(p):
                    if row>>i & 1:
                        value ^= conj[a+w*i]
                vector = (vector<<n)|value
        addbit(images,vector)
    assert len(images)==len(rows)*w
    print("field degree",n,"binary constraint rank",len(images),
          "retained",n-len(images))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parameters()
    for u in range(1,5):
        e,p,cols = geometry(u)
        if u==1:
            small = cols
    paired(e,p)
    descent(small,2)
    descent(small,3)
    for d in (1,2,3):
        assert not any(graph_test(small,d,(),(0,1))[1:])
    for erase in ((0,16),(0,1,2,15,16,17)):
        assert not any(graph_test(small,3,erase,(-1,0,1))[1:])
    assert graph_test(small,3,(0,1,2,3,15,16,17,18),(-1,0,1)) == [70,20,0,0]
