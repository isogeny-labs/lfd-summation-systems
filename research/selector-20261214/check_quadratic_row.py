"""Exact binary forms and cone splits for the joint column comparison."""


def row_forms():
    # Right multiplication of a row (u,v) by A_x, then by 17 J.
    rows = [((1, 0), (0, 1))]
    for _ in range(3):
        rows = [branch for (a, b), (c, d) in rows
                for branch in (((a+c, b+d), (-2*c, -2*d)),
                               ((-2*a, -2*b), (a+c, b+d)))]
    return [((16*(a+c), 16*(b+d)), (10*(a-c), 10*(b-d)))
            for (a, b), (c, d) in rows]


def mul(x, y):
    # Binary forms in increasing powers of the second coordinate.
    z = [0]*(len(x)+len(y)-1)
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            z[i+j] += a*b
    return z


def sub(x, y):
    return [a-b for a, b in zip(x, y)]


def certify(poly, a, b, depth=0):
    # Bernstein coefficients on the cone with boundary rays a,b.
    p = [0]*5
    for i, c in enumerate(poly):
        v = [c]
        for j in range(4):
            k = int(j < i)
            v = mul(v, [a[k], b[k]])
        for j in range(5):
            p[j] += v[j]
    if min(p) > 0:
        return 1
    if depth >= 20 or p[0] <= 0 or p[-1] <= 0:
        raise ArithmeticError("inconclusive directional bound")
    mid = (a[0]+b[0], a[1]+b[1])
    return certify(poly, a, mid, depth+1) + certify(poly, mid, b, depth+1)
