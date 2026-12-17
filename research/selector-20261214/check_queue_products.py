"""Rational bounds for the two signed queue products. See signed_queue.md."""
from fractions import Fraction as Q
from math import isqrt
from itertools import product
from functools import lru_cache

S = 10**7
J = (1, -1, 1, -1, 1, -1, 1, -1, 1, 1, -1, 1)
N = len(J)
F0 = (
    (10001476, 891321, 11431, -83481, -38319, -9423, -40320, -31156, -120885, 2450, 14211, -64921),
    (894996, 5064992, 2917309, 919789, -988005, 690523, -236535, 199785, -26501, -6296, 112478, -116567),
    (-23568, 2852757, -5191403, 5168226, -2442423, -1374632, -1316959, -746616, 142716, 129773, -202985, 789115),
    (-71922, 749720, 5019181, 1168730, 3947833, -4330396, -3090898, 1838352, 716978, 207442, 477674, 73204),
    (111, 896883, 2491307, -3614563, 814147, -3735342, 2314782, -2793822, 1850907, -82650, 445996, 1287100),
    (-75473, 1165721, -1236642, -40469, -2252490, 2479931, 753427, 116435, 637949, -389611, 227723, -677737),
    (-60750, -152262, -1185416, -1999053, -3104742, -1625599, -185542, -34300, 6059712, 945528, -3139946, -1257332),
    (-2795, -1551, 333971, 2026441, 856776, 3364989, -340268, -2845140, -1044331, 335731, 2215324, 1390673),
    (-32212, 3080, 342101, 672242, -2036484, 1484737, 3942899, -3636996, -956758, 4446779, -519586, 624507),
    (217162, 35117, 1, -584555, -293282, 866907, -2559006, -919888, -3121493, 5738717, 275718, -3210262),
    (-9197, 55265, -483007, -8787, 1597698, -1043434, 170714, -2835054, -1495900, 576866, 2047558, 1516491),
    (-203973, -76343, 31558, 178793, -210264, -1135482, 645545, 2596286, -2190091, 2573648, -1510374, 2002570),
)
F1 = tuple(tuple(x*a*b for x,b in zip(row,J)) for row,a in zip(F0,J))
F = F0, F1
I = tuple(tuple(int(i == j) for j in range(N)) for i in range(N))


def require(test):
    if not test:
        raise ArithmeticError("queue check failed")


def mul(a, b):
    columns = tuple(zip(*b))
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in columns) for row in a)


def norm(v, scale):
    # Round up to a multiple of 10^(-6), even at equality.
    return Q(1 + isqrt(10**12 * sum(x*x for x in v))//scale, 10**6)


def schur(g):
    a = g[0][0]
    require(a > 0)
    x = norm(g[0][1:], a)
    y = norm((row[0] for row in g[1:]), a)
    e = norm((a*v-row[0]*u for row in g[1:]
              for v,u in zip(row[1:],g[0][1:])), a*a)
    return x, y, e


def products():
    require(all(len(row) == N for f in F for row in f) and len(F0) == N)
    require(mul(F0,F1) != mul(F1,F0))
    Y, X = Q(25,100), Q(26,100)
    bounds = {4: Q(8,10), 8: Q(163,1000), 11: Q(52,1000)}
    initial = {8: Q(144,1000), 9: Q(99,1000), 10: Q(68,1000), 11: Q(46,1000)}
    counts = [0]*12

    def visit(g, depth):
        x,y,e = schur(g)
        counts[depth] += 1
        require(x < X and y < Y)
        if depth in bounds:
            require(e < bounds[depth]*(1-Y*x)**2)
        if depth in initial:
            require(e < initial[depth])
        if depth == 11:
            require(y+Y*e/(1-Y*x) < Y and x+X*e/(1-X*y) < X)
        else:
            for f in F:
                visit(mul(g,f),depth+1)

    visit(I,0)
    require(counts == [1 << i for i in range(12)])
    require(11*initial[8]**2 < (1-X*Y-Q(457,1000))**2)
    print(sum(counts), "word products including the identity")


@lru_cache(None)
def word(bits):
    return mul(F[bits[0]], word(bits[1:])) if bits else I


def twists():
    # Compare coefficients of arbitrary H in the two traces, branch by branch.
    count = 0
    for d in range(5):
        for inputs in product((0,1), repeat=d):
            for m in range(5):
                for rest in product((0,1), repeat=m):
                    for eps in (0,1):
                        signs = J if eps else (1,)*N
                        child = word(rest+tuple(k^eps for k in inputs))
                        lhs = tuple(tuple(x*t for x,t in zip(row,signs)) for row in child)
                        rhs = mul(tuple(tuple(x*t for x,t in zip(row,signs))
                                        for row in word(rest)), word(inputs))
                        require(lhs == rhs)
                        count += 1
    require(count == 1922)
    print(count, "coefficient identities for the two twists")


def carries():
    count = 0
    for c in range(1,9):
        n = 1 << c
        for eps in (0,1):
            r = 1 + (2*eps-1)*n
            require(-eps-eps*(n-1)+eps*n == 0)
            for t,s,i,k in product(range(n),(-1,0,1),(0,1),(0,1)):
                target = s-t+eps*n
                original = (target+i+k)%2
                j = 1-original
                v,rem = divmod(s+1+k-(t%2)-i-j,2)
                u = t//2+(k^eps)*(n//2)
                require(not rem and -1 <= v <= 1 and 0 <= u < n)
                require(2*(v-u+eps*n) == target-i+original+r*k)
                count += 1
    require(count == 12240)
    print(count, "signed carry branches")


if __name__ == "__main__":
    products()
    twists()
    carries()
