"""Arithmetic checks for attainable.md. Run under Python 3.10+ with assertions."""
from decimal import Decimal as Dec, localcontext
from fractions import Fraction
from itertools import product
from math import comb, exp, expm1, factorial, lcm, log2

from verify_critical import greedy


def integrals():
    for m in range(1, 41):
        mult = lcm(*range(1, m+1))
        coeff = [0]*(2*m+1)
        for i, j in product(range(m+1), repeat=2):
            coeff[i+j] += (-1)**(m-i+j)*comb(m, i)*comb(m, j)*2**(m-j)
        assert sum(map(abs, coeff)) <= 6**m
        for j in range(1, m+1):
            assert coeff[m-j] % (2**j) == 0
        rem = sum(Fraction(c, i-m)*(Fraction(2)**(i-m)-1)
                  for i, c in enumerate(coeff) if i != m)
        assert (rem*mult).denominator == 1
        with localcontext() as ctx:
            ctx.prec = 130
            val = Dec(coeff[m])*Dec(2).ln() + Dec(rem.numerator)/rem.denominator
            assert Dec(8)**(-m)/6 <= val <= (3-2*Dec(2).sqrt())**m
    print("integrals", m)


def tower(t, xi=None):
    u = t if xi is None else t*t
    m = 47+7*u if xi is None else round(xi*u/8)
    width = 2*t*((8*m+2*t-1)//(2*t))
    if xi is None:
        assert t >= 188 and width == 58*t
    else:
        assert 47+7*u <= m <= 33*u
        assert abs(width-xi*u) <= 2*t+4
    assert 8*m <= width < 9*m
    cap = 1 << u
    field = cap << 128
    n = width*(field**3+field**2+field+1)
    assert n % (2*t) == 0
    assert n > 4*cap*(24*m*cap+3)
    assert 832*m*cap <= 2**(12+3*(u+1))
    return u, width, n


def variances():
    tested = 0
    for tau in (0, 1):
        nu, delta = tau+1, 2*tau+1
        for t, xi in [(188, None), (192, None), (512, None)]:
            u, width, n = tower(t, xi)
            for j in range(380//nu, 396//nu):
                a = 3*u//nu+j
                pred = (58*nu/3)*2**(384-delta-nu*j)
                actual = (n//a)/2**(nu*a+delta)
                assert abs(actual/pred-1) <= abs(nu*j)/(3*u)+1e-12
                tested += 1
        for t, target in product((16, 32, 64, 128), (.001, .5, 1, 7, 100)):
            j = round((384-delta+log2(128*nu/(3*target)))/nu)
            xi = 3*target/nu*2**(nu*j+delta-384)
            assert 64 <= xi <= 256
            u, width, n = tower(t, xi)
            a = 3*u//nu+j
            assert a**100 <= n**3
            actual = (n//a)/2**(nu*a+delta)
            assert abs(actual/target-1) <= (2*t+4)/(64*u)+abs(nu*j)/(3*u)+1e-12
            tested += 1
    print("variance scale cases", tested)


def phases():
    # Model inputs ell=n-2, H=b/2+c0 and V=b^2/2. Work at precision
    # larger than the entire integer part of the unreduced phase.
    errors = []
    with localcontext() as ctx:
        ctx.prec = 450
        ln2 = Dec(2).ln()
        c0 = 1/(2*ln2)
        for (t, xi), tau in product([(192, None), (16, 119)], (0, 1)):
            u, _, n = tower(t, xi)
            assert n.bit_length() < 1300
            a = (3*u+387)//(tau+1)
            b = 2*a+1
            H, V = Dec(b)/2+c0, Dec(b*b)/2
            start = (n-2)/H
            for w, theta in product((-1, 0, 2), (Dec("-2.25"), Dec("0"), Dec("1.5"))):
                k0 = round(start-w*(start*V).sqrt()/H)
                x = (n-2+Dec(k0).ln()/(2*ln2)-k0*c0-theta) % b
                assert 0 <= x < b
                best = None
                for j in range(1, 2049):
                    h = round((x+j*b)/c0)
                    candidate = abs(h*c0-x-j*b), h
                    if best is None or candidate < best:
                        best = candidate
                k = k0+best[1]
                assert abs((n-2-k*H)/(k*V).sqrt()-w) < Dec("1e-90")
                actual = (n-2+Dec(k).ln()/(2*ln2)-k*c0+Dec(b)/2) % b-Dec(b)/2
                errors.append(abs(actual-theta))
    assert max(errors) < Dec(".02")
    print("phase cases", len(errors), "largest model error", format(max(errors), ".8f"))


def allocations():
    # Normalize A=1. Only the positive ratio r=p/A enters.
    count = 0
    for r, scale in product((.25, 1, 3), (.25, .9, 1, 1.1, 2, 5, 10)):
        beta = r*scale
        bound = exp(-scale) if scale <= 1 else 1/(exp(1)*scale)
        for lam, power in product((0, .25, .5, 1, 2, 4, 8, 16), range(-12, 33)):
            h = [2**(power/2-j)/r for j in range(96)]
            caps = [exp(-lam)*lam**j/factorial(j)/x for j, x in enumerate(h)]
            pool = [-expm1(-beta*x)*c for x, c in zip(h, caps)]
            gap = greedy(h, caps, r)-greedy(h, pool, r)
            assert -1e-13 <= gap <= bound+1e-13
            if scale > 1:
                assert gap < bound
            if lam == power == 0:
                assert abs(gap-exp(-scale)) < 1e-13
            count += 1
    print("allocation cases", count, "groups", len(h))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    integrals()
    variances()
    phases()
    allocations()
