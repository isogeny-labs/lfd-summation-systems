"""Exact checks for A gauge test for full-spectrum aspects."""
from fractions import Fraction as Q
from math import gcd


if not __debug__:
    raise RuntimeError("Enable assertions")


def bins():
    lengths = [1, 2, 3, 17, 63, 4, 131, 7, 31, 65]
    levels = [2, 3, 5, 6, 7, 30, 31, 32, 90, 91]
    values = []
    last = []
    for size, h in zip(lengths, levels):
        for i in range(size):
            f = Q(2*size-i, 2*size*2**h)
            assert Q(1, 2**(h+1)) < f <= Q(1, 2**h)
            values.append(f)
        last.append(len(values)-1)
    full = sum(4**i*f for i, f in enumerate(values))
    kept = sum(4**i*values[i] for i in last)
    assert kept <= full < Q(8, 3)*kept
    for start in last:
        assert sum(values[i] for i in last if i >= start) < 4*values[start]
    print("gauge values and retained bins", len(values), len(last))


def returns():
    good = removed = 0
    for n in (32, 48, 64, 96, 128):
        for i in range(1, 521):
            x = Q(i, 521)
            if any(abs(q*x-round(q*x)) <= Q(1, n) for q in range(1, n//16)):
                removed += 1
                continue
            seen = {}
            for b in range(n+1):
                cell = (b*n*x) % n // 1
                if cell in seen:
                    m = b-seen[cell]
                    break
                seen[cell] = b
            else:
                raise AssertionError("missing Dirichlet pair")
            num = round(m*x)
            common = gcd(num, m)
            a, q = num//common, m//common
            assert n//16 <= q <= n and abs(q*x-a) <= Q(1, n)
            for offset in (Q(0), Q(1, 7), Q(21, 37)):
                target = -(n+offset)*x
                l = (round(q*target)*pow(a, -1, q)) % q
                test = (n+l+offset)*x
                assert n <= n+l < 2*n
                assert abs(test-round(test)) <= Q(9, n)
                good += 1
    print("short returns and deleted seeds", good, removed)


def pruning():
    # Nested rational grids of mesh N^-2 in [0,1]. Use exponential
    # lengths 2^-N and an irregular sequence of retained scales.
    selected = []
    removed = total = 0
    for n in (16, 32, 128, 256, 1024):
        length = Q(1, 2**n)
        grid = n*n
        forbidden = set()
        upper = Q(0)
        for center, old in selected:
            lo, hi = grid*(center-4*old), grid*(center+4*old)
            forbidden.update(range(-(-lo//1), hi//1+1))
            upper += 1+8*old*grid
        assert len(forbidden) <= upper <= Q(grid, 3)
        removed += len(forbidden)
        count = 0
        for i in range(1, grid):
            if i not in forbidden:
                # Future deletion only needs actual locations for
                # non-final families.
                if n < 1024:
                    selected.append((Q(i, grid), length))
                count += 1
                if count == grid//4:
                    break
        assert count == grid//4 and grid*length < Q(1, 4)
        total += count
    print("discarded candidates and selected children", removed, total)


def mass():
    # Coarse and fine contributions for all dyadic test lengths.
    scales = (16, 32, 64, 128, 512, 2048)
    f = [Q(1, 2**h) for h in (3, 4, 6, 8, 9, 12)]
    weight = sum(n*n*v for n, v in zip(scales, f))
    for exponent in range(1, 2049):
        t = Q(1, 2**exponent)
        coarse = []
        fine = Q(0)
        for n, v in zip(scales, f):
            if n < exponent:
                continue  # child is longer than t
            if 2*t*n*n < 1:
                coarse.append(v)
            else:
                fine += (1+2*t*n*n)*v
        assert fine <= 4*t*weight
        if coarse:
            assert sum(coarse) <= 4*coarse[0]
    print("intermediate mass bounds", 2048)


if __name__ == "__main__":
    bins()
    returns()
    pruning()
    mass()
