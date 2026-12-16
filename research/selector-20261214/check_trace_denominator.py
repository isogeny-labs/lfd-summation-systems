"""Exact denominator certificates for the change-count Cauchy lower tests."""
from fractions import Fraction
from itertools import product

BITS = (0, 1)
DIGITS = (((1, 0), (1, -2)), ((-2, 1), (0, 1)))
I = range(4)
IDENTITY = tuple(tuple(int(i == j) for j in I) for i in I)
DIGIT_PAIRS = {
    (i, j): tuple(tuple(DIGITS[i][k // 2][l // 2] * DIGITS[j][k % 2][l % 2]
                        for l in I) for k in I)
    for i, j in product(BITS, repeat=2)
}
INITIAL = (0, 0, 0)
UNIT = 10**9
WEIGHTS = (85, 96, 90, 94)


def require(ok):
    if not ok:
        raise ArithmeticError("denominator certificate failed")


def det(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    return sum((-1)**i * a * det([row[:i] + row[i + 1:] for row in matrix[1:]])
               for i, a in enumerate(matrix[0]))


def require_positive(matrix):
    require(all(matrix[i][j] == matrix[j][i] for i in I for j in I))
    for k in range(1, 5):
        require(det([row[:k] for row in matrix[:k]]) > 0)


def branch(weights, state, i, j):
    carry, previous, history = state
    new_carry, digit = divmod(carry + i - j, 2)
    change = digit ^ previous
    new_history = (2 * history + change) % len(weights)
    return (new_carry, digit, new_history), (weights[history] if change else UNIT)


def step(weights, table, state):
    result = [[0] * 4 for _ in I]
    for (i, j), h in DIGIT_PAIRS.items():
        child, w = branch(weights, state, i, j)
        f = table[child]
        for p, t in product(I, repeat=2):
            result[p][t] += w * sum(h[k][p] * f[k][l] * h[l][t]
                                        for k in I for l in I)
    return result


def word_v(x, width):
    a, b, c, d = 1, 0, 0, 1
    for k in range(width):
        if (x >> k) & 1:
            a, b = c - 2*a, d - 2*b
        else:
            c, d = a - 2*c, b - 2*d
    return a*a + b*b + c*c + d*d


def direct(weights, width):
    # The previous digit and all prior changes at the low end are zero.
    q = 1 << width
    v = [word_v(x, width) for x in range(q)]
    total = 0
    for d in range(q):
        changes = d ^ (2 * d)
        f = 1
        for k in range(width):
            previous = sum(((changes >> (k - j - 1)) & 1) << j
                           for j in range(min(k, len(weights).bit_length() - 1)))
            f *= weights[previous] if (changes >> k) & 1 else UNIT
        total += f * sum(v[x] * v[(x - d) % q] for x in range(q))
    return total


def rounded(w, r):
    # The least integer z with z/UNIT >= (w/100)^r.
    a, b = r.numerator, r.denominator
    target = UNIT**b*w**a
    lo, hi = 0, UNIT
    while hi-lo > 1:
        mid = (lo+hi)//2
        if 100**a*mid**b >= target:
            hi = mid
        else:
            lo = mid
    require(100**a*(hi-1)**b < target <= 100**a*hi**b)
    return hi


def verify(r, bound):
    weights = tuple(rounded(w, r) for w in WEIGHTS)
    cap = bound*UNIT
    require(cap.denominator == 1)
    table = {s: IDENTITY for s in product((-1, 0), BITS, range(len(weights)))}
    for k in range(48):
        if k <= 6:
            require(sum(table[INITIAL][i][i] for i in I) == direct(weights, k))
        table = {s: step(weights, table, s) for s in table}
    for s, f in table.items():
        require_positive(f)
        g = step(weights, table, s)
        require_positive([[int(cap)*f[i][j]-g[i][j] for j in I] for i in I])
    print("power", r, "weights", weights, len(table), "states, scaled cap", cap)


def check():
    verify(Fraction(2), Fraction('24.2134'))
    verify(Fraction(101, 50), Fraction('24.1946'))
    target = Fraction(31029, 1250)
    numerator = Fraction('122.15')
    V = Fraction('5.12311')
    require((V-1)**2 > 17)
    require(numerator**2 > Fraction('24.2134')*Fraction('24.82364')**2)
    require((numerator/target)**101 > V*Fraction('24.1946')**50)
    ratio = Fraction('25.07')/target
    require(Fraction('4.123')**2 < 17)
    require(ratio**198 * Fraction('25.07')**2 >
            (Fraction('49.6')/Fraction('5.123'))**2 * Fraction('46.485'))
    require(4*ratio**26 > V)
    m = 144
    S = 10**10
    require(4*16*(4*m)**2*S < 2**63)
    peak = (200*4*16*(4*m)**2+12215*(2*m)**2)*S
    require(peak//(2**27)+4 < 2**39 and 12*(2**39)**3 < 2**127)
    print("exact rate and arithmetic comparisons passed")


if __name__ == '__main__':
    check()
