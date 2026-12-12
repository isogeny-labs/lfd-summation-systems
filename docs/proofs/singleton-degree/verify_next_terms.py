"""Directed enclosures for next-terms.md, Python 3.10+ with assertions."""
from fractions import Fraction as Q
from math import comb, exp, factorial

from verify_comparison import rate, sqrt_interval
from verify_constants import reciprocal
from verify_maximizer import B, I, as_interval as iv, branch, hull, terms
from verify_minima import box
from verify_switches import small_log


ZERO, ONE = iv(0), iv(1)
LOG2 = small_log(iv(2))
TAIL8 = hull("-1e-50", "1e-50")
P = iv(".5652701123"), iv(".3104185332")


def table(q, x, n, h=6):
    """Taylor coefficients in q and x of F_h, or of R_6 if h is zero."""
    assert n <= 8 and h in (0, 5, 6, 7, 8, 9)
    q.inside(".535", ".595")
    x.inside(".278", ".345")
    a = [[TAIL8]*(n+1-i) for i in range(n+1)]
    for k, (t, e, p) in terms(q, x).items():
        if k < (-h+1 if h else -6):
            continue
        u, v = [p], [e]
        for i in range(1, n+1):
            u.append(u[-1]*q.inv()*Q(k-i+1, i))
            v.append(-v[-1]*t*Q(1, i))
        v[0] -= int(k < 0)
        if h:
            gap = t-Q(1, 2**h)
            u = [(1-q)*s-prev for s, prev in zip(u, [ZERO]+u)]
            v = [gap*(x*s+prev) for s, prev in zip(v, [ZERO]+v)]
        for i, row in enumerate(a):
            for j in range(len(row)):
                row[j] += u[i]*v[j]
    return a


def mul(a, b):
    n = min(len(a), len(b))
    return [sum((a[i]*b[k-i] for i in range(k+1)), ZERO) for k in range(n)]


def inv(a):
    b = [reciprocal(a[0])]
    for k in range(1, len(a)):
        b.append(-b[0]*sum(a[i]*b[k-i] for i in range(1, k+1)))
    return b


def add(a, b, sign=1):
    return [u+sign*v for u, v in zip(a, b)]


def powers(a):
    out = [[ONE]+[ZERO]*(len(a)-1)]
    for _ in range(1, len(a)):
        out.append(mul(out[-1], a))
    return out


def compose(a, dq, dx, i=0, j=0):
    """Substitute increments into partial_(i,j) using ordinary coefficients."""
    n = len(dq)
    assert len(dx) == n and len(a) >= n+i+j
    assert dq[0].magnitude() == dx[0].magnitude() == 0
    u, v = powers(dq), powers(dx)
    out = [ZERO]*n
    for l in range(n):
        for m in range(n-l):
            factor = (a[l+i][m+j]*comb(l+i, i)*comb(m+j, j)
                      * factorial(i)*factorial(j))
            for k in range(l+m, n):
                out[k] += factor*sum(u[l][s]*v[m][k-s] for s in range(l, k-m+1))
    return out


def weight(q, x, dq, dx):
    """Series of 1/(x I(2q) log(2))."""
    n = len(dq)
    coeff = [rate(2*q), 2*small_log(2*q)]
    for k in range(2, n):
        coeff.append(q.inv() if k == 2 else
                     -coeff[-1]*q.inv()*Q(k-2, k))
    t = [ZERO]*n
    for c, p in zip(coeff, powers(dq)):
        t = add(t, [c*r for r in p])
    return inv(mul([LOG2*r for r in t], [x]+dx[1:]))


def contact():
    # The contact box is proved in Regularity.
    q = box(Q(".56992647597792125386467393"), Q("1e-18"))
    x = box(Q(".30642670171959529201694729"), Q("2e-18"))
    r, f, g = (table(q, x, 4, h) for h in (0, 5, 6, 7, 8, 9))
    dx = [ZERO]
    dq = [ZERO, ONE, ZERO, ZERO, ZERO]
    for k in range(1, 5):
        residual = compose(r, dq[:k+1], dx+[ZERO])[k]
        dx.append(residual*(-r[0][1]).inv())
    c, first, m2, m3, m4 = compose(f, dq, dx)
    assert first.lo <= 0 <= first.hi
    (-2*m2).inside("5.39609099", "5.39609100")
    # Invert v^2 = -m2 u^2 - m3 u^3 - m4 u^4 + ...
    d = sqrt_interval((-m2).inv())
    e = m3*d*d*(-2*m2).inv()
    l = (m2*e*e+3*m3*d*d*e+m4*d*d*d*d)*(-2*m2*d).inv()
    dq, dx = dq[:3], dx[:3]
    a, b = (inv(compose(t, dq, dx, 0, 1)) for t in (f, g))
    w = weight(q, x, dq, dx)
    b0, b1, b2 = mul(w, add(b, a, -1))

    def second(t, u):
        return -w[0]*u*u*(t[0][2]*u+x.inv()*Q(1, 2))

    bs = second(f, a[0])-second(g, b[0])
    e0 = d*b0*Q(4, 3)
    e0.inside("212951.13752", "212951.13754")
    e1 = (3*l*b0+3*d*e*b1+d*d*d*b2)*Q(4, 15)+d*bs*Q(16, 15)
    return c, e0, e1


def direction(side, t):
    sign = ONE if side < 2 else -ONE
    return (t, sign) if side % 2 else (sign, t)


def guess(side, t, c):
    # Approximate bisection just suggests a center. All tests use intervals.
    a, b = direction(side, t)
    lo, hi = 0., .01
    for _ in range(40):
        r = (lo+hi)/2
        q, x = (p.lo/B+r*(v.lo/B) for p, v in zip(P, (a, b)))
        value = (1-q)*x*sum(q**i*(2.**i-1/64)*(exp(-x*2.**i)-(i < 0))
                            for i in range(-5, 10))
        if value > c.lo/B:
            lo = r
        else:
            hi = r
    return iv(Q(lo))


def boundary(side, t, c, n):
    # A box for all radii on the given parameter interval.
    mid = I((t.lo+t.hi)//2, (t.lo+t.hi)//2)
    r = guess(side, mid, c)
    a, b = direction(side, mid)
    q, x = P[0]+r*a, P[1]+r*b
    v, u, w, *_ = branch(q, x, terms(q, x), 6)
    a, b = direction(side, t)
    radius = iv("1e-12").hi+(t-mid).magnitude()//80
    s = r+I(-radius, radius)
    assert s.lo > 0
    y, z = P[0]+s*a, P[1]+s*b
    y.inside(".553", ".579")
    z.inside(".29", ".33")
    f = table(y, z, n+2)
    # Center the gradient to limit dependency inflation.
    fq = u+2*f[2][0]*(y-q)+f[1][1]*(z-x)
    fx = w+f[1][1]*(y-q)+2*f[0][2]*(z-x)
    err = v-c+(fq if side % 2 else fx)*r*(t-mid)
    fr = a*fq+b*fx
    assert fr.hi < 0 and B*err.magnitude() < -radius*fr.hi
    f[1][0], f[0][1] = fq, fx
    return s, y, z, f, fr


def integrand(side, t, c, n):
    r, q, x, f, fr = boundary(side, t, c, n)
    a, b = direction(side, t)
    # Solve for increments in r, allowing a linear change in direction.
    ar = [a]+[ZERO]*n
    br = [b]+[ZERO]*n
    if n:
        (ar if side % 2 else br)[1] = ONE
    rho = [r]
    for k in range(1, n+1):
        dq, dx = (mul(rho+[ZERO], d) for d in (ar, br))
        dq[0] = dx[0] = ZERO
        rho.append(compose(f, dq, dx)[k]*(-fr).inv())
    dq, dx = mul(rho, ar), mul(rho, br)
    dq[0] = dx[0] = ZERO
    fq, fx, fqq, fqx, fxx = (compose(f, dq, dx, i, j) for i, j in
                               ((1, 0), (0, 1), (2, 0), (1, 1), (0, 2)))
    dr = add(mul(ar, fq), mul(br, fx))
    drr = add(add(mul(mul(ar, ar), fqq), mul(mul(br, br), fxx)),
              mul(mul(ar, br), fqx), 2)
    w = weight(q, x, dq, dx)
    # w_r / w = -b/x - 2a log(2q)/I(2q).
    xx = [x]+dx[1:]
    log = [small_log(2*q)]+[ZERO]*n
    factor = ONE
    for k, p in enumerate(powers(dq)[1:], 1):
        factor *= -q.inv()
        log = add(log, [factor*u*Q(1, k) for u in p], -1)
    neg = add(mul(br, inv(xx)), mul(mul(ar, log), mul(xx, w)), 2*LOG2)
    invdr = inv(dr)
    correction = mul(rho, add(neg, mul(drr, invdr)))
    return mul(add(w, mul(w, correction), -1), mul(invdr, invdr))[n]


def area(c, panels):
    h = iv(Q(1, panels))
    offset = h*sqrt_interval(iv(Q(3, 5)))
    total = ZERO
    for side in range(4):
        for i in range(panels):
            mid = h*(2*i+1-panels)
            a = integrand(side, mid-offset, c, 0)
            b = integrand(side, mid+offset, c, 0)
            center = integrand(side, mid, c, 0)
            bound = integrand(side, mid+h*hull(-1, 1), c, 6)
            total += h*((5*(a+b)+8*center)*Q(1, 9)+bound*Q(8, 175*panels**6))
    return total


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    c, e0, e1 = contact()
    c.inside(".2174705905134744", ".2174705905134745")
    (e1*Q(5, 2)).inside("-88146465540.58", "-88146465540.54")
    print("212951.13752 < E(0) < 212951.13754")
    print("-88146465540.58 < (5/2) E'(0) < -88146465540.54")
    q, x = P
    assert branch(q, x, terms(q, x), 6)[0].lo > c.hi
    result = area(c, 64)
    result.inside("558253.60", "558253.68")
    print("4 faces, 256 panels, 768 nodes, derivative bounds through order 6")
    print("558253.60 < A''(c) < 558253.68")
