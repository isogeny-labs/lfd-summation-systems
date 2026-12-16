"""Independent exact finite rankings via cyclic correlations on odd units."""

from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd, log2


def require(ok):
    if not ok:
        raise ArithmeticError("finite alias check failed")


def correlate(a, b):
    """Return sum_i a[i]*b[i+j] at every cyclic shift j."""
    n = len(a)
    require(n == len(b) and min(a) >= 0 and min(b) >= 0)
    # No digit carries, since every coefficient is at most sum(a)*max(b).
    width = (sum(a)*max(b)).bit_length()//8 + 1

    def pack(values):
        return int.from_bytes(b"".join(v.to_bytes(width, "little") for v in values), "little")

    data = (pack(reversed(a))*pack(b)).to_bytes(2*n*width, "little")
    result = [0]*n
    for k in range(2*n-1):
        result[(k+1) % n] += int.from_bytes(data[k*width:(k+1)*width], "little")
    require(sum(result) == sum(a)*sum(b) and result[0] == sum(x*y for x, y in zip(a, b)))
    return result


def masses(depth, model):
    n = 1 << depth
    # Append a low bit on the right of the matrix product.
    rows = [(1, 0, 0, 1)]
    for _ in range(depth):
        rows = [word for a, b, c, d in rows for word in
                ((a+b, -2*b, c+d, -2*d), (-2*a, a+b, -2*c, c+d))]
    if model == "entry":
        w = [sum(map(abs, row)) for row in rows]
        u = [sum(x*x for x in row) for row in rows]
    else:
        w = [max(abs(a)+abs(c), abs(b)+abs(d)) for a, b, c, d in rows]
        u = [x*x for x in w]
    corr = correlate(w, w)
    require(corr[1:] == corr[:0:-1])

    # Evaluate all r=±5^j. Split k by its additive order m modulo n.
    # The two orders 1 and 2 contribute the same value for every odd r.
    half = n//2
    total = [u[0]*corr[0]+u[half]*corr[half]]*(n//4)
    for d in range(2, depth+1):
        m = 1 << d
        k = [n//m*pow(5, i, m) for i in range(m//4)]
        require(len({min(t, n-t) for t in k}) == m//4)
        block = correlate([u[t]+u[-t] for t in k], [corr[t] for t in k])
        for j in range(n//4):
            total[j] += block[j % len(block)]
    out = {min(t, n-t): v for t, v in zip(k, total)}
    require(len(set(out.values())) == n//4)
    for r in (1, 9, 63, 65, 255, 257, 511, n//2-65):
        require(out[r] == sum(x*corr[r*i % n] for i, x in enumerate(u)))
    return out, sum(w)**2*sum(u)


def key(p, q, n):
    r = p*pow(q, -1, n) % n
    return min(r, n-r)


def check():
    groups = defaultdict(list)
    for p in range(1, 512, 2):
        for q in range(1, 512, 2):
            if gcd(p, q) == 1:
                groups[key(p, q, 65536)].append((p, q))
    require(sum(map(len, groups.values())) == 53187 and len(groups) == 15441)
    missing = set(range(1, 2048, 2)) - {key(r, 1, 4096) for r in groups}
    require(missing == {683, 1023, 1025, 2045, 2047})
    sizes = Counter(map(len, groups.values()))
    require([sizes[i] for i in range(1, 9)] == [1893, 782, 4348, 6090, 1802, 382, 128, 16])
    expected = {
        "entry": [255, 32513, 43, 257, 7, 32511, 63, 65, 32703, 85, 9],
        "column": [43, 7, 65, 32703, 9, 63, 257, 32511, 255, 32513, 85],
    }
    for model in expected:
        lo, dl = masses(12, model)
        hi, dh = masses(16, model)
        score = {r: Fraction(hi[r], lo[key(r, 1, 4096)]) for r in hi}
        require(len(set(score.values())) == 16384)
        print(model, len(groups), "distinct scores among the sampled pairs")
        order = sorted(groups, key=score.get, reverse=True)
        require(order[:18] == [1, 3, 5, 11, 21, 15, 17] + expected[model])
        for j, r in enumerate(order[:18], 1):
            print(j, r, groups[r], f"{-log2(score[r]*dl/dh)/4:.10f}")
        print("raw masses at 65", lo[65], hi[65])


if __name__ == "__main__":
    check()
