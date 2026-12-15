"""Toy checks of the closure lemma using arbitrary units on split grids."""

from itertools import product
from random import Random


def check(m, k, p, omega, samples=None, extended=False):
    # Values of each coordinate on the split grid. The binary bits
    # of the index of a monomial encode exponents in each block.
    q = 2**k
    assert pow(omega, q, p) == 1 and pow(omega, q // 2, p) != 1
    size = q**m
    grid = list(product([pow(omega, j, p) for j in range(q)], repeat=m))
    coordinates = [
        [pow(x, 1 << b, p) for point in grid for x in [point[i]]]
        for i in range(m)
        for b in range(k)
    ]
    # The top monomial is product(x_i^(q-1)). By finite Fourier
    # inversion its coefficient is the average of f times product(x_i).
    weights = [1] * size
    for i in range(m):
        weights = [a * point[i] % p for a, point in zip(weights, grid)]

    def top(v):
        return sum(x * y for x, y in zip(v, weights)) % p

    def multiply(v, c):
        return [x * y % p for x, y in zip(v, c)]

    def closure(g):
        # Echelonize in evaluation coordinates with top functional
        # prepended. Every basis vector except pivot 0 can be multiplied.
        basis = {}
        stack = [g]
        while stack:
            v = stack.pop()
            row = [top(v)] + v
            for i, x in enumerate(row):
                if x == 0:
                    continue
                if i in basis:
                    t = x
                    for j in range(i, len(row)):
                        row[j] = (row[j] - t * basis[i][j]) % p
                else:
                    scale = pow(x, -1, p)
                    basis[i] = [a * scale % p for a in row]
                    if i != 0:
                        stack.extend(multiply(basis[i][1:], c) for c in coordinates)
                    break
        return len(basis)

    if extended:
        rng = Random(897)
        if samples is None:
            inputs = product(range(p), repeat=size)
        else:
            inputs = ([rng.randrange(p) for _ in grid] for _ in range(samples))
        counts = [0, 0, 0, 0]
        for g in inputs:
            if top(g):
                continue
            rank = closure(list(g))
            assert rank == sum(a != 0 for a in g)
            counts[
                2 * int(rank < size)
                + int(not any(top(multiply(g, c)) for c in coordinates))
            ] += 1
        print(
            "Extended",
            m,
            k,
            p,
            "[unit fast, unit delayed, nonunit fast, nonunit delayed]",
            counts,
        )
        return
    if samples is None:
        units = product(range(1, p), repeat=size)
    else:
        rng = Random(1214)
        units = ([rng.randrange(1, p) for _ in grid] for _ in range(samples))
    passed = tested = 0
    for g in units:
        tested += 1
        if top(g) or not any(top(multiply(g, c)) for c in coordinates):
            continue
        # Nonzero shifted top certifies deg(g)=mk-1 since reductions
        # never increase degree. No proper subspace is expected here.
        assert closure(list(g)) == size
        passed += 1
    assert passed > 0
    print("m,k,p:", m, k, p, "tested units:", tested, "eligible, full closure:", passed)


check(3, 1, 3, 2)
check(1, 3, 17, 2, 1700)
check(2, 2, 5, 2, 500)

# The extended test includes lower-degree and vanishing inputs.
check(3, 1, 3, 2, extended=True)
check(2, 2, 5, 2, 1500, extended=True)
