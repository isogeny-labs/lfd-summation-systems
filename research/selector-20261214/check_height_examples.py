"""Small exact tests for tree pruning, conditional smoothing and lattice splits."""
from collections import Counter, defaultdict
from itertools import product

from check_row_products import correlation, data, require, SCALE
from check_three_windows import convolution


def regularize(points,n,k):
    """Low digits first. Work back from the last complete block."""
    stop = n//k*k
    groups = {}
    for x in points:
        groups[x % (1 << stop)] = [x]
    starts = []
    bits = 0
    for j in range(stop-k,-1,-k):
        children = defaultdict(list)
        for y in groups:
            children[y % (1 << j)].append(y)
        classes = defaultdict(list)
        for x,row in children.items():
            s = len(row).bit_length()-1
            b = min((((y^row[0]) & -(y^row[0])).bit_length()-1
                     for y in row[1:]),default=-1)
            classes[s,b].append(x)
        (s,b),parents = max(classes.items(),key=lambda e: len(e[1])*(1 << e[0][0]))
        new = {}
        for x in parents:
            row = children[x]
            if s:
                i = next(i for i,y in enumerate(row) if ((y^row[0])>>b)&1)
                row[i],row[1] = row[1],row[i]
            new[x] = [t for y in row[:1<<s] for t in groups[y]]
        groups = new
        bits += s
        if s:
            starts.append(b)
    require(len(groups[0]) == 1 << bits)
    require(len(points) <= (1 << (bits+n-stop))*(2*(k+1)**2)**(n//k))
    return groups[0],sorted(starts)


def smooth(sample,starts,n,L):
    selected = []
    for j in starts:
        if j+L <= n and (not selected or j >= selected[-1]+L):
            selected.append(j)
    # For the tests extract one complete binary subtree to ensure uniformity.
    def binary(row,levels):
        if not levels:
            return [row[0]]
        j = levels[0]
        low = row[0] % (1 << j)
        branches = [[x for x in row if x % (1 << (j+1)) == low+(bit<<j)]
                    for bit in (0,1)]
        require(all(branches))
        return sum((binary(part,levels[1:]) for part in branches),[])

    sample = binary(sample,selected)
    q = 1 << n
    a = [int(x in sample) for x in range(q)]
    z = convolution(a,[a[-i] for i in range(q)])
    for _ in range(2*L):
        z = convolution(z,z)
    count = 0
    for j in selected:
        for prefix in range(1 << j):
            bins = [sum(z[prefix+(v<<j)::1<<(j+L)]) for v in range(1<<L)]
            require(max(bins)*(1 << L) <= 2*sum(bins))
            count += 1
    return len(selected),count


def lattice():
    tested = 0
    for m in (2,3,4):
        q = 1 << m
        v = data(m)[0]
        w = data(m)[2]
        C = correlation(m,True)
        for r in range(1,q*q,2):
            if any(min(r*x % (q*q), -r*x % (q*q)) < q//4
                   for x in range(1,q//4)):
                continue
            # Lift low targets, with high target zero. Other high targets
            # translate the entire multiplicity table.
            for t in range(q):
                buckets = Counter()
                low = 0
                for x in range(q):
                    for d in range(1-q,q):
                        h,rem = divmod(t-d+r*x,q)
                        if rem:
                            continue
                        buckets[h % q] += 1
                        weight = v[x]*sum(w[i]*w[i-d] for i in range(q) if 0<=i-d<q)
                        require(weight <= 8*41**m*SCALE**2//2**m)
                        low += weight
                require(max(buckets.values()) <= 32)
                require(low == sum(v[x]*C[(r*x+t)%q] for x in range(q)))
                tested += 1
    return tested


if __name__ == '__main__':
    counts = [0,0]
    for n,k,L in ((6,2,2),(7,2,3),(8,2,4)):
        for mask in (0,1,2,4,8,16,33,72):
            for parity in (0,1):
                points = [x for x in range(1<<n) if ((x&mask).bit_count()%2 == parity)]
                if not points:
                    continue
                a,b = regularize(points,n,k)
                got = smooth(a,b,n,L)
                counts = [x+y for x,y in zip(counts,got)]
    print(*counts,"selected intervals and conditional bounds,",lattice(),"lattice splits")
