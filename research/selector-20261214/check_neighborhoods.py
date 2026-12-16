"""Exact one-row and numerical inequalities used in neighborhoods.md."""

from fractions import Fraction
from check_minimizer import products, weights, cyclic_correlation


def require(test):
    if not test:
        raise ArithmeticError("neighborhood certificate failed")


def row_bound(n=128):
    # Even PL interpolation. The returned value is n times the interpolant.
    rays = [(n, i) for i in range(-n, n)] + [(-i, n) for i in range(-n, n)]

    def evaluate(x, y):
        if x+y < 0 or (x+y == 0 and x < 0):
            x, y = -x, -y
        r = max(x, y)
        pos = r+y if x > y else 3*r-x
        j, v = divmod(pos*n, r)
        return (r-v)*f[j] + v*f[(j+1) % (4*n)]

    def transfer(x, y):
        return evaluate(x+y, -2*y) + evaluate(-2*x, x+y)

    scale = 10**12
    f = [scale]*len(rays)
    for _ in range(48):
        new = [transfer(*p) for p in rays]
        top = max(new)
        f = [scale*t//top for t in new]
    require(4*min(f) >= scale and max(f) <= scale)
    for x, y in rays:
        for p in ((x, y), (2*x+y, -y), (-x, x+2*y)):
            require(100*transfer(*p) <= 311*evaluate(*p))
    print("row transfer <= 311/100 on", 3*len(rays), "refined rays (with repeats)")


def constants():
    require(Fraction(311, 100)**2 * Fraction(41, 8) < Fraction(248, 5))
    require(Fraction(2001, 2000)*Fraction(248, 5)/2 <
            Fraction(127, 128)*Fraction(2507, 100))
    require(2*127**96 < 128**96)
    require(2507**256 > 2*2500**256)
    require(32*96*92*65536 < 2**35 and 9216 == 36*256)
    require(50**5 < 330*2**20)
    # (1-1/12500)^12500 < 3/8 by the binomial theorem on its inverse.
    require(sum(Fraction(1, d) for d in (1, 1, 2, 6, 24))
            * Fraction(12496, 12500)**4 > Fraction(8, 3))
    require(2000*3**8 < 8**8)
    ell = 50_000
    require(16*(4*ell+1)*(2*ell+1)*2**10 < 2**(2*ell))
    require(2**30 >= 2*52*96*2*ell)
    print("growth, convolution, and block constants passed")


def examples():
    for n in range(1, 10):
        N = 1 << n
        c = [1]
        for j in range(n):
            pad = [0]*(1 << j)
            c = [a-2*b+d for a,b,d in zip(c+pad+pad, pad+c+pad, pad+pad+c)]
        b = [y*y+w*w for x,y,z,w in products(n)]
        for i, (x,y,z,w) in enumerate(products(n)):
            require(b[(i+1) % N] == x*x+z*z)
            require(b[i] == (c[i-1]**2 if i else 0) + c[N+i-1]**2)
    u, v = weights(5, "entry")
    corr = cyclic_correlation(u)
    perm = [i ^ 16 if i % 16 in (2, 14) else i for i in range(32)]
    require(all((perm[i] - perm[j]) % (1 << k) == 0
                for k in range(6) for i in range(32)
                for j in range(i % (1 << k), 32, 1 << k)))

    def score(indices):
        return sum(v[i]*corr[j] for i, j in enumerate(indices))

    require((score(range(32)), score(perm)) == (144999424, 145004800))
    scores = []
    for n in (10, 12):
        u, v = weights(n, "entry")
        corr = cyclic_correlation(u)
        scores.append(sum(x*corr[3*i % len(v)] for i, x in enumerate(v)))
    require(scores == [1336338261002240, 834434366978025856])
    require(scores[1] > 624*scores[0])
    print("column identity through depth 9, tree and growth reversals passed")


if __name__ == "__main__":
    row_bound()
    constants()
    examples()
