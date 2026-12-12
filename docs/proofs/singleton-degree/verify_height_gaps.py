"""Rational checks for height-gaps.md. Python 3.10+."""
from fractions import Fraction as F


def endpoint_bound(b):
    # Lower bound (1-2p)/(3-2*tau) >= 13/40.
    for tau in (F(0), F(1, 54)):
        for p in (F(0), tau):
            assert 40*(1-2*p) >= 13*(3-2*tau)
    scale = 10**8
    left, right = 0, scale
    while right-left > 1:
        mid = (left+right)//2
        if mid**40 * b**13 < scale**40:
            left = mid
        else:
            right = mid
    r = F(right, scale)
    assert (r-F(1, scale))**40 * b**13 < 1 <= r**40 * b**13
    sq = 1+r*r/(1-r)
    k = 10000
    while F(k, 10000)**2 <= sq:
        k += 1
    assert sq < 1/(1-r) < 1+1/(1-r)
    print("b", b, "upper r", r, "strict ratio bound", F(k, 10000))


def tail_checks():
    count = 0
    for r in (F(1, 3), F(2, 3), F(4, 5), F(9, 10)):
        for n in range(1, 21):
            for end in (n+1, n+7, n+33):
                tail = sum((r**i for i in range(n+1, end+1)), F(0))
                assert (tail+r**(end+1)/(1-r))/r**(n-1) == r*r/(1-r)
                assert tail/r**(n-1) < r*r/(1-r)
                count += 1
    print("geometric tail checks", count)


def components():
    # Merge intervals separated by at most the fill length.
    from itertools import combinations
    checked = 0
    for size in range(1, 8):
        for starts in combinations(range(10), size):
            for fill in (0, 1, 2):
                gaps = [b-a-1 for a, b in zip(starts, starts[1:])]
                merged = [[starts[0], starts[0]+1]]
                for x in starts[1:]:
                    if x-merged[-1][1] <= fill:
                        merged[-1][1] = x+1
                    else:
                        merged.append([x, x+1])
                assert len(merged) == 1+sum(d > fill for d in gaps)
                assert sum(b-a for a, b in merged)-size <= (size-1)*fill
                checked += 1
    print("finite gap fills", checked)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for b in (2, 4):
        endpoint_bound(b)
    tail_checks()
    components()
