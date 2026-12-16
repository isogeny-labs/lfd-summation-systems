"""Independent finite tests for the collision comparison and its constants."""

from functools import lru_cache
from itertools import product, combinations_with_replacement
from math import comb

from check_row_products import SCALE, correlation, data, matrices, require


def hexagon(x, y):
    return max(abs(x), abs(y), abs(x-y))


def constants():
    rays = {(1, 0), (0, 1), (1, 1)}
    for a, b, c, d in matrices(4):
        rays.update(((b, -a), (d, -c), (b-d, c-a)))
    gaps = [sum(hexagon(a*x+b*y, c*x+d*y) for a, b, c, d in matrices(4))
            - 84*hexagon(x, y) for x, y in rays]
    require(min(gaps) == 0)
    require(412311**2 > 17*10**10 and 42*100000 > 8*512311)
    require(512311**2*46485*100 < 247**2*2000*10**10)
    require(8*36**4*10**9 < 2**63 and 8*36**4*10**18 < 2**127)
    require(3*comb(51, 4) == 749700)
    print(len(rays), "hexagon break vectors, arithmetic bounds passed")


def digit_check(m):
    # Compare the carry recurrence with the direct correlation sum,
    # keeping leading zero bits and both integer roundings of W.
    paths = [(2, (0,)*4)]
    for bit in range(m):
        paths = [(t//2, tuple(x+(d << bit) for x, d in zip(words, digits)))
                 for s, words in paths for digits in product(range(2), repeat=4)
                 if (t := s+sum(digits)) % 2 == 0]
    require(len(paths) == 8**m)
    for s, words in paths:
        require(1 <= s <= 3 and 2+sum(words) == s*(1 << m))
    for upper in (False, True):
        w = data(m)[1+upper]
        require(sum(w[i]*w[j]*w[k]*w[l] for _, (i, j, k, l) in paths)
                == sum(x*x for x in correlation(m, upper)))
    return len(paths)


def mesh():
    m = 12
    rays = [(m, i) for i in range(-m, m)] + [(-i, m) for i in range(-m, m)]
    pairs = list(zip(rays, rays[1:]+[(-m, m)]))
    counts = []
    for x, y in rays:
        slots = []
        for p, q in ((x, x-2*y), (y-2*x, y)):
            # Search all projective intervals by determinants.
            candidates = []
            for (a, b), (c, d) in pairs:
                require(a*d-b*c == m)
                u, v = p*d-q*c, a*q-b*p
                if u*v >= 0 and u:
                    candidates.append((abs(u), abs(v)))
            require(len(candidates) == 1)
            u, v = candidates[0]
            require(0 < u+v <= 3*m)
            slots.append(1+int(v != 0))
        counts.append(slots)
    # Even bit sums occur at carry 2, odd sums at carries 1 and 3.
    total = 0
    for row in combinations_with_replacement(counts, 4):
        even, odd = 1, 0
        for a, b in row:
            even, odd = even*a+odd*b, odd*a+even*b
        total += even+2*odd
    require(total == 35946805)
    print(total, "nonzero interpolation terms")


@lru_cache(None)
def energies(m, u, upper):
    q = 1 << m
    v = data(m)[0]
    C = correlation(m, upper)
    b = [a*a+c*c for _, a, _, c in matrices(m)]

    def all_shifts(weights):
        f = [sum(weights[x]*weights[(d+u*x) % q] for x in range(q)) for d in range(q)]
        return [sum(f[d]*C[d-t]**2 for d in range(q)) for t in range(q)]

    E, F = all_shifts(v), all_shifts(b)
    require(sum(E) == sum(v)**2*sum(c*c for c in C))
    require(max(F) == F[0] <= E[0] <= max(E) <= 4*F[0])
    for t in range(q):
        require(E[t] == sum(F[(t+j-u*i) % q] for i, j in product(range(2), repeat=2)))
    return max(E)


def check():
    constants()
    mesh()
    print(sum(digit_check(m) for m in range(1, 6)), "four-word carry paths")
    count = 0
    for m, n in product(range(1, 4), repeat=2):
        for u in range(1, 1 << (m+n), 2):
            long = energies(m+n, u, True)
            short = energies(m, u % (1 << m), False)*energies(n, u % (1 << n), False)
            require(long*SCALE**4 <= short)
            count += 1
    print(count, "two-width energy bounds and all constituent shift tests")


if __name__ == "__main__":
    check()
