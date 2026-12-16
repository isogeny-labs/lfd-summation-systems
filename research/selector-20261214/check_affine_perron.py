"""Exact affine comparisons for the unrounded Perron vectors."""

from fractions import Fraction

from check_row_products import SCALE, correlation, data, require


def packed(Q, F, L):
    # Upper bounds on Q_y(x) F(z) / L_y, scaled by 2^45.
    q = len(F)
    M = max(F)
    p = [[((v*M << 24)+l-1)//l for v in row] for row, l in zip(Q, L)]
    g = [((v << 21)+M-1)//M for v in F]
    # Use 48-bit lanes. Bound each cyclic coefficient and both pieces
    # of the ordinary product before folding to a cyclic convolution.
    require(max(map(sum, p))*max(g) < 1 << 47)
    require(F == F[::-1] and Q == [row[::-1] for row in Q[::-1]] and L == L[::-1])

    def pack(vec):
        return int.from_bytes(b''.join(v.to_bytes(6, "little") for v in vec), "little")

    G = pack(g)
    ones = pack([1]*q)
    flags = ones << 47
    cap = ((1999 << 45)//2000)*ones
    mask = (1 << (48*q))-1
    count = 0
    # Complementing both x and y reflects rows. Complementing the
    # argument of F independently changes the sign of h.
    for h in range(1, q//2, 2):
        inv = pow(-h, -1, q)
        order = [(inv*z) % q for z in range(q)]
        for row in p[:q//2]:
            ordinary = pack(row[x] for x in order)*G
            # Lane t is the sum over x of p(x) g(hx+t).
            cyclic = (ordinary & mask)+(ordinary >> (48*q))
            if h == 1:
                cyclic &= ~((1 << 48)-1)  # identity at t=0
            require(((flags+cap-cyclic) & flags) == flags)
            count += 4*(q-(h == 1))
    require(count == q*(q*q//2-2))
    return count


def check(m):
    q = 1 << m
    X = range(q)
    v = data(m)[0]
    low, high = (correlation(m, side) for side in (False, True))
    require(2*min(low) > max(high))
    P, Q = ([[c[x-y]*v[x] for x in X] for y in X] for c in (low, high))

    def image(M, vec):
        return [sum(a*b for a, b in zip(row, vec)) for row in M]

    F = [1]*q
    for _ in range(4):
        F = image(Q, F)
    require(F == F[::-1] and min(F) > 0)
    L, U = image(P, F), image(Q, F)
    lower = min(Fraction(L[y], F[y]) for y in X)
    upper = max(Fraction(U[y], F[y]) for y in X)
    require(lower > SCALE**2*Fraction(3500, 141)**m)
    kappa = upper/lower
    require(kappa < Fraction(1000001, 1000000))
    # Let G be the Perron vector for the unrounded matrix. For
    # R=G/F each normalized row assigns >= half of the common
    # probability vector proportional to v*F. Thus
    # max(R)/min(R) <= kappa*(1+max(R)/min(R))/2.
    spread = kappa/(2-kappa)
    require(spread < Fraction(1000003, 1000000))
    require(all(20*spread*F[y] < 21*F[y-1] for y in X))
    require(spread*1999 < 2000)
    total = packed(Q, F, L)
    if m <= 6:
        count = 0
        for h in range(1, q, 2):
            for t in X:
                if (h, t) in ((1, 0), (q-1, q-1)):
                    continue
                shifted = [F[(h*x+t) % q] for x in X]
                for l, u in zip(L, image(Q, shifted)):
                    require(2000*u <= 1999*l)
                    count += 1
        require(count == total)
    # Check individual lanes again, with no packing or reflection.
    for y in (0, q//2, q-1):
        for h in (1, 3, q-1):
            for t in (0, 1, 2, q-1):
                if (h, t) not in ((1, 0), (q-1, q-1)):
                    direct = sum(Q[y][x]*F[(h*x+t) % q] for x in X)
                    require(2000*direct <= 1999*L[y])
    if m == 3:
        # Swapping the siblings 2 and 6 preserves all 2-adic distances.
        swap = [0, 1, 6, 3, 4, 5, 2, 7]
        for a in X:
            for b in X:
                for j in range(m+1):
                    require(((a-b) % (1 << j) == 0) ==
                            ((swap[a]-swap[b]) % (1 << j) == 0))
        require(v[2] == v[6] == 18 and low[0] > high[4])
        require(F[6] > spread*F[2])
        # At y=2 the difference from the identity is strictly positive:
        # 18*(C(0)-C(4))*(G(6)-G(2)).
    print(m, total, "nontrivial affine row comparisons", flush=True)
    return total


if __name__ == "__main__":
    print(sum(check(m) for m in range(2, 10)), "nontrivial affine row comparisons")
