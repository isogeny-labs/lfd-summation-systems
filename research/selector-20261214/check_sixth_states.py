"""Finite integer examples for the sixth comparison. Run with Python 3.9+."""

from fractions import Fraction
from itertools import product

from check_second_states import require


def apply(bit, v):
    x, y = v
    return (y-2*x, y) if bit else (x, x-2*y)


def test_value(t, x, y, z):
    # A terminal weight depending on the target also checks the high carry.
    return (t+1)*sum(map(abs, x))*sum(map(abs, y))*sum(a*a for a in z)


def recurse(p, depth, t, x, y, z):
    if depth == 0:
        return test_value(t, x, y, z)
    total = 0
    for i, k in product(range(2), repeat=2):
        j = (t+i+k) % 2
        child = (t-i+j+p*k)//2
        require(0 <= child <= p)
        total += recurse(p, depth-1, child, apply(i, x), apply(j, y), apply(k, z))
    return total


def words(depth):
    # Form the matrix products from their highest digits on the left.
    mats = [(1, 0, 0, 1)]
    for _ in range(depth):
        new = []
        for a, b, c, d in mats:
            new.append((a+b, -2*b, c+d, -2*d))
            new.append((-2*a, a+b, -2*c, c+d))
        mats = new
    return mats


def direct(p, depth, t, x, y, z):
    def act(mat, v):
        a, b, c, d = mat
        return (a*v[0]+b*v[1], c*v[0]+d*v[1])

    size = 1 << depth
    mats = words(depth)
    total = 0
    for I, K in product(range(size), repeat=2):
        J = (I-p*K-t) % size
        carry, remainder = divmod(t-I+J+p*K, size)
        require(remainder == 0 and 0 <= carry <= p)
        total += test_value(carry, act(mats[I], x), act(mats[J], y), act(mats[K], z))
    return total


if __name__ == "__main__":
    upper = Fraction(6213, 250)
    lower = Fraction(2187, 88)
    require(Fraction(497, 20) < upper < lower < Fraction(4921, 198))
    require(lower/upper == Fraction(91125, 91124))
    examples = 0
    for depth, t in product(range(1, 7), range(16)):
        args = (15, depth, t, (1, 2), (-3, 1), (2, -1))
        value = direct(*args)
        require(value == recurse(*args))
        if t == 0:
            print("depth", depth, "target", t, "value", value)
        examples += 1
    print(examples, "direct column tests passed")
