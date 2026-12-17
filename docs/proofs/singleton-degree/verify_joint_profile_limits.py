"""Exact chain and prefix checks for joint realization of endpoint profiles."""
from fractions import Fraction as Q
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Enable assertions")

ZERO = (0, 0, 0)
ONE = (1, 1, 0)


def symbol(x, i):
    left, right, j = x
    return left if i < j else right


def shift(x):
    a, b, j = x
    return (a, b, j-1) if a != b else x


@lru_cache(None)
def distance(x, y):
    # Exact metric on two-sided binary sequences with at most one change.
    r = max(abs(x[2]), abs(y[2]))
    total = sum(Q(1, 2**abs(i)) for i in range(-r, r+1)
                if symbol(x, i) != symbol(y, i))
    for i in (-r-1, r+1):
        if symbol(x, i) != symbol(y, i):
            total += Q(1, 2**r)
    return total/3


def cycle(k):
    r = k+2
    up = [(0, 1, j) for j in range(r, -r-1, -1)]
    down = [(1, 0, j) for j in range(r, -r-1, -1)]
    size = 4*k*(len(up)+len(down))
    # The target assigns 1/4 to the constant one sequence.
    word = [ZERO]*(3*size//4)+up+[ONE]*(size//4)+down
    errors = [distance(shift(x), y) for x, y in zip(word, word[1:]+[ZERO])]
    assert max(errors) == Q(2, 3*2**r) < Q(1, k)
    # The nearest omitted changes are already close to a visited constant.
    for left, right in ((0, 1), (1, 0)):
        assert distance((left, right, r+1), (left, left, 0)) < Q(1, k)
        assert distance((left, right, -r-1), (right, right, 0)) < Q(1, k)
    return word


def stages():
    words = {k: cycle(k) for k in range(1, 7)}
    length = total = 0
    for k in range(1, 6):
        word = words[k]
        l = len(word)
        target = max(2*k*length, 2*(k+1)*len(words[k+1]))
        copies = max(1, (target-length+l-1)//l)
        before = length
        # Test equals -1 on ZERO, +1 on ONE and 0 at a change at index 0.
        # Four times the difference from its target mean (-1/2) is integral.
        error = 0
        for m, x in enumerate(word*copies, 1):
            score = symbol(x, -1)+symbol(x, 0)-1
            error += 4*score+2
            length += 1
            assert k*abs(error) <= 8*k*l+4*m
            if m % l == 0:
                assert k*abs(error) <= 4*m
            if k >= 2:
                assert before >= 2*k*l
        assert length >= target and (copies == 1 or length-l < target)
        total += error
        assert k*abs(total) <= 8*length
    print("anchored chains", len(words), "stage cuts", length)

    # Trace the first cycle at each radius in a two-sided periodic repetition.
    checked = 0
    for k, word in words.items():
        for i, x in enumerate(word):
            for j in range(-k, k+1):
                assert symbol(word[(i+j) % len(word)], 0) == symbol(x, j)
                checked += 1
    print("traced window coordinates", checked)


def examples():
    n = 48
    w = ''.join('0'*(k*k)+'1'*k for k in range(1, n+1))
    assert len(w) == n*(n+1)*(n+2)//3
    assert w.count('1') == n*(n+1)//2
    for r in range(1, 9):
        size = 2*r+1
        start = sum(k*k+k for k in range(1, size+1))
        actual = {w[i:i+size] for i in range(start, len(w)-size+1)}
        expected = {a*j+b*(size-j) for a, b in (('0', '1'), ('1', '0'))
                    for j in range(size+1)}
        assert actual == expected
        # Finite-window obstruction in the one-way system.
        allowed = {x for x in expected if '10' not in x}
        assert all(x[r] == '0' or x[r+1] == '1' for x in allowed)
        assert all(y[r] == '1' for x in allowed if x[r] == '1'
                   for y in allowed if x[1:] == y[:-1])
    print("two-way and forbidden window tests passed through radius 8")


if __name__ == "__main__":
    stages()
    examples()
