"""Finite exact checks for row bounds at r=1+2^c w for odd w.

An order here is the additive order of a Fourier character. Parseval
checks use the unnormalised DFT and integer squared masses only. All
reported factors are rounded upwards per c-bit block, except K_lower.
"""

from fractions import Fraction
from itertools import product
from math import isqrt


SCALE = 10**6


def require(ok):
    if not ok:
        raise ArithmeticError("row comparison failed")


def ceil_root(n):
    k = isqrt(n)
    u = k + int(k*k < n)
    require((u == 0 or (u-1)**2 < n) and n <= u*u)
    return u


def matrices(c):
    # Prepend the high bit, so A_(b*2^n+i) = A_b A_i.
    a = [(1, 0, 0, 1)]
    for _ in range(c):
        a = ([(p, q, p-2*r, q-2*s) for p, q, r, s in a] +
             [(r-2*p, s-2*q, r, s) for p, q, r, s in a])
    return a


def masses(f):
    # d * sum of squared sums over classes mod d is the Fourier
    # energy on characters of order dividing d. Subtract d/2's sum.
    q = len(f)
    old = 0
    out = []
    for k in range(q.bit_length()):
        d = 1 << k
        new = d * sum(sum(f[j::d])**2 for j in range(d))
        out.append(new-old)
        old = new
    require(out[0] == sum(f)**2 and min(out) >= 0)
    require(sum(out) == q*sum(x*x for x in f))
    return out


def check_masses(f, vals):
    # Independent integer character sum. For d>1 the primitive
    # sum at t is d/2, -d/2 or 0 according to t mod d.
    q = len(f)
    corr = [sum(x*f[(i+t) % q] for i, x in enumerate(f)) for t in range(q)]
    require(vals[0] == sum(corr))
    for k in range(1, q.bit_length()):
        d = 1 << k
        require(vals[k] == d//2 * (sum(corr[::d])-sum(corr[d//2::d])))


def centers(v, C, D):
    # Compare the two exact-sign bounds. K = diag(sqrt(v)) C diag(sqrt(v))
    # is similar to C diag(v), so a positive-vector test suffices.
    q = len(v)
    def apply(g):
        return [sum(C[(x-y) % q]*v[y]*g[y] for y in range(q)) for x in range(q)]

    g = [1]*q
    for _ in range(3):
        g = apply(g)
    h = apply(g)
    upper = max(Fraction(a, b*SCALE**2) for a, b in zip(h, g))
    lower = min(Fraction(a, b*SCALE**2) for a, b in zip(h, g))
    # Here lower applies to the *rounded* K only, not the true growth.
    for sign in (-1, 1):
        # T=sign*x+s where x is the previous K block, y the next.
        carries = (-1, 0, 1) if sign == -1 else (0, 1, 2)
        for x in range(q):
            for s in carries:
                for y in range(q):
                    t = sign*x+s+y
                    require(sum(D.get(t-q*r, 0) for r in carries) == C[t % q])
                    # Second Gram family: translates by q*s-x. Row sums
                    # across the carry indices are bounded by cyclic C.
                    require(sum(D.get(y-x+q*(s-r), 0) for r in carries)
                            <= C[(y-x) % q])
    return lower, upper


def check(c):
    q = 1 << c
    v = [sum(z*z for z in a) for a in matrices(c)]
    W = [ceil_root(x*SCALE**2) for x in v]
    D = {t: sum(W[i]*W[i-t] for i in range(q) if 0 <= i-t < q)
         for t in range(1-q, q)}
    C = [D[t]+D.get(t-q, 0) for t in range(q)]
    require(all(C[t] == C[-t] for t in range(q)))
    f = [[v[x]*C[(x+y) % q] for x in range(q)] for y in range(q)]
    phi = list(map(sum, f))
    if c == 2:  # Separate the two maxima so that psi is nonconstant.
        phi[0] = max(phi) + 1
    psi = [max(phi[(z+s) % q] for s in range(3)) for z in range(q)]
    require(0 < min(phi) < max(phi) and min(psi) < max(psi))
    energy = masses(psi)
    check_masses(psi, energy)
    upper = direct = relaxed = Fraction(0)
    tests = branches = 0
    p = phi*2
    p0, p1, p2 = p, p[1:], p[2:]
    for y in range(q):
        my = masses(f[y])
        check_masses(f[y], my)
        bound = sum(ceil_root(a*b) for a, b in zip(my, energy))
        upper = max(upper, Fraction(bound, q*phi[y]*SCALE**2))
        terms = []
        for x in range(q):
            # Independent branches for all low-word pairs (I,x).
            weights = [0]*3
            for i in range(q):
                j = (i-x-y) % q
                s, rem = divmod(y-i+j+x, q)
                require(rem == 0 and 0 <= s <= 2)
                weights[s] += v[x]*W[i]*W[j]
                branches += 1
            require(sum(weights) == f[y][x])
            require(all(weights[s] == v[x]*D.get(y+x-q*s, 0) for s in range(3)))
            terms.append((*weights, f[y][x]))
        max_direct = max_relaxed = 0
        for w in range(1, q, 2):
            for theta in range(q):
                # The extremum over *arbitrary* carry assignments is the
                # pointwise maximum psi, even if assignments depend on I.
                a = b = 0
                z = theta
                for a0, a1, a2, t in terms:
                    a += a0*p0[z] + a1*p1[z] + a2*p2[z]
                    b += t*psi[z]
                    z = (z+w) % q
                require(a <= b and q*b <= bound)
                max_direct = max(max_direct, a)
                max_relaxed = max(max_relaxed, b)
                tests += 1
        direct = max(direct, Fraction(max_direct, phi[y]*SCALE**2))
        relaxed = max(relaxed, Fraction(max_relaxed, phi[y]*SCALE**2))
    require(tests == q**3//2 and branches == q**3)
    require(direct <= relaxed <= upper)
    lo, hi = centers(v, C, D)
    print(f"c={c} branch checks {branches}, affine checks {tests}")
    def up(z):
        return -(-z.numerator // z.denominator)

    require(up(upper) == (3080, 86241, 2060355, 53983400, 1328892982)[c-2])
    ku = ceil_root(up(3*hi**2))
    kl = lo.numerator // lo.denominator
    require(up(upper)**2 < 3*kl**2)
    print(f"  prescribed {up(direct)}, unrestricted carry {up(relaxed)}, Fourier {up(upper)}")
    print(f"  rounded K in [{kl}, {up(hi)}], sqrt(3) K at most {ku}")
    return branches, tests


def queue_examples():
    cases = 0
    for widths in ((2,), (2, 3), (3, 2), (2, 2, 3)):
        c, d = sum(widths), widths[0]
        B, q = 1 << c, 1 << d
        for t, s, x, i in product(range(B), range(3), range(q), range(q)):
            y = t % q
            j = (i-x-y-s) % q
            u, rem = divmod(s+y-i+j+x, q)
            require(not rem and 0 <= u <= 2)
            for w, z in product((-9, -1, 1, 3, 7), (-5, -1, 0, 2)):
                high, word = divmod(z+w*x, q)
                new = t//q + word*(B//q)
                require(0 <= new < B and new % (B//q) == t//q)
                require(q*(u+new+B*high) == s+t+B*z-i+j+(1+B*w)*x)
                cases += 1
    print(cases, "queue transitions")


def three_bits():
    checked = 0
    for sign in (-1, 1):
        carries = (-1, 0, 1) if sign < 0 else (0, 1, 2)
        for prev, s in product(range(8), carries):
            h = 8*int(sign > 0)-sign*prev-s
            eligible = [x for x in range(8) if abs(x-h) <= 3]
            require(len(eligible) >= 3)
            for x in eligible:
                pairs = [(j, j+x-h) for j in range(8) if 0 <= j+x-h < 8]
                require(len(pairs) >= 5)
                for j, i in pairs:
                    require(sign*prev+s+x-i+j == 8*int(sign > 0))
            checked += 1
    require(checked == 48)
    print(checked, "guard intervals")


if __name__ == "__main__":
    queue_examples()
    three_bits()
    rows = [check(c) for c in range(2, 7)]
    print("total branch checks, affine checks", tuple(map(sum, zip(*rows))))
