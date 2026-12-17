"""Boundary observations for the eight-change restriction, over F_2.

Bit zero is the lowest register bit above D. T drops the low M bits.
The dual test uses linear algebra. The independent direct test repeatedly
removes labels having no single witness that works for every block branch.
"""

from functools import lru_cache
from itertools import combinations, product


def require(condition):
    if not condition:
        raise ArithmeticError("linear observation check failed")


def units(n):
    return tuple(1 << i for i in range(n))


def spaces(n):
    # All row-reduced echelon forms in n columns.
    for rank in range(n+1):
        for pivots in combinations(range(n), rank):
            free = [(i, j) for i, p in enumerate(pivots)
                    for j in range(p+1, n) if j not in pivots]
            for mask in range(1 << len(free)):
                rows = [1 << p for p in pivots]
                for b, (i, j) in enumerate(free):
                    if mask >> b & 1:
                        rows[i] |= 1 << j
                yield tuple(rows)


def reduce_rows(rows):
    base = {}
    for x in rows:
        for p in sorted(base):
            if x & p:
                x ^= base[p]
        if x:
            p = x & -x
            for q in base:
                if base[q] & p:
                    base[q] ^= x
            base[p] = x
    return tuple(base[p] for p in sorted(base))


def perpendicular(rows, n):
    rows = reduce_rows(rows)
    pivots = [x & -x for x in rows]
    return tuple(j + sum(p for x, p in zip(rows, pivots) if x & j)
                 for j in units(n) if j not in pivots)


def dual(n, M, rows):
    kernel = perpendicular(rows, n)
    low = units(M)
    w = low
    while True:
        inter = perpendicular(kernel + perpendicular(w, n), n)
        shifted = [(x << M) % (1 << n) for x in inter]
        new = reduce_rows(low + tuple(shifted))
        if new == w:
            break
        require(len(w) < len(new))
        w = new
    if any(x >> (n-M) for x in inter):
        return False
    # Shift is injective on inter, with image disjoint from the low M bits.
    require(len(w) == M + len(inter))
    require(len(reduce_rows(w+rows)) == M+len(rows) <= n)
    return True


@lru_cache(None)
def carries(M, e, u):
    # Consider every inserted word z and every I. The required J is
    # determined modulo 2^M by the unrolled, restricted carry relation.
    N = 1 << M
    choices = []
    for z in range(N):
        k = z ^ ((N-1)*e)
        result = set()
        for i in range(N):
            j = (i-u-k) % N
            v, parity = divmod(u-i+j+k, N)
            require(not parity and v in (0, 1))
            result.add(v)
        choices.append(tuple(sorted(result)))
    return choices


def direct(n, M, e, labels):
    # Witness low M bits must be zero. The missing negative-sign
    # decomposition has register zero and carry zero. A terminal
    # register can be reset to any witness with the same stored label.
    witnesses = []
    alive = 0
    for x in range(0, 1 << n, 1 << M):
        children = [2*labels[(x >> M) | (z << (n-M))] for z in range(1 << M)]
        for u in (0, 1):
            if e and x == u == 0:
                continue
            parent = 1 << (2*labels[x]+u)
            needs = 0
            for base, values in zip(children, carries(M, e, u)):
                for v in values:
                    needs |= 1 << (base+v)
            alive |= parent
            witnesses.append((parent, needs))
    while alive:
        updated = 0
        for parent, needs in witnesses:
            if not needs & ~alive:
                updated |= parent
        if updated == alive:
            return True
        require(not updated & ~alive)
        alive = updated
    return False


def check(n, E, middle, lengths, minima=None):
    rows = middle+units(n)[-E:]
    rank = len(rows)
    labels = [sum((bin(x & r).count("1") % 2) << i for i, r in enumerate(rows))
              for x in range(1 << n)]
    require(len(set(labels)) == 1 << rank)
    result = [0, 0, 0]
    for M in lengths:
        ok = dual(n, M, rows)
        if n-E >= (len(middle)+1)*M:
            require(ok)
        if all(r & (r-1) == 0 for r in middle):
            # Each lane must contain an unobserved coordinate.
            gaps = {j % M for j in range(n-E) if 1 << j not in middle}
            require(ok == (len(gaps) == M))
            if not ok:
                require(len(middle) >= (n-E)//M)
        for e in (0, 1):
            predicted = ok and (not e or rank < n-M)
            require(direct(n, M, e, labels) == predicted)
            if not predicted and minima is not None:
                minima[M, e] = min(minima.get((M, e), n+1), rank)
            result[0] += 1
            result[1+e] += predicted
    return result


def switched(E):
    # A de Bruijn cycle, least significant digit first. At each
    # previously unseen edge of the (E-1)-word graph, consume it.
    size = 1 << E
    edges = [[0, 1] for _ in range(size//2)]
    stack, path = [(0, None)], []
    while stack:
        v, incoming = stack[-1]
        if edges[v]:
            word = v + edges[v].pop()*(size//2)
            stack.append((word >> 1, word))
        else:
            stack.pop()
            if incoming is not None:
                path.append(incoming)
    path.reverse()
    start = path.index(1)
    path = path[start:] + path[:start]
    require(sorted(path) == list(range(size)))
    require(all((x >> 1) == y % (size//2)
                for x, y in zip(path, path[1:]+path[:1])))
    for m in range(1, size+1):
        observe = {path[j % size]: m-j for j in range(1, m+1)}
        require(len(observe) == m)
        # From word 1 the outgoing bit is one. The next m
        # observations carry it all the way down to position zero.
        pos = m
        for j in range(1, m+1):
            require(observe[path[j % size]] == pos-1)
            pos -= 1
        require(pos == 0)
        if E <= 3:
            labels = []
            for x in range(1 << (E+m)):
                top = x >> m
                bit = (x >> observe.get(top, 0)) & 1
                labels.append(2*top+bit)
            for e in (0, 1):
                require(not direct(E+m, 1, e, labels))
    print("one switched bit for top", E, "and up to", size, "middle bits")


def main():
    for E in (2, 3, 8):
        switched(E)
    for E in (1, 2):
        counts = [0, 0, 0]
        total = 0
        for m in range(6):
            n = m+E
            minima = {}
            for middle in spaces(m):
                total += 1
                got = check(n, E, middle, range(1, n+1), minima)
                counts = [a+b for a, b in zip(counts, got)]
            for M in range(1, n+1):
                plus = E + m//M
                require(minima[M, 0] == plus)
                require(minima[M, 1] == max(E, min(plus, n-M)))
        require(total == 465)
        require(counts == ([5326, 1017, 638] if E == 1 else [6256, 1027, 638]))
        print("top", E, "spaces", total, "cases, positive and negative survivors", counts)
    counts = [0, 0, 0]
    # Include sparse observations and parity rows with nonlocal supports.
    for m, middle in ((2, ()), (3, (1,)), (3, (5,)), (4, (5, 10)),
                      (4, (3, 12)), (5, (1, 4, 16)), (5, (17, 10))):
        got = check(m+8, 8, middle, range(1, 5))
        counts = [a+b for a, b in zip(counts, got)]
    require(counts == [56, 13, 8])
    print("top 8 cases, positive and negative survivors", counts)


if __name__ == "__main__":
    main()
