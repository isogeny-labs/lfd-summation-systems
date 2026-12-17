"""Exact small-word checks of the two-borrow comparison and tensor fold."""

from itertools import product
from math import isqrt


WEIGHTS = ((89, 95), (85, 96, 90, 94))
SCALE = 10**6
ID = (1, 0, 0, 1)
A = ((1, 0, 1, -2), (-2, 1, 0, 1))


def require(ok):
    if not ok:
        raise ArithmeticError("dual fold mismatch")


def flip(M):
    return M[2:] + M[:2]


def mult(M, N):
    a, b, c, d = M
    e, f, g, h = N
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def norm2(M):
    return sum(i*i for i in M)


def words(n):
    out = [ID]
    for _ in range(n):
        out = [mult(M, B) for M in out for B in A]
    return out


def weight(z, n, w, last, h):
    # The integer of changes, low first. The register starts with the
    # most recent prior change in its low bit.
    mask = len(w)-1
    changes = z ^ (2*z + last)
    prior = sum(((h >> j) & 1) << (mask.bit_length()-1-j)
                for j in range(mask.bit_length()))
    history = prior + len(w)*changes
    result = 1
    for j in range(n):
        bits = (history >> j) & mask
        index = sum(((bits >> i) & 1) << (mask.bit_length()-1-i)
                    for i in range(mask.bit_length()))
        result *= w[index] if (changes >> j) & 1 else 100
    return result


def direct(V, W, F):
    q = len(F)
    low = high = den = 0
    for d, f in enumerate(F):
        t = sum(V[i]*V[i-d] for i in range(q))
        den += t*f*f
        low += t*f*sum(W[i][0]*W[i-d][0] for i in range(q))
        high += t*f*sum(W[i][1]*W[i-d][1] for i in range(q))
    return den, low, high


def pairs(a, d):
    for x in range(2):
        y = (d-x-a) % 2
        carry = (x+y+a)//2
        yield x, y, carry ^ d


def folded(n, w, last, h, W, linear):
    # Adding x and the bitwise complement of y with incoming carry 1
    # represents x-y. Use the same construction for i-j in the numerator.
    start = flip(ID) if last else ID
    bounds = {norm2(M): b for M, b in W}
    total = [0, 0]

    def visit(m, a, b, r, X, Y, I, J, f):
        if not m:
            t = f*norm2(X)*norm2(Y)
            if linear:
                u, v = bounds[norm2(I)], bounds[norm2(J)]
                for j in range(2):
                    total[j] += t*u[j]*v[j]
            else:
                total[0] += t
            return
        for d in range(2):
            g = w[r] if d else 100
            next_r = (2*r+d) % len(w)
            def step(x, M):
                T = mult(A[x], M)
                return flip(T) if d else T
            for x, y, aa in pairs(a, d):
                XX, YY = step(x, X), step(y, Y)
                if linear:
                    for i, j, bb in pairs(b, d):
                        visit(m-1, aa, bb, next_r, XX, YY, step(i, I), step(j, J), f*g)
                else:
                    visit(m-1, aa, 0, next_r, XX, YY, I, J, f*g*g)

    visit(n, 1-last, 1-last, h, start, start, start, start, 1)
    return total if linear else total[0]


def expand(Q):
    a, b, c, d, e, f = Q
    return ((a,b,b,c), (b,d,c,e), (b,c,d,e), (c,e,e,f))


def reverse(Q):
    a, b, c, d, e, f = Q
    return f, e, c, d, b, a


def image(M, z):
    a, b, c, d = M
    x, y = z
    return a*x+b*y, c*x+d*y


def value(Q, X, Y):
    a, b, c, d, e, f = Q
    x, y = X
    z, t = Y
    return (a*x*x*z*z + 2*b*x*z*(x*t+y*z) + 4*c*x*y*z*t
            + d*((x*t)**2+(y*z)**2) + 2*e*y*t*(x*t+y*z) + f*y*y*t*t)


def branch_check():
    # Independently enumerate allowed physical digits, starting in either
    # orientation, and compare carries and both pairs of unfolded columns.
    vectors = ((2,-3), (4,1), (1,7), (-3,2))
    def orient(z, bit):
        return z[::-1] if bit else z
    count = 0
    for a, b, last in product(range(2), repeat=3):
        direct = set()
        for digits in product(range(2), repeat=4):
            x, y, i, j = digits
            aa, d = divmod(a+x+y, 2)
            bb, e = divmod(b+i+j, 2)
            if d != e:
                continue
            cols = tuple(orient(image(A[z], v), d) for z,v in zip(digits,vectors))
            direct.add((d ^ last, aa ^ d, bb ^ d, cols))
        folded = set()
        for d in range(2):
            for x, y, aa in pairs(a ^ last, d):
                for i, j, bb in pairs(b ^ last, d):
                    cols = tuple(orient(image(A[z], orient(v,last)), d)
                                 for z,v in zip((x,y,i,j),vectors))
                    folded.add((d, aa, bb, cols))
        require(len(direct) == 8 and direct == folded)
        count += len(direct)
    return count


def packed_push(Q, mixed, one):
    # These six formulas mirror the C++ code. Test them below against
    # direct 4-by-4 tensor congruences on a basis.
    a, b, c, d, e, f = reverse(Q) if one else Q
    u, v, w = a+2*b+d, b+2*c+e, d+2*e+f
    if mixed:
        return (8*u, -2*(u+v)-8*(b+d), 8*(b+d+c+e), u+2*v+w+16*d,
                -2*(v+w)-8*(d+e), 8*w)
    out = (u+2*v+w, -2*(v+w), 4*(c+2*e+f), 4*w, -8*(e+f), 16*f)
    return reverse(out) if one else out


def tensor_check():
    # Compare all paired pullbacks to direct column evaluations.
    # The two children share a tensor when the input bits are exchanged.
    tests = 0
    rays = ((1,0), (0,1), (1,-2), (3,1), (-2,5))
    for a, d, Q in product(range(2), range(2), [(7,-3,5,11,-13,17)] +
                           [tuple(int(i == j) for i in range(6)) for j in range(6)]):
        mat = expand(reverse(Q) if d else Q)
        branches = list(pairs(a,d))
        if a == d:
            # Both bits coincide. Their children may have different tensors.
            groups = [[b] for b in branches]
        else:
            groups = [branches]
        for group in groups:
            out = [[0]*4 for _ in range(4)]
            for x, y, _ in group:
                T = [[A[x][2*(i//2)+j//2]*A[y][2*(i%2)+j%2]
                      for j in range(4)] for i in range(4)]
                for i, j, k, l in product(range(4), repeat=4):
                    out[i][j] += T[k][i]*mat[k][l]*T[l][j]
            packed = (*out[0][:2], out[0][3], out[1][1], out[1][3], out[3][3])
            require(tuple(map(tuple, out)) == expand(packed))
            require(packed == packed_push(reverse(Q) if d else Q, len(group)==2,
                                          len(group)==1 and group[0][0]==1))
            for X, Y in product(rays, repeat=2):
                actual = 0
                for x, y, _ in group:
                    U, V = image(A[x], X), image(A[y], Y)
                    actual += value(Q, U[::-1], V[::-1]) if d else value(Q, U, V)
                require(actual == value(packed, X, Y) == value(packed, Y, X))
                tests += 1
    return tests


def check():
    print(branch_check(), "unfolded branches,", tensor_check(), "integer tensor comparisons")
    cases = num = den = 0
    for n in range(1, 6):
        mats = words(n)
        V = list(map(norm2, mats))
        W = []
        for v in V:
            x = v*SCALE**2
            lo = isqrt(x)
            W.append((lo, lo+int(lo*lo != x)))
        for w in WEIGHTS:
            pads = list(product(range(2), range(len(w))))
            Fs = [[weight(z, n, w, last, h) for z in range(1 << n)] for last,h in pads]
            e = min(n, 1+(len(w)-1).bit_length())
            for row in zip(*Fs):
                require(max(row)*min(w)**e <= min(row)*100**e)
            for (last,h), F in zip(pads, Fs):
                t, lo, hi = direct(V, W, F)
                brackets = list(zip(mats, W))
                require(folded(n,w,last,h,brackets,False) == t)
                require(folded(n,w,last,h,brackets,True) == [lo, hi])
                num += 8**n
                den += 4**n
                cases += 1
    print(cases, "padded comparisons,", num, "numerator paths,", den, "denominator paths")


if __name__ == "__main__":
    check()
