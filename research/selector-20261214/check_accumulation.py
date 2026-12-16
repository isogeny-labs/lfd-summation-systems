"""Integer tests for the two-window bound and rational row joins."""
from fractions import Fraction as F
from math import gcd
from random import Random

from check_fine_constants import log_interval
from check_row_products import data, matrices, require
from check_three_windows import convolution


def constants():
    base = F("24.8059")
    H = 165*F("6.655")**6
    require(F("4.839")**6 * F("18146.362") < base**6)
    require(3**3*192*H**2 < 2**60)
    require(512 < 32**2)
    for u in (F(1, 6), F(1)):
        require((1+12*u)*(1+6/u) <= 121)
    for threshold, m in (("24.812", 14104), ("24.8166", 8040),
                         ("24.8138", 10888), ("24.8175", 7416)):
        require(m % 8 == 0)
        require(4*m*log_interval(F(threshold)/base)[0] > 20*log_interval(F(2))[1])
    for x, y in (("24.8166", "24.812"), ("24.8175", "24.8138")):
        require(F(x)**2 > F(y)*F("24.8212"))
    print("height thresholds passed")


def energy(v):
    # Unnormalized Fourier transform. Parseval on the triple convolution.
    return len(v)*sum(x*x for x in convolution(convolution(v, v), v))


def geometry():
    offsets = vectors = 0
    for m in range(1, 6):
        q = 1 << m
        v = data(m)[0]
        ref = energy(v)
        for u in range(1, q*q, 2):
            box = [(x, y) for x in range(1-3*q, 3*q)
                   for z in [(u*x) % (q*q)]
                   for y in range(z-((z+3*q-1)//(q*q))*q*q, 3*q, q*q)]
            require(all(abs(y) < 3*q and (u*x-y) % (q*q) == 0 for x, y in box))
            h = min(max(abs(x), abs(y)) for x, y in box if x or y)
            require(h <= q and 32*h >= q and len(box) <= 192)
            vectors += len(box)
            for D in (0, 1, q-1):
                push = [0]*q
                for x in range(q):
                    push[((u*x+D)//q) % q] += v[x]
                require(energy(push) <= len(box)*ref)
                offsets += 1
    print(vectors, "lattice points,", offsets, "pushforward energies")


def windows():
    rng = Random(6083)
    for _ in range(10000):
        m, l = rng.randrange(1, 12), rng.randrange(12)
        q, low = 1 << m, 1 << l
        n = low*q*q
        X, Y = rng.randrange(n), rng.randrange(n)
        u = 2*rng.randrange(n)+1

        def high(x):
            D = u*(x % low)//low
            A, P = (x//low) % q, x//(q*low)
            return u*P+(u*A+D)//q

        actual = (u*(X-Y) % n)//(low*q)
        for e in (0, 1):
            require((actual+e-high(X)+high(Y)) % q in (0, 1, q-1))
    print("20000 high-window checks")


def guards():
    def image(matrix, x, y):
        a, b, c, d = matrix
        return a*x+b*y, c*x+d*y

    def zeros(t, x, y):
        z = (-2)**t
        return x, z*y+(1-z)//3*x

    count = 0
    directions = ((1, 0), (0, 1), (1, 1), (1, -1),
                  (3, 1), (-1, 3), (2, -1), (7, 4))
    for D in range(1, 2048, 2):
        e = D.bit_length()
        P, M = matrices(e)[0], matrices(e)[D]
        a, b, c, d = M
        require(abs(b*(-2)**e) >= 2**e)
        require(abs((-2)**e * (3*(-a+3*c)-b+3*d)) >= 2**e)
        t = 2*e+8
        for x, y in ((1, 0), (0, 1)):
            X, Y = zeros(t, x, y)
            require((3*X, 3*Y) == (3*x, (-2)**t*(-x+3*y)+x))
        if D > 63:
            continue
        for r in range(D):
            for x, y in directions:
                z = image(matrices(e)[r], x, y)
                candidates = [zeros(8, *image(S, *zeros(t, *image(R, *z))))
                              for R in (P, M) for S in (P, M)]
                for i, j in directions:
                    best = max((i*X+j*Y)**2 for X, Y in candidates)
                    require(28**2*best >= (i*i+j*j)*(x*x+y*y))
                    count += 1
    require(count == 65536)
    print(count, "four-choice guard comparisons")


def joins():
    rng = Random(681)
    count = 0
    for A, B, D in ((1, -1, 1), (5, -5, 3), (-3, 5, 15),
                    (5, 3, 45), (21, -25, 225), (77, 9, 315)):
        require(gcd(A, B, D) == 1)
        for m in range(1, 7):
            q = 1 << m
            for _ in range(100):
                words = []
                y = 0
                for i in range(6):
                    x, I = rng.randrange(q), rng.randrange(q)
                    J = (I-(A*x+B*y)*pow(D, -1, q)) % q
                    s, rem = divmod(A*x+B*y-D*(I-J), q)
                    require(rem == 0)
                    words.append((x, I, J, s))
                    y = x
                guards = [0] + [(-x*pow(q, -1, D)) % D for x, *_ in words[:-1]]
                X = Iall = Jall = 0
                G = 1 << 20
                for i, (x, I, J, s) in enumerate(words):
                    if i+1 < len(words):
                        diff, rem = divmod(s+A*guards[i+1]+B*guards[i], D)
                        require(rem == 0 and 2*abs(diff) <= G)
                        x += q*guards[i+1]
                        I += q*max(diff, 0)
                        J += q*max(-diff, 0)
                    X += x*(q*G)**i
                    Iall += I*(q*G)**i
                    Jall += J*(q*G)**i
                require(((A+q*G*B)*X-D*(Iall-Jall)) % (q*(q*G)**5) == 0)
                count += 1
    print(count, "row joins at target zero")


if __name__ == "__main__":
    constants()
    geometry()
    windows()
    guards()
    joins()
