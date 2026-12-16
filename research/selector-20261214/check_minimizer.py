"""Exact finite h=2 slope comparisons. Only the printed logarithms are rounded."""

from fractions import Fraction
from math import gcd, log2


def products(depth):
    # Right multiplication by A0 and A1, in high-to-low digit order.
    words = [(1, 0, 0, 1)]
    for _ in range(depth):
        children = []
        for a, b, c, d in words:
            children.extend(((a + b, -2*b, c + d, -2*d),
                             (-2*a, a + b, -2*c, c + d)))
        words = children
    return words


def cyclic_correlation(weights):
    # Pack nonnegative coefficients into a single integer. No base digit
    # can overflow, by Cauchy-Schwarz applied to the aperiodic sums.
    N = len(weights)
    width = (sum(x*x for x in weights).bit_length() + 7) // 8

    def pack(seq):
        return int.from_bytes(b"".join(x.to_bytes(width, "little") for x in seq), "little")

    data = (pack(weights) * pack(reversed(weights))).to_bytes(2*N*width, "little")
    result = [0]*N
    for j in range(2*N-1):
        result[(j-N+1) % N] += int.from_bytes(data[j*width:(j+1)*width], "little")
    assert sum(result) == sum(weights)**2
    assert result[0] == sum(x*x for x in weights)
    if N <= 256:
        for j in range(N):
            assert result[j] == sum(x*weights[i-j] for i, x in enumerate(weights))
    return result


def weights(depth, model):
    rows = products(depth)
    if model == "column":
        w = [max(abs(a)+abs(c), abs(b)+abs(d)) for a, b, c, d in rows]
        return w, [x*x for x in w]
    assert model == "entry"
    return ([sum(map(abs, v)) for v in rows], [sum(x*x for x in v) for v in rows])


def finite(depth, model, ratios):
    N = 1 << depth
    w, u = weights(depth, model)
    corr = cyclic_correlation(w)
    denominator = sum(w)**2 * sum(u)
    result = {}
    for p, q in ratios:
        t = (p * pow(q, -1, N)) % N
        mass = sum(x*corr[t*i % N] for i, x in enumerate(u))
        if depth <= 5:
            direct = sum(w[i]*w[j]*u[k] for i in range(N) for j in range(N)
                         for k in range(N) if (q*(i-j)-p*k) % N == 0)
            assert mass == direct
        result[p, q] = Fraction(mass, denominator)
    return result


def octave(p, q):
    a = Fraction(p, q)
    while a >= 2:
        a /= 2
    while a < 1:
        a *= 2
    return a


def check():
    ratios = [(p, q) for p in range(1, 32, 2) for q in range(1, 32, 2)
              if gcd(p, q) == 1]
    assert len({octave(*t) for t in ratios}) == len(ratios)
    w, u = weights(5, "column")
    corr = cyclic_correlation(w)
    assert (corr[5], corr[11], u[5]+u[-5], u[11]+u[-11]) == (7488, 7504, 400, 320)
    print("Reversed ordering at depth 5, swap gain", (7504-7488)*(400-320))
    for n, expected in [(5, (73996032, 73997312)), (6, (1911582720, 1874346736))]:
        w, u = weights(n, "column")
        corr = cyclic_correlation(w)
        actual = tuple(sum(v*corr[p*i % len(w)] for i, v in enumerate(u))
                       for p in (1, 17))
        assert actual == expected
        print("depth", n, "unnormalized scores for 1 and 17", actual)
    for model in ("column", "entry"):
        for n in range(1, 6):
            finite(n, model, [(1, 1), (3, 1), (1, 3), (7, 5)])
        aliases = finite(6, model, [(1, 1), (61, 3)])
        assert aliases[1, 1] == aliases[61, 3]
        first = finite(12, model, ratios)
        last = finite(16, model, ratios)
        growth = {t: last[t]/first[t] for t in ratios}
        order = sorted(ratios, key=growth.get, reverse=True)
        print(model, len(order), "slopes, finite four-step estimates")
        for t in order[:6]:
            value = growth[t]
            print(octave(*t), f"{-log2(value)/4:.9f}")
        assert order[0] == (1, 1) and growth[order[0]] > growth[order[1]]


if __name__ == "__main__":
    check()
