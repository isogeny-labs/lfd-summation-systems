"""Upper bound on sum |vhat|^6 by exact six-slot quadratic pullbacks."""
from itertools import combinations_with_replacement, product
from collections import defaultdict

V = (((1, 2, 1), (0, -2, -2), (0, 0, 4)),
     ((4, 0, 0), (-2, -2, 0), (1, 2, 1)))
SLOTS = tuple(combinations_with_replacement(range(3), 6))
CARRIES = range(1, 6)
STATES = tuple(product(CARRIES, SLOTS))


def stencil(output):
    # Polynomial degree in the six input bits, then counts of 1,2 in
    # the symmetric matrix entry (00, 01 or 10, 11) for the child.
    a = {(0, 0, 0): 1}
    for i in output:
        b = defaultdict(int)
        for (d, j, k), w in a.items():
            for bit in (0, 1):
                for col, v in enumerate(V[bit][i]):
                    if v:
                        b[d+bit, j+(col == 1), k+(col == 2)] += w*v
        a = b
    return [(d, (0,)*(6-j-k)+(1,)*j+(2,)*k, w)
            for (d,j,k), w in a.items() if w]


STENCIL = {o: stencil(o) for o in SLOTS}


def step(F):
    # Factor 2 per digit for the unnormalized Fourier sum.
    return {(s,o): 2*sum(w * F[(s+d)//2,u] for d,u,w in STENCIL[o]
                         if (s+d) % 2 == 0) for s,o in STATES}


IDX = [[tuple(sorted(((x>>i)&1)+((y>>i)&1) for i in range(6)))
        for y in range(64)] for x in range(64)]


def positive(F, s):
    # Symmetry reduces the coefficient table to 28 entries per carry.
    # Check the entire 64-dimensional tensor by fraction-free elimination.
    A = [[F[s,t] for t in row] for row in IDX]
    prev = 1
    for i in range(64):
        val = A[i][i]
        if val <= 0:
            return False
        for j in range(i+1,64):
            for k in range(j,64):
                A[j][k] = (val*A[j][k]-A[i][j]*A[i][k]) // prev
        prev = val
    return True


def finite(m):
    # Compare all starting carries with cyclic convolution.  Build the
    # actual word matrices by adding the next high bit on the left.
    mats = [(1,0,0,1)]
    for _ in range(m):
        mats = ([(a,b,a-2*c,b-2*d) for a,b,c,d in mats]
                + [(c-2*a,d-2*b,c,d) for a,b,c,d in mats])
    v = [sum(x*x for x in M) for M in mats]
    q = 1 << m
    if v != v[::-1]:
        raise ArithmeticError("complement")
    w = [1] + [0]*(q-1)
    for _ in range(6):
        w = [sum(v[i]*w[j-i] for i in range(q)) for j in range(q)]
    return [q*w[-s % q] for s in CARRIES]


def check():
    F = {state: int(1 not in state[1]) for state in STATES}
    initial = []
    for m in range(1,65):
        F = step(F)
        if m == 5:
            B5 = F.copy()
        if m <= 7:
            vals = [sum(F[s,IDX[i][i]] for i in range(64)) for s in CARRIES]
            if m < 5:
                initial.append(vals[2])
            if vals != finite(m):
                raise ArithmeticError("finite sum")
    scale = max(map(abs,F.values()))
    F = {t: (x << 70)//scale for t,x in F.items()}
    Y = step(F)
    Z = {t: 18146362*F[t]-1000*Y[t] for t in STATES}
    if any(x >= 165*18146**m for m,x in enumerate(initial,1)):
        raise ArithmeticError("small widths")
    P = {t: 5*18146**5*F[t] - 2*(1 << 70)*B5[t] for t in STATES}
    if 5*sum(F[3,IDX[i][i]] for i in range(64)) >= 2*153*(1 << 70):
        raise ArithmeticError("trace")
    for s in CARRIES:
        if not all(positive(A,s) for A in (F,Z,P)):
            raise ArithmeticError("positive tensor")
    print("35 direct sums, 15 positive 64 by 64 matrices, rate < 18146.362, prefactor 165")


if __name__ == '__main__':
    check()
