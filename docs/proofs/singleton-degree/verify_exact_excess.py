"""Exact arithmetic checks for exact-excess.md. Python 3.10+."""
from fractions import Fraction as F
from itertools import product
from math import comb


def radical_degree():
    degrees = []
    for k in range(1, 5):
        # Multiply all sign choices in formal radical variables and a constant.
        poly = {(0,)*k: 1}
        for signs in product((-1, 1), repeat=k):
            out = {}
            for key, coeff in poly.items():
                out[key] = out.get(key, 0)-coeff
                for j, sign in enumerate(signs):
                    new = tuple(x+(i == j) for i, x in enumerate(key))
                    out[new] = out.get(new, 0)+coeff*sign
            poly = {key: val for key, val in out.items() if val}
        assert poly[(0,)*k] == 1
        assert all(all(n % 2 == 0 for n in key) for key in poly)
        assert max(map(sum, poly)) == 2**k
        assert len(poly) <= comb(k+2**(k-1), k)
        degrees.append(3*max(map(sum, poly))//2)
    print("polynomial degree bounds", *degrees)


def exponents():
    cases = 0
    for a in (F(54), F(109, 2), F(100), F(300)):
        p = 1/a
        assert 1-2*p/(1-p) >= F(51, 53)
        assert 2-a+1+p < 0
        assert a-(a-1)*(a-2) <= -2702
        for nu in (a, a+F(1, 10), a*2, a**2):
            lower_power = a-(1-p*nu)*(1+a)
            assert lower_power == (1+p)*nu-1
            assert 0 < 1/lower_power <= p
            for y in (F(0), F(1, 2), F(7)):
                # Q' = Q^(a-1+y), u^(-1/p) comparable to Q^y.
                tail = (a-1+y)*(2-a)+a+y*(1+p)
                assert tail <= a-(a-1)*(a-2)
                cases += 1
    print("tail and dimension examples", cases)


def offsets():
    # A grid of M equally spaced first shifts maps to a uniform grid
    # modulo one under a coprime integer multiplier m.
    cases = 0
    for size in (17, 31, 61):
        for m in range(1, size):
            residues = sorted((m*j) % size for j in range(size))
            assert residues == list(range(size))
            for width in (1, 2, size//3):
                hits = sum((r-7) % size < width for r in residues)
                assert F(hits, size) == F(width, size)
                cases += 1
    print("finite uniform offset examples", cases)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    radical_degree()
    exponents()
    offsets()
