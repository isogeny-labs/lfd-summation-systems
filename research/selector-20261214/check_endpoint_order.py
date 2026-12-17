"""Integer tests for the ordering of 129 and both infinite endpoint sequences.

See endpoint_order.md for the uniform error. Even the square schedule k=4
has width 16 and expensive direct sums. Default tests use small examples.
"""
from argparse import ArgumentParser
from fractions import Fraction as Q

from check_center_enclosure import enclosure
from check_row_products import SCALE, correlation, data, require


def limit_proxy(n):
    """Return T_n^n as a rational. T_n is an upper bound on Lambda^n."""
    require(n >= 1)
    v = data(n)[0]
    c = correlation(n, True)
    x = [1]*len(v)
    for _ in range(n):
        z = [w*a for w, a in zip(v, x)]
        x = [sum(c[i-j]*u for i, u in enumerate(z)) for j in range(len(v))]
    return Q(max(x), SCALE**(2*n))


def classify(a, b, n, e):
    # a,b are the two positive proxies raised to power n.
    # Error e applies to n times the log-rate difference.
    require(a > 0 and b > 0 and n > 0 and e > 0)
    v = Q(a, b)**e.denominator
    factor = 1 << (n*e.numerator)
    if v > factor:
        return "129 higher rate"
    if v*factor < 1:
        return "endpoint higher rate"
    return "unresolved"


def schedule(k):
    require(k >= 2)
    n = k*k
    e = Q(13*k, 6)+29
    require(e >= 25+Q(9*6*k, 25) and e == 29+Q(13*n, 6*k))
    ref = enclosure(129, n)[1]**n
    for c in range(9, 6*k):
        for sign in (-1, 1):
            proxy = enclosure((1 << c)+sign, n)[1]**n
            yield (c, sign), classify(ref, proxy, n, e)
    yield (6*k, "and up"), classify(ref, limit_proxy(n), n, e)


def check():
    require(2*(1+Q(1, 2*SCALE))**2*25**3 < 4*2**13)
    require(6*9*6 < 13*25 and 25+Q(9*8, 25) < 29)
    require(limit_proxy(1) >= 144)
    for n in range(1, 5):
        # Independent dense multiplication, this time accumulating
        # column vectors of the full power instead of its row sums.
        v = data(n)[0]
        q = len(v)
        w = data(n)[2]
        mat = [[v[i]*sum(w[l]*w[(l+i-j) % q] for l in range(q))
                for i in range(q)] for j in range(q)]
        a = mat
        for _ in range(n-1):
            a = [[sum(x*y for x, y in zip(row, col)) for col in zip(*mat)]
                 for row in a]
        require(max(map(sum, a)) == limit_proxy(n)*SCALE**(2*n))
    require(classify(2**7, 1, 3, Q(2)) == "129 higher rate")
    require(classify(1, 2**7, 3, Q(2)) == "endpoint higher rate")
    require(classify(1, 2**6, 3, Q(2)) == "unresolved")
    require(classify(2**5, 1, 3, Q(3, 2)) == "129 higher rate")
    for k in (2, 3):
        rows = list(schedule(k))
        require(len(rows) == 2*(6*k-9)+1)
        require(all(out == "unresolved" for _, out in rows))
        print("k", k, len(rows), "comparisons including both infinite tails, all unresolved")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--k", type=int)
    args = parser.parse_args()
    if args.k is None:
        check()
    else:
        for tag, verdict in schedule(args.k):
            print(*tag, verdict)
