"""Direct word checks of the two guard constructions in endpoint_limits.md."""

from functools import lru_cache
from itertools import product
from math import gcd
from random import Random

from check_width3_guard import require


@lru_cache(maxsize=8192)
def matrix(m, word):
    require(0 <= word < 1 << m)
    p, q, r, s = 1, 0, 0, 1
    for i in range(m):
        if (word >> i) & 1:
            p, q = r-2*p, s-2*q
        else:
            r, s = p-2*r, q-2*s
    return p, q, r, s


def norm(m, word):
    return sum(v*v for v in matrix(m, word))


def lengths(a, b):
    e = 2
    while ((1 << e)-1) % b:
        e += 2
    g = 3*e
    while b*(1 << g) < max(64*b, 10*(abs(a)+2*b), 10*(abs(a)+b)*(1 << (3*e))):
        g += 1
    return e, g


def data(rng, m, a, b, prev, initial):
    if initial:
        return (0, 0, 0), 0, 0
    q, L = 1 << m, abs(a)+2*b
    x, i = rng.randrange(q), rng.randrange(q)
    t = rng.randint(-L, L)
    j = (i-x-(a*prev+t)*pow(b, -1, q)) % q
    u = (t+b//2) % b-b//2
    k = (u-t)//b
    shifted = (i+k) % q
    require((shifted-k) % q == i)
    require(norm(m, shifted)*6**abs(k) >= norm(m, i))
    s, rem = divmod(a*prev+u+b*(x-shifted+j), q)
    require(rem == 0 and abs(s) <= L)
    return (shifted, j, x), u, s


def join(m, a, b, prefix, length, after, residue, previous, s, next_u):
    e, g = lengths(a, b)
    G, d = 1 << g, (1 << e)-1

    def good(slot, guard):
        p, y = prefix[slot], after[slot]
        new = p + (guard << length) + (y << (length+g))
        return 56**2*norm(length+g+m, new) >= norm(length, p)*norm(m, y)

    words = [residue+(i << e)+(j << (2*e)) for i, j in product((0, d), repeat=2)]
    require(all(v % b == residue and 10*(abs(a)+b)*v < G*b for v in words))
    B = next(v for v in words if good(2, v))
    diff, rem = divmod(a*previous+s-G*next_u, b)
    require(rem == 0)
    delta = B+diff
    require(10*abs(delta) <= 7*G)
    start = (max(0, -delta)+7)//8*8
    require(start+7+max(delta, 0) < G)
    V = next(v for v in range(start, start+8) if good(1, v) and good(0, v+delta))
    U = V+delta
    require(a*previous+s+b*(B-U+V) == G*next_u)
    return (U, V, B)


def combine(p, guard, y, length, g):
    return tuple(v + (r << length) + (w << (length+g)) for v, r, w in zip(p, guard, y))


def example(rng, m, a, b, rows=9, cols=4):
    e, g = lengths(a, b)
    q, G = 1 << m, 1 << g
    inv = pow(a, -1, b)
    tiles = []
    for _ in range(cols):
        column = []
        prev = 0
        for i in range(rows):
            tile = data(rng, m, a, b, prev, i < 2)
            column.append(tile)
            prev = tile[0][2]
        tiles.append(column)

    # Consecutive rows in a single digit stream. Verify the final
    # target congruence without the intermediate representation.
    row = tiles[0]
    stream = row[0][0]
    length, previous = m, 0
    for i in range(rows-1):
        residue = inv*(G*row[i+2][1]-row[i+1][2]) % b if i+2 < rows else 0
        nxt = row[i+1][0]
        guard = join(m, a, b, stream, length, nxt, residue, previous, row[i][2], row[i+1][1])
        stream = combine(stream, guard, nxt, length, g)
        length += m+g
        previous = guard[2]
    I, J, K = stream
    require(length == rows*(m+g)-g)
    require((b*(I-J)-(b+a*q*G)*K) % (1 << length) == 0)

    # Independent data columns packed into one wider matrix.
    packed = [tile[0] for tile in tiles[0]]
    length = m
    for left, right in zip(tiles, tiles[1:]):
        previous = 0
        for i in range(rows):
            residue = inv*(G*right[i+1][1]-left[i+1][2]) % b if i+1 < rows else 0
            guard = join(m, a, b, packed[i], length, right[i][0], residue,
                         previous, left[i][2], right[i][1])
            packed[i] = combine(packed[i], guard, right[i][0], length, g)
            previous = guard[2]
        length += m+g
    require(length == cols*(m+g)-g)
    prev = 0
    for i, (I, J, K) in enumerate(packed):
        require((a*prev+tiles[0][i][1]+b*(K-I+J)) % (1 << length) == 0)
        prev = K


if __name__ == "__main__":
    rng = Random(681)
    count = 0
    for a, b, m in product((-7, -5, -3, -1, 1, 3, 5, 7), (1, 3, 5, 7), (1, 2, 5, 9)):
        if gcd(a, b) == 1:
            example(rng, m, a, b)
            count += 1
    require(count == 104)
    print(count, "vertical and horizontal word examples verified")
