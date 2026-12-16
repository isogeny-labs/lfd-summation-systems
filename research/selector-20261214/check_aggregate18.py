"""Exact checks for the aggregate three-bit join and shifted correlations."""
from functools import lru_cache
from itertools import product
from math import isqrt


def require(ok):
    if not ok:
        raise ArithmeticError("aggregate join check failed")


def multiply(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


DIGITS = ((1, 0, 1, -2), (-2, 1, 0, 1))


@lru_cache(None)
def norms(n):
    return tuple(sum(t*t for t in matrix(n, x)) for x in range(1 << n))


def matrix(n, x):
    result = (1, 0, 0, 1)
    for i in range(n):
        result = multiply(DIGITS[(x >> i) & 1], result)
    return result


def det(a):
    if not a:
        return 1
    return sum((-1)**i * v * det([r[:i]+r[i+1:] for r in a[1:]])
               for i, v in enumerate(a[0]))


def frames():
    words = [matrix(3, x) for x in range(8)]
    count = 0
    least = [None]*4
    for p, t in product((1, 3, 5, 7), range(8)):
        weights = []
        for x in range(8):
            groups = {}
            for v in range(8):
                s, u = divmod(t+p*x+v, 8)
                groups.setdefault(s, set()).add(u)
            h = max(map(len, groups.values()))
            weight = abs(4-(t+p*x) % 8)
            require(len(groups) <= 2 and h-4 == weight)
            weights.append(weight)
        # For a = f tensor z, 60(a0 a3 - a1 a2) vanishes.
        gram = [[sum(w*m[i]*m[j] for w, m in zip(weights, words))
                 for j in range(4)] for i in range(4)]
        for i in range(4):
            gram[i][i] -= 30
            gram[i][3-i] += 30 if i in (0, 3) else -30
        for i in range(4):
            d = det([row[:i+1] for row in gram[:i+1]])
            require(d > 0)
            least[i] = d if least[i] is None else min(d, least[i])
        count += 1
    require(count == 32)
    print(count, "weighted frames passed, minimum leading minors", least)


def geometry():
    # A pair represents a+b*lambda with lambda=1+sqrt(17).
    def add(*terms):
        return tuple(map(sum, zip(*terms)))

    def times(k, x):
        return k*x[0], k*x[1]

    def mul(x, y):
        a, b = x
        c, d = y
        return a*c+16*b*d, a*d+b*c+2*b*d

    lam, four, r4 = (0, 1), (4, 0), (6, -1)
    plus, minus = add(four, r4), add(four, times(-1, r4))
    require(mul(lam, plus) == times(8, minus))
    require(mul(lam, lam) == add((16, 0), times(2, lam)))
    # 0 < r=(5-sqrt(17))/4 < 9/41, lambda < 41/8.
    require(169**2 < 17*41**2 and 17*8**2 < 33**2 and 17 < 25)
    require(16*(41+9) == 25*(41-9))

    def q4(x, y):
        return add(times(x*x+y*y, four), times(2*x*y, r4))

    # Five points determine every homogeneous quartic on setting y=1.
    # Check the digit formulas, completed square and product remainder.
    for x in range(-2, 3):
        y = 1
        q = q4(x, y)
        a, b = [q4(x*i+y*k, x*j+y*l) for i, j, k, l in DIGITS]
        require(add(a, b) == mul(lam, q))
        require(add(a, times(-1, b)) == times(4*(y*y-x*x), minus))
        square = add((8*x*y, 0), times(x*x+y*y, r4))
        require(mul(q, q) == add(mul(square, square),
                                  times((x*x-y*y)**2, mul(plus, minus))))
        # Q0 Q1 - 4 Q^2 = lambda/2 * (2xy+r(x^2+y^2))^2.
        require(times(2, mul(a, b)) == add(times(8, mul(q, q)),
                                             mul(lam, mul(square, square))))
    print("quadratic digit identities and norm conversions passed")


def constants():
    # The sum u_m of v_m obeys u_(m+2)=2u_(m+1)+16u_m on symmetric matrices
    # [[a,b],[b,a]], where (a,b) maps to (6a-4b,2a-4b).
    require(multiply((6, -4, 2, -4), (6, -4, 2, -4)) == (28, -8, 4, 8))
    require(2 <= 3 and 12*8 <= 3*41 and 41**2 > 2*41*8+16*8**2)
    require(2*(36*25)**2 < (80*16)**2)
    require(2*9*25**3*80*2725 < 2**25*4*30*16)
    require(41**25 < 2**(5*25+9))
    print("shift loss 80*(41/32)^b and width (25+9b/25)/n passed")


def prefixes():
    count = 0
    for m in range(11):
        size = 1 << m
        for cut in range(size+1):
            depth_sum = covered = 0
            stack = [(0, size, 0)]
            while stack:
                a, b, depth = stack.pop()
                if a < cut < b:
                    c = (a+b)//2
                    stack.extend(((a, c, depth+1), (c, b, depth+1)))
                else:
                    require(b-a == 1 << (m-depth) and a % (b-a) == 0)
                    depth_sum += depth*(b-a)
                    covered += b-a
            require(covered == size and depth_sum <= 2*size)
            count += 1
    print(count, "dyadic thresholds passed")


def examples():
    # Enclose the norms between integer multiples of 2^-20.
    groups = shifts = 0
    require(sum(norms(0)) == 2 and sum(norms(1)) == 12)
    for n in range(1, 8):
        q = 1 << n
        v = norms(n)
        if n >= 2:
            require(sum(v) == 2*sum(norms(n-1))+16*sum(norms(n-2)))
        lo = [isqrt(z << 40) for z in v]
        hi = [isqrt((z << 40)-1)+1 for z in v]
        upper = [sum(hi[j]*hi[(j+d) % q] for j in range(q)) for d in range(q)]
        lower = [sum(lo[j]*lo[(j+d) % q] for j in range(q)) for d in range(q)]
        for d, s in product(range(q), repeat=2):
            b = (max(s, 1)-1).bit_length()
            require(80*41**b*lower[(d+s) % q] >= 32**b*upper[d])
            shifts += 1

        if n > 5:
            continue
        for m in range(n+1):
            size = 1 << m
            top = norms(n-m)
            for d, s in product(range(q), range(size+1)):
                for j0 in range(0, q, size):
                    old = [(j+d) % q for j in range(j0, j0+size)]
                    new = [(i+s) % q for i in old]
                    high = [None]*size
                    for i in new:
                        high[i % size] = i//size
                    cut = (d+s) % size
                    require(len(set(high[:cut])) <= 1 and len(set(high[cut:])) <= 1)
                    require(max(top[i//size] for i in old) <= 36*min(top[i//size] for i in new))
                    u = sum(hi[j0+k]*hi[i] for k, i in enumerate(old))
                    l = sum(lo[j0+k]*lo[i] for k, i in enumerate(new))
                    require(80*41**m*l >= 32**m*u)
                    groups += 1
    print(groups, "high-word groups and", shifts, "cyclic shifts passed")


if __name__ == "__main__":
    geometry()
    constants()
    frames()
    prefixes()
    examples()
