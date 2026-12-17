"""Check the entropy bound by direct finite transfer on small alphabets."""
from itertools import product
from math import isqrt

from check_row_products import data


def case(m, k, multiplier, sign):
    q = 1 << m
    # Integer correlation with exact Gram representation.
    v = data(m)[0]
    w = [isqrt(10000*x) for x in v]
    corr = [sum(w[i]*w[(i+t) % q] for i in range(q)) for t in range(q)]
    t2 = sum(v[x]*v[y]*corr[x-y]**2 for x, y in product(range(q), repeat=2))

    def perron(vec):
        return [sum(v[y]*corr[x-y]*vec[y] for y in range(q)) for x in range(q)]

    vec = [1]*q
    for _ in range(8):
        vec = perron(vec)
    low = min(y//x for x, y in zip(vec, perron(vec)))
    # State holds X_(i-k-1) through X_(i-1). The shift uses only the oldest.
    table = {}
    for past in product(range(q), repeat=k+1):
        shift = multiplier*past[0] % q
        table[past] = [(past[1:]+(x,), v[x]*corr[(x+sign*past[-1]+shift) % q])
                       for x in range(q)]

    def step(z):
        return {p: sum(weight*z[child] for child, weight in row)
                for p, row in table.items()}

    z = dict.fromkeys(table, 1)
    for _ in range(18):
        z = step(z)
    upper = max((value+z[p]-1)//z[p] for p, value in step(z).items())
    assert upper**(2*k+1) <= low**(2*k-1)*t2
    return q*len(table)


if __name__ == '__main__':
    tests = [case(m, k, multiplier, sign)
             for m, k in [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2)]
             for multiplier in range(1 << m) for sign in (-1, 1)]
    print(len(tests), "finite transfers,", sum(tests), "transitions")
