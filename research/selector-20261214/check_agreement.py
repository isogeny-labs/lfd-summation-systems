"""Small exact examples for finite agreement with a rational multiplier."""
from itertools import product

from check_row_products import SCALE, correlation, data, require
from check_shifted_cycles import multiply, trace


def example(c, k, a, b):
    q, size = 1 << c, 1 << (k*c)
    # The upper bits of the multiplier can vary at the first untested digit.
    u = a * pow(b, -1, size) % size
    r = (1 + q*u) % size
    require((1 + q*(u + size//q)) % size == r)
    require((1 + q*(u + size//(2*q))) % size != r)
    mass = sum(v*correlation(k*c, True)[r*x % size]
               for x, v in enumerate(data(k*c)[0]))

    # Direct path comparison with zero initial carry and exact exit carries.
    v, low, _ = data(c)
    weights = {(0, 0): 1}
    limit = abs(a) + 2*b
    for _ in range(k):
        new = {}
        for (y, s), value in weights.items():
            for x, i in product(range(q), repeat=2):
                z = a*y+s+b*(x-i)
                j = -z*pow(b, -1, q) % q
                target = (z+b*j)//q
                require(q*target == z+b*j and abs(target) <= limit)
                state = x, target
                new[state] = new.get(state, 0) + value*v[x]*low[i]*low[j]
        weights = new
    require(mass*SCALE**(2*k-2) <= sum(weights.values()))

    # Drop the carry link. Enumerate the distinct residue shifts directly.
    corr = correlation(c, False)
    matrices = [[[v[x]*corr[(x+u*y+t) % q] for x in range(q)]
                 for y in range(q)] for t in range(q)]
    peak = cycle = 0
    for shifts in product(range(q), repeat=k):
        mat = matrices[shifts[0]]
        for t in shifts[1:]:
            mat = multiply(mat, matrices[t])
        peak = max(peak, sum(mat[0]))
        cycle = max(cycle, trace(mat))
    require(sum(weights.values()) <= (2*limit+1)**(k-1)*peak)
    require(peak*min(corr) <= cycle*max(corr))
    return q**k


if __name__ == '__main__':
    tests = [example(c, k, a, b)
             for c, k in [(2, 2), (2, 3), (2, 4), (3, 2), (3, 3)]
             for a, b in [(1, 1), (-1, 1), (3, 1), (1, 3), (-5, 3)]]
    print(len(tests), "agreement examples,", sum(tests), "shift products")
