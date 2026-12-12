"""Finite tests for all.md, with verify_abundance.py in the same directory."""
from collections import Counter, defaultdict
from itertools import combinations
from math import factorial
from verify_abundance import Field, gaussian, rank, span, subspaces


def check_prefix(points, prefix, seed=()):
    """Check the maximal-prefix argument in original binary coordinates."""
    fixed = list(seed)+[v for pair in prefix for v in pair]
    assert rank(fixed) == len(seed)+2*len(prefix)
    preimage = set(span(fixed))
    pool = [(x, y) for x, y in points if x in preimage or y in preimage or x^y in preimage]
    assert len(pool) == len(points)
    picked = []
    for x, y in pool:
        value = rank(fixed+[x, y])
        assert value <= len(fixed)+1
        if value > len(fixed):
            picked.append((x, y))
            fixed.append(x if rank(fixed+[x]) > len(fixed) else y)
    original = rank([v for pair in points for v in pair]+list(seed))
    assert original == len(fixed)
    for j in range(1, len(picked)+1):
        rows = list(seed)+[v for pair in prefix+picked[:j] for v in pair]
        assert rank(rows) == len(seed)+2*len(prefix)+j
    return len(picked)


def binary_field_test():
    F = Field(0x43)
    sq, q, H = F.sq, F.q, set(F.H)
    mul = [[F.mul(x, y) for y in range(q)] for x in range(q)]
    base = []
    for x in F.H:
        if rank(base+[x]) > len(base):
            base.append(x)
    vals = span(base)
    spaces = [set(vals[i] for i in span(rows)) for rows in subspaces(5, 3)]
    assert len(spaces) == gaussian(5, 3)
    hist, tails = Counter(), Counter()
    trace_cases = compatible = 0
    for c in range(1, q):
        inv = F.inv(sq[c])
        # Enumerate all ambient ordered pairs, grouping by constant b.
        curves = defaultdict(list)
        for x in range(q):
            for y in range(q):
                xy = mul[x][y]
                b = sq[xy] ^ mul[c][xy] ^ mul[sq[c]][sq[x^y]]
                if b:
                    curves[b].append((x, y))
        for b in range(1, q):
            ambient = curves[b]
            assert len(ambient) <= 2*q
            assert max(Counter(x for x, _ in ambient).values(), default=0) <= 2
            assert max(Counter(y for _, y in ambient).values(), default=0) <= 2
            assert max(Counter(x^y for x, y in ambient).values(), default=0) <= 4
            points = [(x, y) for x, y in ambient if x in H and y in H]
            good = mul[b][inv] in H
            compatible += good
            roots = [a for a in range(q) if sq[sq[a]] ^ mul[c][sq[a]] == b]
            assert len(roots) == 2*good
            if not good:
                assert not points
            for x in H:
                for y in H:
                    xy = mul[x][y]
                    f = sq[xy] ^ mul[c][xy] ^ mul[sq[c]][sq[x^y]] ^ b
                    assert (mul[f][inv] in H) == good
                    trace_cases += 1
            planes = {frozenset((x, y, x^y)) for x, y in points if x and y and x != y}
            contained = 0
            for U in spaces:
                live = [(x, y) for x, y in points if x in U and y in U]
                hist[rank([v for pair in live for v in pair])] += 1
                # In dimension three every single plane is a maximal direct sum.
                options = [list(sorted(p))[:2] for p in planes if p <= U]
                contained += len(options)
                if not options:
                    tails[check_prefix(live, [])] += 1
                for pair in options:
                    tails[check_prefix(live, [pair])] += 1
            assert contained == len(planes)*gaussian(3, 1)
    assert sum(hist.values()) == len(spaces)*(q-1)**2
    print("field size", q, "spaces", len(spaces), "coefficient pairs", (q-1)**2,
          "trace zero", compatible, "trace checks", trace_cases)
    print("coordinate dimension histogram", sorted(hist.items()))
    print("additional dimensions over maximal prefixes", sorted(tails.items()))


def synthetic():
    # In the quotient by a one-dimensional seed, the first two planes
    # form a direct sum. Each further plane meets that sum in a line.
    seed = [1]
    prefix = [(2, 4), (8, 16)]
    extra = [(2^(i & 1), 32 << i) for i in range(6)]
    points = prefix+extra+[(0, 1), (2, 3), (4, 8)]
    assert check_prefix(points, prefix, seed) == 6
    for subset in combinations(extra, 5):
        assert check_prefix(prefix+list(subset), prefix, seed) == 5
    print("synthetic five-direction witnesses", 6)


def thresholds():
    # Exact l for n=2^L with L a power of two. For moderate sizes
    # compare 2^(2n) 8^l against l! using integers.
    for L in (16, 32, 64, 128, 256, 512, 1024):
        n = 1 << L
        denominator = L-2*(L.bit_length()-1)
        l = (2*n+denominator-1)//denominator
        if L == 16:
            assert factorial(l) > 1 << (2*n+3*l)
        # l! >= (l/e)^l > (l/4)^l. Use log2(l) >= floor(log2(l)).
        assert (l.bit_length()-1-5)*l > 2*n
        # exp(16*4^5) < 2^(2*16*4^5), r <= n/32 for this test.
        if L >= 32:
            assert 2*n+5*(5+n//32-n//2)+2*16*4**5 < 0
    print("factorial thresholds", 7)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    synthetic()
    thresholds()
    binary_field_test()
