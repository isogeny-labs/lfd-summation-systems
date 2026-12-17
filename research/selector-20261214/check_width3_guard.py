"""Projective incidence and a uniform separation bound for three-bit products."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product


def require(ok):
    if not ok:
        raise ArithmeticError("three-bit guard failed")


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**j * x * det([r[:j]+r[j+1:] for r in rows[1:]])
               for j, x in enumerate(rows[0]))


def pair(X, Y):
    a, b, c, d = X
    e, f, g, h = Y
    return (a*g-c*e, a*h+b*g-c*f-d*e, b*h-d*f)


def check():
    words = [(1, 0, 0, 1)]
    for _ in range(3):
        words = [x for a, b, c, d in words for x in
                 ((a+b, -2*b, c+d, -2*d), (-2*a, a+b, -2*c, c+d))]
    require(all(a*d-b*c == -8 for a, b, c, d in words))
    counts = Counter()
    bound = Q(0)
    for i, j, k in combinations(range(8), 3):
        A, B, C = words[i], words[j], words[k]
        rows = [pair(A, B), pair(A, C), pair(B, C)]
        syl = [v for row in rows[:2] for v in (row+(0,), (0,)+row)]
        d = det(rows)
        require(d and abs(det(syl)) == 8*abs(d) and d % 512 == 0)
        counts[abs(d)//512] += 1
        # Represent the Euclidean square by three determinant forms.
        target = (1, 0, 1)
        coeff = [Q(det(rows[:j]+[target]+rows[j+1:]), d) for j in range(3)]
        require(tuple(sum(c*v for c, v in zip(coeff, col)) for col in zip(*rows)) == target)
        a, b, c = coeff
        for r, s in product((-1, 1), repeat=2):
            # U_i+r U_j+s U_k. Overall sign is immaterial.
            norm = sum(((a*y+b*z)+r*(-a*x+c*z)+s*(-b*x-c*y))**2
                       for x, y, z in zip(A, B, C))
            bound = max(bound, norm)
    require(counts == {1: 16, 4: 22, 5: 2, 9: 8, 11: 2, 13: 4, 36: 2})
    require(bound == Q(2725, 16) < 14**2)
    print(sum(counts.values()), "triples, maximum squared signed norm", bound)


if __name__ == "__main__":
    check()
